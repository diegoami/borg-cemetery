# Track P head 608b670a deaths: the 100k and 500k status studies (Zoo #756)

**Report:** [Five Deaths on the Track P Head 608b670a](https://claude.ai/artifact/Pb6bxYEBoay86QLyKGMi1B)
has the findings and each death's last 50 recorded screens.

## Source

- borg-zoo runs, all specimen `4.2.6-reborn-rust-trackp-608b670a` (borg-reborn-rs
  track-p `608b670aefd1e4e2fe7825ed0af4cbc778a58616`, PR 1724 merged), profile
  `reborn-p8-release-gate-pilot-shipped`, [diegoami/borg-zoo#756](https://github.com/diegoami/borg-zoo/issues/756):
  - [47283993610](https://github.com/diegoami/borg-zoo/actions/runs/47283993610), `classes-1800-medium`, 100,000 exact turns
    ([run page](../zoo-reborn-p8-release-608b670a-medium-47283993610/README.md));
  - [47284000769](https://github.com/diegoami/borg-zoo/actions/runs/47284000769), `classes-1800-full`, 100,000 exact turns
    ([run page](../zoo-reborn-p8-release-608b670a-full-47284000769/README.md));
  - [47299552820](https://github.com/diegoami/borg-zoo/actions/runs/47299552820), `classes-1800-full-500k`, 500,000 exact turns, starts 901 to 1800
    ([run page](../zoo-reborn-p8-release-608b670a-500k-full-47299552820/README.md)).
- Selection: every death of these three cells, six death cells in four distinct games. All bundles are `reproduced`.
- A recorder build of `608b670a` (Ubuntu 24.04, gcc 13.3.0, rustc 1.100.1, `LANG=C.UTF-8`) replayed each distinct
  game from birth, and its keys hash to the cell's `play_sha256`. The Gnome Ranger's 500k cell has the same
  `play_sha256` (`d7787aad…`) as its 100k cell, and as the 6bac5b6f block's Ranger.

## Dossiers

| Seed | Character | Killer | CL | DL (max) | Turn | Cell | Dossier |
|---|---|---|---:|---|---:|---|---|
| 1756050355 | Gnome Ranger | a wild cat | 1 | 1 (1) | 1,728 | 100k full | [D-e63d7c8a…](../../deaths/D-e63d7c8a76551c38bbf20a2f3a6617d9467a9b694fb2e163d29973b0e63dc5f8/) |
| 1756050355 | Gnome Ranger | a wild cat | 1 | 1 (1) | 1,728 | 500k full (repeat of the above) | [D-e63d7c8a…](../../deaths/D-e63d7c8a76551c38bbf20a2f3a6617d9467a9b694fb2e163d29973b0e63dc5f8/) |
| 413321922 | Half-Orc Ranger | a wild cat | 1 | 1 (1) | 7,695 | 100k medium | [D-3636df40…](../../deaths/D-3636df40dd8f6101aa68d3727fa02f67b9e85fe6d4e17d6dd3336cecb2c89f4c/) |
| 391810999 | Half-Orc Warrior | Orfax, Son of Boldor | 10 | 7 (7) | 248,817 | 500k full | [D-7b263cbd…](../../deaths/D-7b263cbd71a9d3eb4428b905470966ecddcae586651865b620c769eb670a4251/) |
| 705812394 | Gnome Blackguard | a kobold shaman | 12 | 5 (5) | 327,447 | 500k full | [D-cd645207…](../../deaths/D-cd6452071f63f4192515975e41413eaddc8fe6e92fb59f97b0f3a1fdd8be3c5a/) |
| 886876758 | Elf Blackguard | a blacklock mage | 13 | 6 (7) | 496,042 | 500k full | [D-591137f7…](../../deaths/D-591137f770a31f446cfa1868bd164bc8b4f882477e8e054b2feb275f0c856806/) |

The Gnome Ranger's predecessor on the 6bac5b6f block is
[D-cc1647c9…](https://github.com/diegoami/borg-cemetery/tree/runs/2026-12-03-6bac-deaths/deaths/D-cc1647c9af35aca97f952e11c818e23bbfddf7a351c167bb4e64615f87b1e109)
([PR 214](https://github.com/diegoami/borg-cemetery/pull/214),
[case](https://github.com/diegoami/borg-cemetery/tree/runs/2026-12-03-6bac-deaths/runs/2026-12-03-6bac-deaths)): same seed,
turn and key stream. Its dossier is not on `main` (that PR is open), so the head's copy has a separate id.

## Observations

These come from each bundle's `messages.log`, the recorder's final frame, an instrumented rebuild for the Rangers
(notes only; its keys hash to the cell's) and the engine's `monster.txt`. They are leads, not measurements (RULES 14).

### The mid-game deaths (new territory of the 500k cap)

The three share a shape: a speed +10 caster or caster party at CL 10 to 13 on DL 5 to 7, a fight in contact that
emptied the whole cure stock (42, 26 and 23 cures), and a way out that was refused or unavailable while HP was high.
All three died carrying Phase Door (32, 21, 42) and Word of Recall (4, 4, 3).

- **Warrior 391810999, Orfax (CL10, DL7, 137 HP).** Orfax (speed 120, 120 HP; BLINK, CONF, HEAL, SLOW, TELE_TO,
  S_MONSTER) was seen at turn 247,788 at distance 4. The Warrior threw a dagger, shot 3 pebbles, then meleed with a
  Rapier (1d6): Orfax 120 to 48 HP by turn 247,854, healed back to 108 by 248,783. Orfax slowed the Warrior 4 times,
  summoned a giant spider (about 100 poison bites), a baby green dragon (poison breath), later a baby multi-hued
  dragon and a brown mold, and pulled it back with TELE_TO twice. It drank 42 cures from 247,862 to 248,619 (35
  Cure Light Wounds, 6 Serious, 1 Critical; HP 89 to 23 in the first 187 game turns). Combat-heal notes show a
  modelled reply averaging 49 HP (maximum 77) against a +20 potion. Evaluated and refused: Phase "fight is not
  lost" 17 times; the landing test (#1066) "no" at the emergency level 7 times, Phase read 7 times, all at HP 40 or
  less; flight Recall refused 4 times ("unmodelled spell/status risk ... 334.58 HP during 34 world ticks"). "Fleeing
  and leaving the level (scaryguy)" 16 times with no stair route known (13 times "unable to flow to up stairs").
  Decisive missed action: leaving contact in the first ten player turns, at HP 117 to 137 with 35 CLW and 39 Phase.
- **Gnome Blackguard 705812394, caster party (CL10 to 12, DL5).** It entered the level at 326,148 with feeling
  "anxious" (index 4; #1701 leaves 1 to 3, so it never fired). Apprentices, kobold shamans (11 HP), orc shamans and a
  blacklock mage. 26 cures drunk (14 Critical, 10 Light, 2 Serious) from 326,571 to 327,207; 18 were status cures,
  12 Critical for confusion (11 at 85% HP or more) and 6 Light for blindness. A Wand of Wonder was aimed as an
  "Emergency" attack 21 times; about 15 kills and two levels. After the stock was gone: "heading up (too deep: 2
  cure)", nearest up stair at cost 93, Phase read 7 times (HP 68 down to 7), Phase "monsters at range, the race
  against the adjacent ones not certified: no wait" 21 times, flight Recall refused 7 times. Killed by a kobold
  shaman's curse at HP 7. Decisive missed action: spending Cure Critical Wounds on confusion at full HP against
  11-HP casters that recast it, instead of killing the confuser or leaving.
- **Elf Blackguard 886876758, blacklock mage (CL13, DL6).** Arrived at 495,480 on another "anxious" level. The mage's
  venomous cloud began the fight at 495,619 with HP 96/122 and an up staircase 8 steps away. In 42 player turns:
  blind 6 times, confused 21 times, poisoned 16 times; 23 cures (8 Light, 8 Serious, 7 Critical), 12 of them status
  cures; the last at 495,951. Phase "fight looks lost" 18 times, at HP 117, 89, 99, 74 and 90 while clear-headed; each
  time the landing test (#1066) answered "no, 100 scary landing grids of 100 (at most 75), 96 to 99 never seen" at
  all five escape levels. Phase read 0 times. It died confused ("There is a wall in the way!" 4 times) and blind,
  "Flowing toward up-stairs at cost 7". Decisive missed action: the stairs, or one Phase Door, in the first ten turns.

Do they share a pattern? Yes, as leads: the #1066 landing-grid test and flight-Recall refusal while HP is high, the
#1194 combat-heal policy drinking potions that cover one modelled reply but not the race, and the confusion and
blindness cure rules spending the stock at near-full HP. One death each is not a rate. Whether any one change would have
saved them is not tested.

### The CL1 Rangers

- **Both: the `quaff_for_reply` veto.** At HP 1/13 (Gnome) and HP 1/15 (Half-Orc) the #926 rule set the attack aside
  and lifted the heal ban ("a cure is allowed", printed twice). `quaff_for_reply` (#1194) then modelled the reply as
  18 and found `min(HP + 20, max HP)` = 13 (or 15) below it for all three cures (+20, +40, +60), and its refusal set
  `legacy_wound_potions` false, which also turned off the potion in "Healing Level 1" (its conditions held; the roll
  was 20 for the Gnome and 13 for the Half-Orc, not the cause). The Borg then fled toward the stairs and died to the next
  claw. 18 is above a CL1 Ranger's maximum HP, so no potion can pass this test. Carried: Gnome 3 CLW; Half-Orc 4 CLW,
  4 Phase Door (flavour unknown), Word of Recall, 68 arrows. The Half-Orc stepped one square off its arrival staircase
  for a Phase Door scroll, met two wild cats, shot once, and died within two steps of the stairs; no melee.
- Nothing is proposed here; the fix prompt for the veto is with the owner.

## Playing them

A play pack (X11 build of `608b670a`, saves per death) is at `~/borg-play/608b-head-deaths`:
`./play.sh <name> --to <turn>` replays the exact game. A loaded save with Ctrl-Z starts a new Borg and plays a
different game.
