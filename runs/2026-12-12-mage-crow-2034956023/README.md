# Hobbit Mage killed by a crow on DL1 (borg-zoo run 48892161941, #1010)

**Report:** [Hobbit Mage killed by a crow](https://claude.ai/artifact/EzzV5CgC6pHTsxeXD4RiSp)
has the findings, the engine citations and the last 100 recorded screens.

## Source

- borg-zoo run [48892161941](https://github.com/diegoami/borg-zoo/actions/runs/48892161941),
  experiment `pborg-main-edf654a3-b900`, suite `classes-1800-b-900`, profile
  `pborg-edf654a3-default`, [diegoami/borg-zoo#1010](https://github.com/diegoami/borg-zoo/issues/1010).
- Selection: seed 2034956023, the only death of the run (1,800 starts, 900 per build).
- Both builds played it identically: main `76da49c5128312f99338efba5db6dafd41cc6163`
  (specimen `4.2.6-reborn-rust-main-76da49c5`) and main
  `edf654a36b09ee21d0b5628b4352a9ce8a19647c` (specimen `4.2.6-reborn-rust-main-edf654a3`).
  The play hash is `d5adb6f84fb9bf311f3cf37fd434769e94f7fbe46389a0cf4889f8245abfe020`, with 416 keys
  and death at game turn 1,404. The bundles' `keys.log`, `messages.log` and `state.log` are
  byte-identical between the builds.
- Both bundles are `reproduced`. A recorder build of each commit replayed the death
  from birth, and both replays' keys hash to the cell's `play_sha256`. The 569 recorded
  screens are identical between the two builds.
- Run page: [runs/zoo-pborg-main-edf654a3-b900-48892161941](../zoo-pborg-main-edf654a3-b900-48892161941/README.md).

## Dossiers

| Seed | Character | Killer | CL | DL | Turn | Build | Dossier |
|---|---|---|---:|---|---:|---|---|
| 2034956023 | Hobbit Mage | a crow | 1 | 1 | 1,404 | 76da49c5 | [D-28d1b13d…](../../deaths/D-28d1b13d13b1a4d078b10c52d925dd0fb29b47a9fedb1f8275152d6e0c4f4bff/) |
| 2034956023 | Hobbit Mage | a crow | 1 | 1 | 1,404 | edf654a3 | [D-4be0e67c…](../../deaths/D-4be0e67c543ff882b78dba77b8b97b178f5b17f7cd108ee4b07a42cca193b28c/) |

These are one game played by two builds, not two samples.

## Observations

These come from the bundles' `messages.log`, `state.log` and `trace-core.jsonl`, and
from the recorder's screens. They are leads, not measurements (RULES 14).

- **Stair scum, then one step off the staircase.** From turn 1,231 the Borg went down to
  DL1 26 times. Each time it arrived on an up staircase and went back up
  (`# Stair scum: nothing left inside the safe area; taking the stairs up.`). On the
  26th arrival, at turn 1,381, it walked one grid south to pick up a Robe
  (`# Flowing toward item at cost 1`). It carried the Robe and did not wear it: AC 0.
- **The wild dog, then an unseen crow.** At turn 1,392 the Borg cast Magic Missile at
  a wild dog four grids away with its last SP (danger 0 in the trace). The other SP had gone on
  `# Testing untried spell/prayer` in town at turn 1,231. The dog died. A crow that had
  never been on screen bit twice (HP 7 → 4).
- **Every escape refused at turn 1,402:**
  - the stair run: `# Fast-fragile: the stairs are 1 steps off, outside stair scum's leash: no run (#1745)`;
  - Phase Door: `# Phase (fast-fragile): no, 98 never-seen landing grids of 100 (at most 75) (#1066)`;
  - Cure Light Wounds: not tried, because HP 4/7 is above `fast_fragile_heal_floor: 50`.

  It threw a flask of oil (`The Flask of oil breaks.`, a miss). The crow bit twice more and the Mage died.
- **Unused at death:** 6 Potions of Cure Light Wounds, 2 Scrolls of Phase Door,
  25 Flasks of oil, Word of Recall (`# Not deep enough to recall`), Detect
  Invisible, and the up staircase one step north.
- **Engine** (cited in the report, at `edf654a3` / engine `57ec343de`; the cited files are identical at
  `76da49c5`): the crow is speed +10, 9 HP on average, AC 14, two BITE 1d3 blows, and
  sleepiness 0 (`lib/gamedata/monster.txt:1151–1163`). It gets two moves per player move.
  A thrown flask of oil does 9–36 damage (`src/player-attack.c:577`, `1297`), so any hit kills.
  Our estimate is about 76% to hit; that number is not measured.
- **Comparison, the same suite (edf654a3, all 100 Mages scanned in the raw artifacts):**
  43 met a crow and 42 lived to the cap. Four first saw one at CL1: this death,
  Hobbit Mage 1605890254, Half-Elf Mage 869426761 and Elf Mage 230488210. Each of the
  three survivors stood on the up staircase when the crow appeared and left in one key
  (`stairs 0 steps off, inside stair scum's leash: running to the stairs`, or stair scum's
  own exit). Two of them had just killed a wild dog and were resting on the staircase.
  At turn 1,331 of this same game, a fruit bat was in view on arrival, and the Borg,
  standing on the staircase, left at once.

## Hypotheses (not measured)

1. The item take off the staircase, followed by the fight from that grid, is the decision
   that put the Mage where none of the stair escapes applied. It is observed in the replay
   and contrasted with the three CL1 survivors.
2. The Phase Door never-seen gate refused a Phase the rule allowed. Whether a Phase into
   unknown grids beats a single throw at 4 HP is unknown. This comes from the source and the notes.
3. The throw itself was probably not the mistake: any hit kills, and every other action
   from that grid cost a turn of about 7.6 expected damage against 4 HP. This is engine
   arithmetic and an estimate.
4. The "outside the leash" refusal at one step is likely the cut-off test
   (`borg_stair_scum.rs:551–553`) on a barely seen level. This is a source reading, not checked
   with a map dump. Even allowed, the run likely costs a bitten turn.

## Next evidence

- A counterfactual replay from the play pack's exact game (`./play.sh mage-2034956023 --to 1381`,
  or `--to 1392`). At each fork, force one alternative: stay on the staircase and skip the Robe;
  leave instead of attacking the dog; or at 1,402 read Phase, quaff CLW, or step to `<`. Each fork
  is a continuation of this life, not an independent sample.
- A dump of stair scum's safe-area map at turn 1,402, to confirm why the grid was outside it.
- Any rule change goes to the zoo as a comparison over many starts.

## Play pack

`~/borg-play/mage-crow-2034956023` was built by `play_pack.py` (borg-zoo's death-report
skill) from `edf654a3` in the cloud session that wrote this case, not on the owner's machine.
Its replay matched the zoo play hash, and it has saves at game turns 1, 404, 1,104 and 1,401.
The exact game is `./play.sh mage-2034956023 --to TURN`. Loading a save and pressing Ctrl-Z
starts a new Borg with empty memory, which plays a different game.
