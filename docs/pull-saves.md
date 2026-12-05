# Pull a Cemetery save

Use the [saved-character catalog](../saves/README.md) to choose a save by its
current character level. For another repository, pin the full Cemetery commit
and the save's SHA-256 in the consuming run or fixture manifest.

```bash
CEMETERY=/path/to/borg-cemetery
CEMETERY_COMMIT='FULL_CEMETERY_COMMIT'

# In the consuming repository, list living level-10 saves as JSON.
python3 "$CEMETERY/scripts/save_catalog.py" list 10 --ref "$CEMETERY_COMMIT"

# Copy the sha256 of the chosen entry from that output.
SAVE_SHA256='SHA256_FROM_LIST'
python3 "$CEMETERY/scripts/save_catalog.py" pull "$SAVE_SHA256" ./character.save \
  --ref "$CEMETERY_COMMIT"
```

The output filename must be new. The command reads the catalog and the original
file or archive from the same commit, unpacks the save, and checks the SHA-256 of
the uncompressed bytes before writing. The `evidence` field points to the
source case at that commit. Use it to find the recorded build, configuration
and lineage before loading the save. When running the Borg from a saved
position, the engine state includes its saved RNG and the Borg starts with
fresh memory.

The only dependencies are Git, Python 3.10 or later, and a Cemetery checkout
containing the pinned commit. For a dedicated checkout with on-demand blob
fetching, use `git clone --filter=blob:none --sparse https://github.com/diegoami/borg-cemetery.git`
and run `git -C borg-cemetery sparse-checkout add scripts`. The retrieval command
can read the catalog and selected artifact through Git even when those
directories are absent from the working tree.

[The JSON catalog](../saves/catalog.json?raw=true) is also available for direct
integration. Its `path` is relative to the repository root, `member` is the
exact ZIP or tar member if applicable, and `sha256` hashes the uncompressed
save. Read the catalog and artifact at the same commit.

## Refreshing the catalog

Stage new save files, archives and evidence metadata, then run
`python3 scripts/save_catalog.py build` from a full checkout and stage the
changes under `saves/` with the evidence. CI checks the generated catalog.

An evidence branch created before the catalog may have green checks while
its merge into current `main` introduces a save the catalog has never seen.
Check the combined tree with `python3 scripts/save_catalog.py build --check`
before pushing. If it reports a stale catalog, regenerate it from that
combined tree and include the update with the merge.

## Survivors of short Zoo cells

Short Zoo cells end at a turn cap with the character alive. Their final saves
are in the run's `raw-*` artifacts and the receipts are in `cells-*`.
`python3 scripts/import_zoo_survivor_saves.py --run RUN_ID` keeps, for each
experiment arm (profile) and class, the survivor with the highest level, checks
the save and configuration bytes against the receipts, and adds it to
`characters/`. A repeat of a save already catalogued, which happens when arms
share a life up to the cap, keeps its first provenance. The owner chose this
representative sample over keeping every survivor, which would be about 600
saves across the four runs imported on 2026-12-04. Runs that kept only `cells-*` and `deaths-*`
artifacts, such as the P8 release gate, have no saves to import. Raw archives
are 226 MB each, so the script fetches only the shards it needs and deletes
them afterwards.
