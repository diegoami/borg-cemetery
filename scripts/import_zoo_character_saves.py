"""Retain representative, hash-verified living checkpoints from a Zoo run."""
import argparse
from collections import defaultdict
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = 'user/pborg.yaml'
INDEX = 'checkpoints/index.jsonl'
STATE = re.compile(rb'^(\d+) \S+ d(\d+)/(\d+) .*?\bau(\d+)\b.*?\blv(\d+)\b')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(data, receipt, path):
    if receipt != {'bytes': len(data), 'sha256': digest(data)}:
        raise ValueError(f'Zoo evidence differs for {path}')


def write_once(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f'conflicting retained evidence at {path}')
        return
    with path.open('xb') as handle:
        handle.write(data)


def retain(repo, save, config, metadata):
    """The save bytes identify the position. Record snapshots from one life separately."""
    sha = digest(save)
    if not save.startswith(b'SaveVNLA'):
        raise ValueError('not a native Angband save')
    folder = repo / 'characters'
    relative_save = f'saves/{sha}.save.gz'
    relative_config = f'configurations/{digest(config)}.yaml'
    path = folder / relative_save
    if path.exists():
        packed = path.read_bytes()
        if gzip.decompress(packed) != save:
            raise ValueError(f'conflicting compressed save at {path}')
    else:
        packed = gzip.compress(save, compresslevel=9, mtime=0)
        write_once(path, packed)
    write_once(folder / relative_config, config)
    return {**metadata, 'id': sha, 'save': relative_save, 'save_sha256': sha,
            'save_bytes': len(save), 'compressed_sha256': digest(packed),
            'configuration': relative_config, 'configuration_sha256': digest(config)}


def render_catalogue(repo, entries):
    folder = repo / 'characters'
    path = folder / 'catalog.json'
    existing = json.loads(path.read_text())['entries'] if path.exists() else []
    by_id = {entry['id']: entry for entry in existing}
    for entry in entries:
        if entry['id'] in by_id and by_id[entry['id']] != entry:
            raise ValueError(f'conflicting catalogue provenance: {entry["id"]}')
        by_id[entry['id']] = entry
    rows = sorted(by_id.values(), key=lambda s: (s['depth'] != 0, -s['level'], s['class'], s['turn'], s['id']))
    manifest = {'schema': 'borg-cemetery/native-character-catalog@1', 'entries': rows}
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    table = [
        '# Zoo long-run character checkpoints',
        '',
        'Original living saves from Zoo runs, compressed without changing their bytes. '
        'The [checkpoint metadata](catalog.json) gives the exact starting state, hashes, source, and configuration.',
        'Browse the [full Cemetery save catalogue](../saves/README.md) for other saved characters.',
        '',
        'Town rows can exercise real shopping. Dungeon rows retain their saved position. '
        'Gold is observed in the native state log. A dash marks an unverified wallet.',
        '',
        'Each position has its source engine pin. A replay starts a fresh Borg and should '
        'keep the saved engine RNG. Verify the load on a new build before making a '
        'comparison. These are selected checkpoints. Several may come from the same life.',
        '',
        '| Race and class | CL | Location | Deepest DL so far | Gold | Turn | Seed | Save | Source |',
        '| --- | ---: | --- | ---: | ---: | ---: | ---: | --- | --- |',
    ]
    for row in rows:
        position = 'Town' if row['depth'] == 0 else f'DL{row["depth"]}'
        gold = f'{row["gold"]:,}' if row['gold'] is not None else '—'
        table.append(f'| {row["race"]} {row["class"]} | {row["level"]} | {position} | '
                     f'{row["max_depth"]} | {gold} | {row["turn"]:,} | {row["seed"]} | '
                     f'[Save]({row["save"]}) | [Zoo run]({row["run_url"]}) |')
    (folder/'README.md').write_text('\n'.join(table)+'\n')


def choose(rows):
    """Keep the latest checkpoint and useful first high-level or town starts."""
    rows = sorted(rows, key=lambda r: (r['game_turn'], r['keys']))
    if not rows:
        return []
    picks = {rows[-1]['file']: rows[-1]}
    for threshold in (15, 20, 25, 30):
        first = next((row for row in rows if row['clevel'] >= threshold), None)
        if first is not None:
            picks[first['file']] = first
    town_start = next((r for r in rows if r['depth'] == 0 and r['clevel'] >= 15), None)
    if town_start is not None:
        picks[town_start['file']] = town_start
    return list(picks.values())


def checkpoint_gold(path, selected):
    targets = {(row['game_turn'], row['depth'], row['clevel']) for row in selected}
    observed = defaultdict(set)
    with path.open('rb') as stream:
        for line in stream:
            if match := STATE.match(line):
                turn, depth, _, gold, level = map(int, match.groups())
                key = turn, depth, level
                if key in targets:
                    observed[key].add(gold)
    return {key: next(iter(values)) for key, values in observed.items() if len(values) == 1}


