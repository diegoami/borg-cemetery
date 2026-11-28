# Fresh-Borg replays from turn 266,801

Three continuations of the same life from the case's original save `live-before-266801.save` (SHA-256 `ac2c07a6d436f55c5fdbaa1c9830c0a29d462884b5de7d0e590ca039aa20ec24`, in the [evidence archive](../borg-warrior-alchemy-loop.tar.gz)). They are replays of one life, not independent samples. Each loads the save with fresh Borg memory and the saved engine RNG (`keep-load-rng`) and stops at game turn 267,400.

| run | borg-reborn-rs build | what it adds |
|---|---|---|
| `cae077d6-recording` | `cae077d67c6fadeb49ff1603acc68aca1a1f5c04` | the build that recorded the incident (#1392) |
| `e31e94bf-pr1401` | `e31e94bf8aeb46ba1aadc19b5e29ed2c269ab072` | #1398 (step off a shop entrance before a town drop) and #1401 (notice a drop that did not take) |
| `41f1fbe1-track-p` | `41f1fbe1bb56338a8c0ca0a2a5c853d13781e6bf` | `track-p` after #1414 (no store re-entry at a frozen game turn), binary SHA-256 `2e57dde985c4e8865111c674396af6cdc080e70b4d6049e1ada1252d6fe1e4e2` |

Settings: the shipped `harness/pborg.yaml` of each build with `PBORG_SET=borg_trip_pack_slack=-1`, the recorded settings' only difference. The scary list is the recorded `borg-settings/scary_monsters.txt` (SHA-256 `5a4ec4b6...`, in `config.txt`), and the default core is borg-rs. The command was `harness/run.sh OUT 1 7 0 267400 save=before.save,keep-load-rng` with `SAVE_ROOT` holding the save as `before.save`.

## Result

**The loop does not reproduce on any build.** The live game entered the Alchemy Shop 1,320 times at turn 267,008. None of the replays shows more than five decisions at one game turn. Fresh Borg memory loses the visit's planner state, and the replays already run about 20 turns ahead of the live trace before the bad drops (the live Borg reached Home at 266,896, the replays at 266,876). This matches the case's earlier fresh-memory trial.

**The drops that came just before the loop are reproduced.** The Home reserve withdraws a Cloak [1,+0] and a Wicker Shield [2,+3] (low-priority stock) to discard them, and the Borg drops each one right away, on the Home entrance. It then stores a Cloak [1,+2] and a Wicker Shield [2,+4] at Home. These are the two items the live Borg was still carrying at turn 267,008:

| | `cae077d6-recording` | `e31e94bf-pr1401`, `41f1fbe1-track-p` |
|---|---|---|
| Cloak [1,+0] | dropped from the Home entrance at 266,886; the engine put it on (23,11) | `# Stepping to clear floor before dropping`, dropped at 266,896 under the Borg, ignored on the next decision (`# Destroying floor item`) |
| Wicker Shield [2,+3] | dropped from the Home entrance at 266,891, never ignored | stepped off, dropped at 266,921, ignored on the next decision |
| next | sells Cure Light Wounds at the Alchemy Shop | sells Cure Light Wounds, the Titanium Wand and the Birch Staff |
| most decisions at one game turn | 5 (turn 266,896) | 3 (turn 266,901) |

`e31e94bf-pr1401` and `41f1fbe1-track-p` have identical key and state streams (`keys.log` SHA-256 `ffec86e8...`, `state.log` `8148e761...`). This continuation never leaves a store with nothing done, so the #1414 hold and its `store_exit` trace record do not fire in it. #1414 is checked against a constructed refusal instead: `engine/tests/test_store_loop.py` in borg-reborn-rs.

In the live game, these two items were picked up again (`}` uninscribe keys at decision 26690) a few decisions before the loop began. That the failed drop caused the loop is still not established. If the loop happens again on a build with #1414, its `store_exit` record names the outside request, each attempt inside and why the store was left.

## Files

[`replay-266801.tar.gz`](replay-266801.tar.gz) holds `replays/<run>/` with `summary.json`, `config.txt`, `depths.json`, `keys.log`, `messages.log`, `state.log`, `trace-core.jsonl` and `settings-resolved.json` for each run, plus `replays/MANIFEST.sha256` over every file. [`SHA256SUMS`](SHA256SUMS) covers the archive.

Related: borg-reborn-rs #1395, #1397, #1399; PRs #1398, #1401, #1414.
