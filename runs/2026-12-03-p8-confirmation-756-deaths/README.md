# Track P d6a9412c: the two deaths of the P8 release confirmation block (Zoo #756)

**Source.** borg-zoo run [47013395228](https://github.com/diegoami/borg-zoo/actions/runs/47013395228),
experiment `reborn-p8-release-d6a9412c-confirmation`, suite `classes-900-p8-release-confirmation`
(900 new starts), profile `reborn-p8-release-gate-pilot-shipped`, specimen
`4.2.6-reborn-rust-trackp-d6a9412c` (borg-reborn-rs `d6a9412c6c3479e0460109e2b26194fdb0f31618`).
On the same 900 starts, Track P lost 2 and frozen main `c75c62e6` lost 12, with no start lost by both.

**Report:** https://claude.ai/artifact/WEYbDQAenUKbDG5ABa32mf (private until the owner shares it):
findings and the last 100 screens of each death. Both games were replayed from birth with a recorder
build of the same commit (rustc 1.100.1, gcc 13.3.0). Both key streams hash to the zoo cells'
`play_sha256`.

| Dossier | Start | Character | Cause | CL | DL | Game turn |
|---|---|---|---|---:|---:|---:|
| `D-9f954f62c3a9d5dd1331868a16af05271419964adb8139cf7a3dd58a5342d9f8` | 997402916 | Half-Troll Rogue | a floating eye | 3 | 1 | 14,659 |
| `D-78c111c8d879d1047313cba5281871261926ab478c9ce5f53dc8fdd8bab7646f` | 514583778 | Half-Troll Priest | stat drain | 4 | 1 | 30,620 |

The import page for the run is `runs/zoo-reborn-p8-release-d6a9412c-confirmation-47013395228/`.

## Observations

These are leads, not a diagnosis.

- **Rogue 997402916.**
  - It read its last Word of Recall on DL1 at turn 11,471 and walked up to town. The Recall fired there at 11,650 and put it back on DL1, in a dead end at (93,18), two squares from a floating eye.
  - For 3,009 game turns it alternated between (93,18) and (94,18). The first square came from the walk-away step (#1147). The second was the only open neighbour, diagonal to the eye, and the next think flowed back to it.
  - The Borg rated the eye at danger 0 and logged "no enemy on an adjacent square". It never attacked the eye, which has 11 HP and `NEVER_MOVE`.
  - The eye gazed at it 118 times and paralysed it 38 times. A paralysing blow on a player who is already paralysed does at least 1 damage (engine `mon-blows.c:1021-1023`). That took HP from 34 to -1.
  - It died with 4 Cure Light Wounds and a Phase Door, unused.
- **Priest 514583778.**
  - At turn 30,540, on DL1 at 44/44 HP, it tried to disarm a Small wooden chest nine times. Every try set off the `LOSE_CON` needle: 1d4 damage and a CON drain (`chest_trap.txt`).
  - HP fell to -1/36 in 80 game turns. It had 6 Cure Light Wounds, 3 Cure Serious Wounds and 4 Phase Door, and used none of them.
  - borg-core `step_take` (`borg_flow.rs:1504-1506`) gates the disarm on the device skill (`BI_DEV - pval >= borg_chest_fail_tolerance`, 7). The engine's `do_cmd_disarm_chest` (`obj-chest.c:661-696`) uses the disarm skill. The Borg also has no HP stop between tries.
