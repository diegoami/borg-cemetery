# Ranger 494434901: poison death on Track P fec275c1 (Zoo #990 / #756)

The one Track P death of the 900-start release block, run
[47483234718](https://github.com/diegoami/borg-zoo/actions/runs/47483234718)
(`reborn-p8-1759-low-light-full`, 900 matched starts per build, 100,000-turn cap,
shipped settings). Same start, alive at the cap on `7d16b6fc`
([run 47464511633](https://github.com/diegoami/borg-zoo/actions/runs/47464511633)).

| Item | Value |
| --- | --- |
| Source | Parametrized-Borg `fec275c16af1a675e2e14f06fc3dc37774b5bd2f` (PR 1759 merged; same source tree as `394003b9`) |
| Start | Half-Elf Ranger, seed 494434901 (classes-1800 starts 901-1800) |
| Death | poison, turn 38,250, CL4, depth 0 (town), max depth 1 |
| Replay | keys hash `0531fb15a93cf0c13be2b43059e54772c2795f94fd843e0e755bb29d7eda8409` equals the cell's `play_sha256` (10,274 keys) |
| Dossier | [D-c0c70731621c9895b7f3e3da0aa23861e784509b73857a64a855d30c4c8930f8](../../deaths/D-c0c70731621c9895b7f3e3da0aa23861e784509b73857a64a855d30c4c8930f8/README.md) |
| Report | https://claude.ai/artifact/QRgDLx57rUeiMuwjzCjfjC (the last 100 recorded screens, the log findings) |
| Zoo run page | https://github.com/diegoami/borg-zoo/issues/990 |

## Saves (working saves of the exact game)

[`saves/`](saves/) holds the four saves cut by the play pack from a replay whose keys match the zoo cell
(`SHA256SUMS` next to them). They are the exact game at game turns 35,250 (CL3, DL1), 37,250 (CL3, DL1),
37,950 (CL4, DL1, mid-fight with the coins; poison counter about 25) and 38,247 (CL4, town, 0 HP). The coins are
first touched at turn 37,887. A save restores the game but not the Borg's memory, so a Borg loaded from one plays
a new game; the exact game is the replay from birth with the keys of the dossier.

## What the logs show

- Turn 37,887, DL1: the Borg walks onto a "copper" item that is a **creeping copper coins** monster
  (engine `monster.txt`: speed 100, slow against a normal-speed player's 110; 32 HP; TOUCH:POISON 2d4).
- Six coin turns (37,892 to 37,992): the poison counter climbs 7, 12, 19, 25, 31, 36. The Borg fires 2 arrows
  and quaffs 8 potions (6 Cure Light Wounds, 2 Cure Serious Wounds). In the engine's `object.txt` these do
  not cure poison; only Neutralize Poison does.
- The poison model reports "covered (#1140)" while healing carried is 176 down to 56, and "lost" once it is 0 (turn 37,995).
- It reads two Phase Doors, leaves by the up stairs at HP 16 with 27 turns of poison to come, walks 17 steps
  through town (HP 15 to 0, poison 26 to 11), buys Neutralize Poison at 0 HP and dies one tick later, before drinking it.

## Not established

- Why `7d16b6fc` survives this start: that block kept no keys, so the first differing key was not located. The build
  delta is Parametrized-Borg PR 1756 and PR 1759; no link to the death is shown.
- Any fix. Counting HP healing against pending poison, buying or carrying Neutralize Poison earlier, and stepping away
  from a slow poisoner are hypotheses; nothing was run with them.
