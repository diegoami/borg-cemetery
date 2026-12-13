# Shipped-arm deaths in the level-feeling threshold pilot (Zoo #929)

**Report:** [Level-Feeling Ship Deaths](https://claude.ai/artifact/Hfgm7vzkrCRGdokDa7ZCBU)
has the findings and each death's last 100 recorded screens.

## Source

- borg-zoo run [46873531621](https://github.com/diegoami/borg-zoo/actions/runs/46873531621),
  experiment `reborn-level-feeling-1701-threshold-pilot`, suite `classes-9-full-3m`
  (9 starts, cap 3,000,000 game turns), [diegoami/borg-zoo#929](https://github.com/diegoami/borg-zoo/issues/929).
  The pilot compares `level_feeling_leave_max` 0 (off), 1, 2 and 3 (shipped).
- Selection: **the shipped arm only**. Specimen `4.2.6-reborn-rust-trackp-3916bf7f`
  (borg-reborn-rs `3916bf7f2160f04ef361008bfd6b5f4c1d5fad6a`), profile
  `reborn-level-feeling-1701-threshold-pilot-ship`. The off arm's two deaths
  (seeds 212818316 and 270593607) were not imported here and are not part of
  this case. Arms 1 and 2 had no deaths.
- Both bundles are `reproduced`. A recorder build of `3916bf7f`, compiled with
  rustc 1.100.1 and gcc 13.3.0 (the zoo's compilers, borg-zoo #942), replayed
  each death from birth with the cell's own `pborg.yaml` and arguments. Both
  key streams hash to the cells' `play_sha256` (348,482 and 232,436 keys).
- Run page: [runs/zoo-reborn-level-feeling-1701-threshold-pilot-46873531621](../zoo-reborn-level-feeling-1701-threshold-pilot-46873531621/README.md).

## Dossiers

| Seed | Character | Killer | CL | DL (max) | Turn | Death level: arrival, feeling | Last feeling flight | Dossier |
|---|---|---|---:|---|---:|---|---|---|
| 1935149248 | Human Rogue | a guardian naga | 25 | 16 (21) | 2,747,145 | 2,740,916, feeling 6 | 2,690,748 (feeling 1) | [D-4f47e6c0…](../../deaths/D-4f47e6c033a96f62bc0a1a40a6ff2ba2fe5952d66c5306ec9391807de3c5557c/) |
| 2110310600 | Human Necromancer | a blacklock mage | 18 | 6 (7) | 2,353,915 | 2,349,160, feeling 4 | 2,349,160 (feeling 1) | [D-82bd31f5…](../../deaths/D-82bd31f51281f2b099d8fdf828fa88ca8986a390f65a1a2636a2fe1a2e8244c6/) |

## Observations

These come from each bundle's `messages.log` and `state.log`, counted over
the last 600 game turns. They are leads, not measurements. The report has the
full count table.

- **Neither Borg died on a level the rule covers (feelings 1–3).** The
  Necromancer fled a DL7 "omens of death" level up the connected staircase.
  It arrived on a DL6 level that announced feeling 4 ("anxious") and died
  there 4,755 game turns later. The Rogue died 6,229 game turns after arriving
  on a DL16 level with feeling 6. The rule fired 27 times in the Rogue's game
  and 6 times in the Necromancer's.
- **Rogue: blind for almost the whole fight.** At 206/206 HP it used its
  Staff of Teleportation's last charge (turn 2,746,843). One game turn later a
  darkness breath blinded it. 30 of its 31 `Loc:` danger notes from then on
  were written while it was blind. It quaffed 24 cure potions, 23 of them
  "Fixing Blindness". It read no scroll and made no attack decision. It logged
  "Flight Recall forecast … allowed" 4 times, all while blind, and refused a
  flight Recall twice. Seven times the Phase rule logged "no enemy on an
  adjacent square", against 67 "Something claws you" messages in the same
  window. Its last message was "Someone crushes you".
  At death it still carried 9 Word of Recall, 24 Phase Door, 9 Cure Critical
  Wounds and a Rod of Curing (cures blindness and confusion). It bought the rod
  at turn 2,080,457 and never logged zapping it.
- **Necromancer: out of Cure Critical Wounds 58 game turns before death.** It
  quaffed 10 Cure Critical Wounds, read 1 Phase Door and ate 3 Mushrooms of
  Fast Recovery against a group of blacklock mages. It had no Cure Serious
  Wounds because at turn 2,348,266, on the DL6 level before the omens flight,
  it junked 14 of them with a full pack, right after picking up a second Potion of
  Infravision. It refused a flight Recall
  9 times in its last 5 thinks, each time citing 64–65 reachable monsters
  (#758). Its last 4 thinks were melee attacks while confused. On arrival it
  had dropped a Phase Door scroll and 4 Cure Light Wounds potions as junk. It
  logged "Spent too long … on level, leaving" 10 times without leaving. At
  death it carried 10 Word of Recall, 5 Neutralize Poison (while poisoned),
  2 Wands of Magic Missile (28 charges) and no cure potion.

A replay and its original are one life, not two samples.
