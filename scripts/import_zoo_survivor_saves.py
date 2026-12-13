#!/usr/bin/env python3
"""Retain representative final saves of living characters from a Zoo run.

Short Zoo cells end at a turn cap with the character alive and a final
save/Borg. The run's cells-* artifacts say how each life ended and carry the
receipts of its files; the raw-* artifacts hold the files. This keeps, per
profile (experiment arm) and class, the survivor with the highest character
level, verifies its save and configuration against the receipts, and adds it
to characters/ beside the long-run checkpoints:

  python3 scripts/import_zoo_survivor_saves.py --run 46853216686
  python3 scripts/import_zoo_survivor_saves.py --run 46853216686 --artifacts DIR

Raw archives are fetched one at a time and only for shards that hold a chosen
life.
"""
import argparse
from collections import defaultdict
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ZOO = 'diegoami/borg-zoo'
SAVE = 'save/Borg'
CONFIG = 'user/pborg.yaml'
RACES = ['Human', 'Half-Elf', 'Elf', 'Hobbit', 'Gnome', 'Dwarf', 'Half-Orc', 'Half-Troll',
         'Dunadan', 'High-Elf', 'Kobold']
CLASSES = ['Warrior', 'Mage', 'Druid', 'Priest', 'Necromancer', 'Paladin', 'Rogue', 'Ranger',
           'Blackguard']


def importer():
    spec = importlib.util.spec_from_file_location('characters', ROOT / 'scripts/import_zoo_character_saves.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def index_tables(entries):
    """Race and class indices of Angband 4.2, which the catalogued rows must match."""
    races = {name: i for i, name in enumerate(RACES)}
    classes = {name: i for i, name in enumerate(CLASSES)}
    for entry in entries:
        for table, name, idx in ((races, entry['race'], entry['race_idx']),
                                 (classes, entry['class'], entry['class_idx'])):
            if table.get(name) != idx:
                raise ValueError(f'catalogued index of {name} differs from Angband 4.2')
    return races, classes


def survivors(directory):
    """Living, complete, exactly capped cells with a retained save, by shard."""
    rows = []
    for path in sorted(directory.glob('cells-*/*.jsonl')):
        shard = path.parent.name.removeprefix('cells-')
        for line in path.read_text().splitlines():
            cell = json.loads(line)
            evidence = cell.get('evidence') or {}
            final = cell.get('final') or {}
            if (cell.get('cause') == '(alive and well)' and evidence.get('complete')
                    and cell.get('boundary') == 'exact' and final.get('kind') == 'turns'
                    and final.get('level') and SAVE in evidence.get('files', {})
                    and CONFIG in evidence['files']):
                rows.append((shard, cell))
    return rows


def choose(rows):
    """The highest-level survivor of each class in each profile."""
    best = {}
    for shard, cell in rows:
        key = cell['profile'], cell['played_class']
        rank = (-cell['final']['level'], -cell['final'].get('max_depth', 0), cell['seed'])
        if key not in best or rank < best[key][0]:
            best[key] = rank, shard, cell
    return [(shard, cell) for _, shard, cell in best.values()]


def metadata(cell, shard, run, attempt, races, classes):
    final = cell['final']
    gold = next((m['gold'] for m in cell.get('milestones', []) if m.get('turn') == final['turn']), None)
    return {'race': cell['played_race'], 'race_idx': races[cell['played_race']],
            'class': cell['played_class'], 'class_idx': classes[cell['played_class']],
            'level': final['level'], 'depth': final['depth'], 'max_depth': final['max_depth'],
            'gold': gold, 'turn': final['turn'], 'seed': cell['seed'],
            'source_commit': cell['specimen_ref'], 'engine_commit': cell['engine_upstream'],
            'binary_sha256': cell['binary_sha256'],
            'run_url': f'https://github.com/{ZOO}/actions/runs/{run}',
            'attempt': attempt, 'cell': cell['evidence']['cell'], 'profile': cell['profile'],
            'shard': shard, 'capture_method': 'final_save',
            'qualification': 'Final living save of a cell that ended at its turn cap. Save and '
                             'configuration bytes verified against the Zoo cell receipt. A replay '
                             'starts a fresh Borg and keeps the saved engine RNG.'}


def read_archive(path, wanted):
    """The save and configuration bytes of the WANTED cells, checked against receipts."""
    checksum = path.with_suffix('.sha256').read_text().split()[0]
    with path.open('rb') as handle:
        if hashlib.file_digest(handle, 'sha256').hexdigest() != checksum:
            raise ValueError(f'archive hash mismatch: {path}')
    found = defaultdict(dict)
    with tarfile.open(path, 'r|gz') as archive:
        for member in archive:
            name = PurePosixPath(member.name)
            if not member.isfile() or len(name.parts) < 5 or '..' in name.parts:
                continue
            cell_key, key = '/'.join(name.parts[:4]), '/'.join(name.parts[4:])
            if cell_key not in wanted or key not in (SAVE, CONFIG):
                continue
            data = archive.extractfile(member).read()
            receipt = wanted[cell_key]['evidence']['files'][key]
            if receipt != {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}:
                raise ValueError(f'Zoo evidence differs for {member.name}')
            found[cell_key][key] = data
    return found


def fetch(run, repo, pattern, dest):
    subprocess.run(['gh', 'run', 'download', str(run), '-R', repo, '-p', pattern, '-D', str(dest)], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--run', type=int, required=True)
    ap.add_argument('--attempt', type=int, default=1)
    ap.add_argument('--repo', default=ZOO)
    ap.add_argument('--artifacts', type=Path, help='downloaded cells-* and raw-* artifacts')
    a = ap.parse_args()
    characters = importer()
    catalog = json.loads((ROOT / 'characters/catalog.json').read_text())['entries']
    races, classes = index_tables(catalog)
    with tempfile.TemporaryDirectory() as tmp:
        work = a.artifacts or Path(tmp)
        if not a.artifacts:
            fetch(a.run, a.repo, 'cells-*', work)
        chosen = choose(survivors(work))
        if not chosen:
            raise SystemExit('no living cells with retained saves')
        by_shard = defaultdict(list)
        for shard, cell in chosen:
            by_shard[shard].append(cell)
        entries = []
        for shard, cells in sorted(by_shard.items()):
            archive = work / f'raw-{shard}' / f'raw-{shard}.tgz'
            if not archive.exists():
                fetch(a.run, a.repo, f'raw-{shard}', work)
            wanted = {cell['evidence']['cell']: cell for cell in cells}
            found = read_archive(archive, wanted)
            if set(found) != set(wanted) or any(set(v) != {SAVE, CONFIG} for v in found.values()):
                raise ValueError(f'missing files for chosen lives in raw-{shard}')
            for key, files in found.items():
                cell = wanted[key]
                entries.append(characters.retain(ROOT, files[SAVE], files[CONFIG],
                                                 metadata(cell, shard, a.run, a.attempt, races, classes)))
            if not a.artifacts:
                archive.unlink()
                archive.with_suffix('.sha256').unlink()
    known = {entry['id'] for entry in catalog}
    new = []
    for entry in entries:
        if entry['id'] not in known:
            known.add(entry['id'])
            new.append(entry)
    characters.render_catalogue(ROOT, new)
    print(f'Retained {len(new)} living saves from {len(by_shard)} shards of run {a.run}; '
          f'{len(entries) - len(new)} were byte-identical to saves already catalogued.')


if __name__ == '__main__':
    main()
