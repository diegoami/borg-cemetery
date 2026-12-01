# Half-Elf Priest buys supplies and sheds them on DL1

PBorg, Track P commit `b8c758702e59c47c89383b44550eb8aca900245f`, recorder v0.3.1. Watched character `Borg261201003013`. The native recording identifies the original executable by SHA-256 in [recording.json](recording.json).

| Turns | Recorded behavior |
| --- | --- |
| 290691, 291081–291120 | Bought 14 flasks of oil for 42 gold, bringing the stack to 16. After descending, it dropped eight one by one under `borg_drop_slow` before throwing any on that trip. |
| 248078, 248240 and 248252 | Bought two Cure Light Wounds for 40 gold, raising the stack from nine to 11. On DL1 it dropped two under `borg_drop_slow`, leaving nine without using any between the purchase and the drops. |
| 180287–180298 | Handed a Novice's Handbook to shop 3 in a no-selling game and bought one from the same bookseller for 25 gold 11 ticks later, restoring the stack to four. This is a separate observed shop round trip. |

Across turns 237781–327967, the recording logged 190 flasks bought, 108 flasks dropped, 101 oil throw attempts, eight Cure Light Wounds bought and 27 dropped. Each of the 108 oil and 27 potion drops shares a turn with a `borg_drop_slow` decision. The totals include stock from multiple trips and pickups. The item-by-item examples are in [messages-excerpts.jsonl](messages-excerpts.jsonl) and [weight-cleanup-decisions.jsonl](weight-cleanup-decisions.jsonl).

The town planner prices encumbrance by durable speed lost. Under the recorded unload-on-arrival mode, the dungeon routine starts picking surplus at the first weight-induced slowdown and checks whether removal would trigger a supply return. A plan that pays for useful supplies can therefore be followed by immediate disposal. The recording establishes the transactions and drops. The planner's individual purchase valuations were unavailable.

## Save and continuation

The [native save](Borg261201003013.save) and [Borg map](Borg261201003013.map) match at turn 532580, CL9, DL1, alive. This checkpoint is later than the transactions above. The original build loaded a private copy with `-keep-load-rng` and stopped at turn 532581. To repeat, copy `settings/{borg.txt,errands_plan.txt,pborg.yaml,scary_monsters.txt}` into an isolated user directory and launch the original build in headless mode with `-mborgh` and private user, save and archive directories. Pass `-- -seed 1 -race 1 -class 3 -load <private-copy> -keep-load-rng -exact-turns -turns 532581 -summary <output>`. The argument `-seed 1` is a harness input and the load retains the save's engine RNG.

A second load continued to turn 622580 on the original build and emitted 38 `borg_drop_slow` decisions. The [continuation summary](continuation-summary.json) and [decision excerpt](continuation-cleanup-decisions.jsonl) describe that run. Reloading starts with fresh Borg memory. The continuation verifies recurring weight cleanup from the save. The earlier oil and potion purchase/drop sequences are established by the original recording.
