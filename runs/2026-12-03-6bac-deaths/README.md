# Track P 6bac5b6f deaths in the P8 release block (Zoo #756)

**Report:** [Track P 6bac5b6f Deaths](https://claude.ai/artifact/ApUAmM2YV9rCrSAKUknSA4)
has the findings and each death's last 50 recorded screens.

## Source

- borg-zoo run [47122368367](https://github.com/diegoami/borg-zoo/actions/runs/47122368367),
  experiment `reborn-p8-release-6bac5b6f-full`, suite `classes-1800-full`
  (900 starts per build), [diegoami/borg-zoo#756](https://github.com/diegoami/borg-zoo/issues/756).
- Selection: specimen `4.2.6-reborn-rust-trackp-6bac5b6f` (borg-reborn-rs
  track-p `6bac5b6fdc69d8b911cc73a1f4172c1091f21cf6`), profile
  `reborn-p8-release-gate-pilot-shipped`. These are its only two deaths in
  900 games. Main `c75c62e6` survived both starts in the same run.
- Both bundles are `reproduced`. A recorder build of `6bac5b6f` (Ubuntu 24.04,
  glibc 2.39, gcc 13.3.0, rustc 1.100.1) replayed each death from birth, and
  its keys hash to the cell's `play_sha256`.
- Run page: [runs/zoo-reborn-p8-release-6bac5b6f-full-47122368367](../zoo-reborn-p8-release-6bac5b6f-full-47122368367/README.md).

## Dossiers

| Seed | Character | Killer | CL | DL (max) | Turn | Dossier |
|---|---|---|---:|---|---:|---|
| 1756050355 | Gnome Ranger | a wild cat | 1 | 1 (1) | 1,728 | [D-cc1647c9…](../../deaths/D-cc1647c9af35aca97f952e11c818e23bbfddf7a351c167bb4e64615f87b1e109/) |
| 1200584787 | Human Druid | poison (white worm masses) | 6 | 1 (1) | 75,920 | [D-1a0d721b…](../../deaths/D-1a0d721bdd931ef33656c2bd4b2cb3a10d090cbdf9ef8b68052fcb70cf44aec6/) |

## Observations

These come from each bundle's `messages.log`, the recorder's final frame and
replays of the same seeds. They are leads, not measurements.

- **Ranger: 3 Cure Light Wounds carried, none drunk.** At HP 1/13 next to the
  cat (turn 1,718) the #926 rule set the attack aside (`the cure decides`) and
  lifted the heal ban. The combat-heal rule (#1194, `quaff_for_reply`) then
  refused the potion: it drinks only when `min(HP + 20, max HP)` exceeds the
  modelled reply, here 13 against 18, and its refusal also turns off the
  potion in `borg_heal`'s "Healing Level 1". An instrumented rebuild that kept
  the keys showed the heal-band roll (45, adjusted 20, band 6 skips below 1)
  did not skip the heal. The Borg took one step toward a staircase 2 steps
  away and died to the next claw.
- **Druid: stranded on a breeder level.** It entered its last DL1 level at turn
  65,149 with 19 Cure Light Wounds and 1 Cure Serious Wounds. Teleport traps at
  turns 65,529 and 66,657 moved it away from the only staircase it knew, and it
  had no Word of Recall. From turn 72,842 it stood in a corridor fighting white
  worm masses with a 1d3 Whip. It drank every cure by turn 75,579. The poison
  rule called the fight `lost (#1140)` from turn 75,629, while the Phase rule
  kept saying `the fight is not lost (danger 4, …): no Phase Door` until HP 3.
  It died with 12 Phase Door scrolls. The Half-Orc Paladin of
  [2026-12-02-p8-trackp-756-deaths](../2026-12-02-p8-trackp-756-deaths/README.md)
  died in the same pattern.
- **Same starts on `d6a9412c`.** Both survive to turn 100,000 there (zoo run
  47006011954; rebuilt and matched to that run's `play_sha256`). The Ranger's
  keys differ from key 108 (turn 359), the Druid's from key 613 (turn 1,701).
  Bisecting the five merges between the heads puts both at PR #1735 (#1732),
  and `6bac5b6f` with only `explore_mixed_not_in_stair_scum` at 0 plays the
  `d6a9412c` game key for key to turn 100,000 for both seeds. The rules that
  ended each game are unchanged between the two heads.

## Playing them

A play pack (X11 build of `6bac5b6f`, 4 saves per death) was built as
`~/borg-play/6bac-deaths`: `./play.sh ranger-1756050355 --to 1700` replays the
exact game to that turn. If you load a save and press Ctrl-Z, a new Borg takes
over and plays a different game.
