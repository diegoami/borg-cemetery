# Two breeder-colony deaths of the release candidate (Zoo #756)

The two deaths of the release-candidate source (Parametrized-Borg `main` `c54682c7`, the tree of track-p `496cb436`) in its two release
blocks at 100,000 turns (1,800 normal-world starts, 1 death) and in its 500,000-turn run (900 starts, 1 death): both are the Borg staying
on a DL1 level and fighting a growing breeder colony until it dies. Evidence from the zoo death bundles (`messages.log`, `state.log`); no recording or replay was made.

| | Priest | Necromancer |
|---|---|---|
| Start | Elf Priest, seed 161940965 (classes-1800-b starts 901-1800) | Gnome Necromancer, seed 1595974567 (classes-1800 starts 901-1800) |
| Run | [47597619282](https://github.com/diegoami/borg-zoo/actions/runs/47597619282), main `c54682c7`, 100,000 turns | [47596044777](https://github.com/diegoami/borg-zoo/actions/runs/47596044777), track-p `496cb436`, 500,000 turns |
| Death | poison, turn 53,270, CL4, DL1 | a giant white louse, turn 472,561, CL8, DL1 (max DL 2) |
| Dossier | [D-03d9e459fc4a4ed552e1070daf8cdb46ca091169b9182cf563b4e0767ced3474](../../deaths/D-03d9e459fc4a4ed552e1070daf8cdb46ca091169b9182cf563b4e0767ced3474/README.md) | [D-33cd24fe57110af68027132aa0d3320cdd9878b741e75927bc1c3be753486246](../../deaths/D-33cd24fe57110af68027132aa0d3320cdd9878b741e75927bc1c3be753486246/README.md) |
| Breeder | white worm mass (poison bite): 103 created on the level | giant white louse: 616 created on the level |
| Arrived on the level | game turn 50,674 at full HP (31/31) | game turn 466,086 at full HP (54/54) |
| Time on the level | 2,596 game turns (about 259 player turns) | 6,475 game turns (about 647 player turns) |
| Melee swings at the breeders on the level | 93 | 245 (and 35 Nether Bolts) |
| "Looking for up stairs. Going up." / "Bored but unable to flow to up stairs." | 59 / 59 | 23 / 22 |
| Flight Recall refused (#758) | 49 | 11 |
| Phase Door read on the level | 2 | 5 (25 to 26 scrolls carried) |

## What the logs show

- **Priest.** It bought one Neutralize Poison (turn 27,689) and drank it at turn 51,946, then drank 5 Cure Light and 2 Cure Serious
  Wounds between turns 52,156 and 52,906. At the end: HP 2 to 4 of 31, four poisoners adjacent, healing carried 0, gold 4. The notes at
  each think: "Refusing flight Recall: modelled contact exposure 97 HP during 34 world ticks (#758)", "Climbing (healing return found no
  route: ordinary exit choice)", "Phase rule: attacked instead of a Phase Door" (76 times). No "Breeders:" note in the whole game.
- **Necromancer.** HP 1 to 2 of 54 in the last turns, four lice adjacent. It read Phase Door at HP 1 to 2 ("Phase (escape 1 emergency)",
  "68 scary landing grids of 100 (at most 75)"); each landing was within reach of the swarm and the lice bit again (turns 472,542 to
  472,561). No "Breeders:" note in the whole game; no poison.
- Both games arrived on the level at full HP and stayed on it until the death; the Borg fought the breeders it met, one at a time, as the colony grew.

Issue: [Parametrized-Borg#1770](https://github.com/diegoami/Parametrized-Borg/issues/1770). Zoo reads: [main-head block](https://github.com/diegoami/borg-zoo/issues/756#issuecomment-7450110784), [500k run](https://github.com/diegoami/borg-zoo/issues/756#issuecomment-7450161838).

## Not established

- How the colony built up and the first decision where the game could still have left the level (no replay).
- Whether the Borg stood on a staircase on arrival and why it did not take it (both games arrived by "You enter a maze of ... staircases").
- Whether the breeder rules (`caution_breeder_*`, #675, #882) saw these as colonies: the logs carry no "Breeders:" note.
- Any fix. Both are single deaths in 900 starts of a block.
