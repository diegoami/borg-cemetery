# Native death tools moved to borg-cemetery

Original source: **diegoami/Parametrized-Borg**, commit
`83cf442a6bc6c1dec768cab2a1f22530c9caac1e` (2026-11-15).
Original file hashes are retained in `PROVENANCE.json`; its GPL-2.0 licence
is retained as `LICENSE`. Existing source comments describe earlier origins.

Moved implementation:

- `export-death.py`: natural-death filtering, source/build/config/seed identity,
  encounter-family + key-stream deduplication, atomic export and repeat repair.
- `death_registry.py`: original-format identity and temporary-registry utilities.
- `rerun-death.py`: source-checked birth rerun, original key-stream verification,
  observation/world/knowledge capture, checkpoints and preserved errand settings.
- `reconcile-deaths.py`: every natural run death must have a matching exported
  family/key stream, plus comparison with a declared baseline registry.
- The original export/rerun/reconciliation test cases are retained under `tests/`.

Local adaptations are storage/context only: canonical default output is this
repository's `deaths/`; source/harness execution accepts its actual consumer
root; canonical catalogue updates use `scripts/register_deaths.py` instead of
overwriting the historical README/index; arbitrary temporary registries retain
their original native index behaviour. No game policy, RNG or engine code moved.

Cemetery addition (2026-11-17): `rerun-death.py` also reruns Zoo cells
(`config.txt` with `zoo_profile`). It rebuilds their `borg.txt` from the
recorded `borg_*` settings as borg-zoo's runner wrote it, refuses a
`borg_txt_sha256` mismatch and starts the game with Zoo's arguments instead
of `harness/run.sh`. All 58 Zoo dossiers rebuild their recorded `borg.txt`.

`API_VERSION` declares forwarding API 1. borg-reborn-rs keeps thin compatibility
pointers at its old command paths and pins this toolkit in CI. It continues to
own game instrumentation, the measured harness and source builds. Normal exports
belong here; its historical validation dossiers stay in place and CI explicitly
uses temporary registries with its existing reconciliation guard.

From the cemetery checkout, for a dossier exported by the reborn harness:

```bash
python3 scripts/native/rerun-death.py deaths/CASE /tmp/new-rerun \
  --source-root /path/to/the/exact/borg-reborn-rs-checkout --checkpoint-every 100
```

The source/build must match the dossier. A loaded-save dossier cannot be
recreated from a birth seed alone. `--any-build` remains explicitly diagnostic,
not a successful reproduction. Machine identity files are tool inputs; the
case's README, report, analysis and replay guides are the human interface.

The concurrent reborn pointer PR #276 (`f441296ff55b2a452daeaed11e5ffbb45f0ce224`)
added a canonical-home notice to the native index template and four registry
regression tests. These are retained here too; supplemental donor hashes are
in `PROVENANCE.json`. The original source baseline above is unchanged.

## Canonical dossier IDs (2026-11-16)

The exporter now assigns versioned full SHA-256 IDs from the existing
encounter-family/original-result pair instead of registry-local sequence
numbers. `death_identity.py` implements the contract and additive historical
identity metadata. This changes storage identity, not family calculation,
natural-death eligibility, gameplay or independence rules. Original donor
hashes above remain the historical baseline. See `docs/death-identity.md`
in the Cemetery repository. Consumer pins must advance explicitly to adopt it.

## Zoo death bundles (2026-11-17, #63)

`export-death.py` takes an optional `raw_location` for the dossier's
`raw_directory`, so zoo dossiers name the borg-zoo artifact instead of a
temporary directory. It reads a `trace-core.lines` file, when one is present,
for the full length of a core trace of which the bundle kept only the tail.
Identity, eligibility and dossier contents are otherwise unchanged.

## Extra borgh options for zoo reruns (2026-11-17)

`rerun-death.py`'s `run_zoo` takes optional `extra` borgh options appended to
the zoo command line. `scripts/animate_death.py` uses them for `-keys N
-screen` frames and checks every frame's keys against the verified original
prefix. Without `extra` the command is unchanged.

## Historical controller and parameter replay (2026-11-20, #71 / #13)

Harness dossiers without `borg_core` select historical `reborn`, unless they
carry a native parameter receipt: only the native core writes `params-core.json`
(the reborn core writes `params.json`), and `harness/run.sh` records
`params_core_sha256` only when that file exists, so the receipt settles which
core played even for a record made before #607. Explicit controller values win;
Zoo selection still comes from its reconstructed `borg_reborn_core`. Unknown,
empty or contradictory explicit values are refused.

Replay clears ambient `BORG_*`, `ANGBAND_*` and `BORGH_*` settings, retaining
only the explicit toolkit lookup `BORG_CEMETERY_DIR`. Environment-origin values
in hash-verified `params-core.json` become `BORG_PARAM_*` overrides, including
class values. File origins stay in borg.txt. The exact source/harness must
reconstruct its original bytes; unavailable custom file configurations fail
verification rather than silently becoming defaults or environment overrides.

`OUT/reproduction.json` distinguishes verified reproduction, mismatch, failure
and `--any-build` diagnostic. Verification requires the recorded executable
before/after, source identity in BUILD_ID, effective configuration and parameter
receipts, death endpoint and all three original key/state/message hashes.
Legacy evidence missing executable or stream receipts cannot be marked verified.
Loaded-save records still require a separate saved-start reconstruction recipe.

Reborn requires observation/world/knowledge logs; borg-rs requires its native
parameter receipt and decision trace. Native parameter bytes include origins
and class maps. A launcher failure cannot become a verified replay even when
keys match. Partial output and failure reasons are retained.

Forwarding API remains 1; arguments are unchanged. Consumer adoption uses a
separate exact death-tools-pin.txt update without a game-policy change. See
`validation/borg-reborn-rs/historical-replay-settings/README.md` for real checks
and immutable source/configuration/raw evidence for both controllers.