def import_run(repo, directory, run, attempt):
    rows = {}
    for path in directory.glob('cells-*/*.jsonl'):
        for line in path.read_text().splitlines():
            cell = json.loads(line)
            if cell.get('checkpoint_every') and cell.get('cap', 0) >= 1_000_000:
                evidence = cell['evidence']
                if evidence['complete']:
                    rows[evidence['cell']] = cell
    if not rows:
        raise ValueError('no usable long-game cell receipts')
    imported = []
    ingested = set()
    for path in sorted(directory.glob('raw-*/*.tgz')):
        checksum = path.with_suffix('.sha256').read_text().split()[0]
        with path.open('rb') as handle:
            if hashlib.file_digest(handle, 'sha256').hexdigest() != checksum:
                raise ValueError(f'archive hash mismatch: {path}')
        with tempfile.TemporaryDirectory() as tmp, tarfile.open(path, 'r|gz') as archive:
            files = defaultdict(dict)
            for member in archive:
                name = PurePosixPath(member.name)
                if not member.isfile() or len(name.parts) < 5 or '..' in name.parts:
                    continue
                cell_key = '/'.join(name.parts[:4])
                key = '/'.join(name.parts[4:])
                if cell_key not in rows or (key not in (CONFIG_PATH, INDEX, 'state.log')
                        and not (key.startswith('checkpoints/') and key.endswith('.save'))):
                    continue
                receipt = rows[cell_key]['evidence']['files'][key]
                with archive.extractfile(member) as source:
                    if key == 'state.log':
                        target = Path(tmp)/f'{rows[cell_key]["seed"]}.states'
                        with target.open('wb') as handle:
                            shutil.copyfileobj(source, handle)
                        with target.open('rb') as handle:
                            sha = hashlib.file_digest(handle, 'sha256').hexdigest()
                        if receipt != {'bytes': target.stat().st_size, 'sha256': sha}:
                            raise ValueError(f'Zoo state log differs: {cell_key}')
                        files[cell_key][key] = target
                    else:
                        data = source.read()
                        check(data, receipt, member.name)
                        files[cell_key][key] = data
            for cell_key, data in files.items():
                cell = rows[cell_key]
                if cell_key in ingested or any(key not in data for key in (INDEX, CONFIG_PATH, 'state.log')):
                    raise ValueError(f'duplicate or incomplete checkpoint source: {cell_key}')
                ingested.add(cell_key)
                index = [json.loads(line) for line in data[INDEX].splitlines()]
                selected = choose(index)
                golds = checkpoint_gold(data['state.log'], selected)
                for row in selected:
                    if row['seed'] != cell['seed'] or row['game_turn'] < row['due_turn']:
                        raise ValueError(f'checkpoint identity differs: {cell_key}')
                    source_url = f'https://github.com/diegoami/borg-zoo/actions/runs/{run}'
                    metadata = {'race': cell['played_race'], 'class': cell['played_class'],
                                'race_idx': row['race_idx'], 'class_idx': row['class_idx'],
                                'level': row['clevel'], 'depth': row['depth'], 'max_depth': row['max_depth'],
                                'gold': golds.get((row['game_turn'], row['depth'], row['clevel'])),
                                'turn': row['game_turn'], 'seed': row['seed'],
                                'source_commit': cell['specimen_ref'], 'engine_commit': cell['engine_upstream'],
                                'binary_sha256': cell['binary_sha256'], 'run_url': source_url,
                                'attempt': attempt, 'cell': cell_key, 'checkpoint': row['file'],
                                'capture_method': row.get('capture_method'),
                                'qualification': 'Zoo checkpoint and configuration bytes verified'}
                    imported.append((data['checkpoints/'+row['file']], data[CONFIG_PATH], metadata))
    if ingested != set(rows):
        raise ValueError(f'missing checked archives for {sorted(set(rows)-ingested)}')
    render_catalogue(repo, [retain(repo, *entry) for entry in imported])
    print(f'Retained {len(imported)} selected checkpoints from {len(ingested)} Zoo lives.')


def verify_catalogue(repo):
    folder = repo / 'characters'
    catalogue = json.loads((folder / 'catalog.json').read_text())
    if catalogue['schema'] != 'borg-cemetery/native-character-catalog@1':
        raise ValueError('unexpected character catalogue schema')
    entries = catalogue['entries']
    if len({entry['id'] for entry in entries}) != len(entries):
        raise ValueError('duplicate save identity')
    for entry in entries:
        packed = (folder / entry['save']).read_bytes()
        save = gzip.decompress(packed)
        if (digest(packed) != entry['compressed_sha256'] or len(save) != entry['save_bytes']
                or digest(save) != entry['save_sha256'] or entry['id'] != entry['save_sha256']
                or digest((folder / entry['configuration']).read_bytes()) != entry['configuration_sha256']):
            raise ValueError(f'catalogue hash mismatch: {entry["id"]}')
    print(f'Verified {len(entries)} catalogue saves and their original configurations.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--artifacts', type=Path)
    parser.add_argument('--run', type=int)
    parser.add_argument('--attempt', type=int)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        verify_catalogue(ROOT)
    elif args.artifacts and args.run and args.attempt:
        import_run(ROOT, args.artifacts, args.run, args.attempt)
    else:
        parser.error('provide --check or --artifacts, --run, and --attempt')


if __name__ == '__main__':
    main()
