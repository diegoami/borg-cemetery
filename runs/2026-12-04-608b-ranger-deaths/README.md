# Track P 608b670a head status study: the two Ranger deaths (Zoo #756)

**Report:** [Two CL1 Ranger Deaths on 608b670a](https://claude.ai/artifact/8Dq7nexzAE3DtmNUFFKLjK) has the findings and each
death's last 50 recorded screens.

## Source

- borg-zoo runs [47283993610](https://github.com/diegoami/borg-zoo/actions/runs/47283993610)
  (`reborn-p8-release-608b670a-medium`, suite `classes-1800-medium`) and
  [47284000769](https://github.com/diegoami/borg-zoo/actions/runs/47284000769)
  (`reborn-p8-release-608b670a-full`, suite `classes-1800-full`),
  [diegoami/borg-zoo#756](https://github.com/diegoami/borg-zoo/issues/756).
- Specimen `4.2.6-reborn-rust-trackp-608b670a` (borg-reborn-rs track-p
  `608b670aefd1e4e2fe7825ed0af4cbc778a58616`, PR 1724 merged), profile
  `reborn-p8-release-gate-pilot-shipped`, 100,000 exact turns, shipped settings.
  The head's 1,800 starts (90 small, 270 medium, 540 big, 900 full; 200 per class)
  ended with these 2 deaths, both Rangers. The pilot tier's third Ranger death
  (High-Elf, Fang, CL2, turn 9,922) belongs to the control arm, main `c75c62e6`.
- Both bundles are `reproduced`. I replayed each death from birth with a recorder
  build of `608b670a` (Ubuntu 24.04.5, gcc 13.3.0, rustc 1.97.0, `LC_ALL=C.UTF-8`; the zoo
  used rustc 1.100.1) and the keys hash to the cells' `play_sha256`.
- Run pages: [medium](../zoo-reborn-p8-release-608b670a-medium-47283993610/README.md),
  [full](../zoo-reborn-p8-release-608b670a-full-47284000769/README.md).

## Dossiers

| Seed | Character | Killer | CL | DL (max) | Turn | Dossier |
|---|---|---|---:|---|---:|---|
| 413321922 | Half-Orc Ranger | a wild cat (2) | 1 | 1 (1) | 7,695 | [D-3636df40…](../../deaths/D-3636df40dd8f6101aa68d3727fa02f67b9e85fe6d4e17d6dd3336cecb2c89f4c/) |
| 1756050355 | Gnome Ranger | a wild cat | 1 | 1 (1) | 1,728 | [D-e63d7c8a…](../../deaths/D-e63d7c8a76551c38bbf20a2f3a6617d9467a9b694fb2e163d29973b0e63dc5f8/) |

**1756050355 is the same game as the 6bac5b6f death** [D-cc1647c9…](../../deaths/D-cc1647c9af35aca97f952e11c818e23bbfddf7a351c167bb4e64615f87b1e109/)
of [runs/2026-12-03-6bac-deaths](../2026-12-03-6bac-deaths/README.md)
(borg-cemetery [PR 214](https://github.com/diegoami/borg-cemetery/pull/214), not merged when this was
written, so those two links work after it merges). Both dossiers have the key-stream hash `d7787aad…`;
their IDs differ because the encounter family includes the build. One life, not two samples.

## Observations

Leads from each bundle's `messages.log`, the recorder's final frames, replays of the same seeds, and
local instrumented and counterfactual replays. Not measurements (RULES 14).

- **Same game, same death (1756050355).** The head played the identical 1,117 keys as `6bac5b6f`.
  `borg_combat_heal.rs` is unchanged between the two commits, and the diff of `borg_caution.rs` and
  `borg_fast_fragile.rs` has no healing line, so the earlier dossier's chain holds on the head.
- **The blocking rule is #1194's `quaff_for_reply`, in both deaths.** An instrumented copy of `608b670a`
  (stderr prints only; the keys still hashed to the cells') gave, at HP 1 next to the cat: #926's ban
  lifted (`banned=false`), modelled reply 18, `heal_due` true, a Cure Light Wounds restoring to
  `min(1 + 20, max HP)` = 13 (gnome, max HP 13) or 15 (half-orc, max HP 15), `covers_reply` false. The
  refusal also sets `legacy_wound_potions` false, which turns off the potion in `borg_heal`'s "Healing
  Level 1". The heal-band roll ran (20 and 13) and did not skip (band 6 skips below 1). Because
  `covers_reply` caps at max HP, a reply of 18 against a maximum of 13 or 15 can never pass, at any HP.
  Not the cause: an empty pack (3 and 4 Cure Light Wounds carried, none drunk), the fast-fragile ban,
  or the band roll. The 18 does not match the #842 model the Borg printed in the same log (7.8 damage a
  turn), the wild cat in `monster.txt` (two claws of 1d3, speed 120, at most about 12 in a player turn)
  or the worst turn observed (9 HP, 10 to 1 in both games). Where 18 comes from was not traced.
- **413321922 (new), from birth.** Shopping to turn 541 (3 torches, 3 Cure Light Wounds, 3 rations,
  46 arrows). Then 887 stair transits (444 descents) to turn 7,667 under "C exploration: nothing
  reachable left within the leash (#1098)" and "Stair scum" (371 up-scums): 8 shots, 1 melee swing (a
  giant white mouse, turn 2,423), 4 kills, still CL1, a 4th Cure Light Wounds at turn 5,855. At the
  444th DL1 arrival a Phase Door one step away pulled it off the staircase; two unseen wild cats clawed
  it (HP 15 to 10, turn 7,676). At HP 10/15 the #1066 landing sampler refused a Phase Door ("100
  never-seen landing grids of 100"). It shot one cat, claws at turns 7,681 and 7,686 took it to 1 HP, and
  it died at turn 7,695 on the up staircase it had just stepped onto. It carried 4 Cure Light Wounds and
  4 Phase Door. Melee played no part (Rangers keep shooting; the one swing was 5,272 turns earlier). The
  Phase Door path at HP 1 was not traced (no Phase note at that think).
- **1756050355 melee.** The 2 melee swings in the game: a scrawny cat in town (turn 41) and the cat at
  turn 1,710 (the #842 attack-on-sight attack 1 for an adjacent target). 14 shots, 3 Cure Light Wounds, no
  Phase Door.
- **The pattern, as far as it goes.** Both are "CL1 Ranger, wild cat, DL1". Shared: a small body (max HP
  13 and 15; a wild cat does up to about 12 a player turn) and a long CL1 window (Rangers' median turn to
  CL2 is about 4,900 in this head, the slowest of the nine classes, just ahead of Paladin; 187 of 200 Rangers were still CL1 at turn
  1,728 and 44 at turn 7,695). Seed luck: a DL1 wild cat (native to DL2) near the stairs at those turns,
  met while the Borg walked to a floor item. Rangers are not the lowest-HP class (hit die 5; Mage 0, Druid,
  Priest and Necromancer 2), and two deaths cannot separate a class effect from chance (both on the same
  class: 1 in 9).
- **Counterfactual (one local fresh replay per seed, not samples).** With `explore_mixed_not_in_stair_scum`
  at 0 (#1732, "shipped on under RULES 28; not measured") both starts diverge early (key 108 for
  1756050355, as in the 6bac dossier; key 136 for 413321922) and both are alive at turn 100,000, CL6, DL2
  maximum. It shows the death is not forced, not that the setting is the cause. It makes the setting
  the first thing for the zoo to measure on Rangers.

## What would have saved them (added after the first version)

Local replays of the same starts, one fresh Borg per seed, identical to the deaths up to the key shown.
Single games, not samples, and the "hack" rows use a patched copy of the source (RULES 4: nothing here
re-runs or rewrites a zoo result). Leads, not measurements (RULES 14).

| Change | 1756050355 (gnome) | 413321922 (half-orc) |
|---|---|---|
| Cure Light Wounds forced at HP 1 (hack: the #1194 check passes when the reply is at least max HP) | key 1114 (turn 1,718): drank to 13, took 2 claws (HP 9), one swing killed the cat, CL2; alive at turn 100,000, CL6 | key 3671 (turn 7,688): drank to 15, 3 claws (HP 8), fought on; alive at 100,000, CL5 |
| Walk to the stairs at first sight (hack: `attack_on_sight` off from that turn) | key 1069 (turn 1,680): 2 steps, `<` at turn 1,700, the cat 2 grids behind, untouched; alive, CL6 | key 3658 (turn 7,678): 1 step onto the stairs, 2 claws (HP 10 to 6), `<` at turn 7,688; alive, CL6 |
| `attack_on_sight` 0, whole game or Rangers only (`borg_param_attack_on_sight__ranger`, accepted) | as above (diverges at the first sight) | diverges at key 1279 (turn 2,423, the mouse); no cat met; alive, CL6 |
| `fast_fragile_policy` 0 | key-identical death | key-identical death |
| `stair_scum_slack_steps__ranger` 2, 1, 0 (shipped 3) | key-identical death | key-identical death |

- **The potion buys one turn, and walking away works too.** After the drink the cat still threatened 87%
  and 96% of the Borg's HP per modelled turn; both won on the next rolls.
- **Stair scum did not walk them too far out.** The items were 3 and 1 steps from the stairs. The strict
  safe walk at 13 to 15 HP is already 3 to 4 steps (4 HP charged per monster action, the monster first seen
  2 to 3 grids away; at 6 per action it is 2 to 3), so slack changes nothing. The model accepts a walk
  costing 12 of 13 HP, with no margin, while a cat round does up to 6 and 9 was seen in one player turn.
  In the half-orc's game the cats were unseen until adjacent.
- **The real conflict is the fast-fragile rule.** #842 attacks the cat on sight and allows only Phase Door
  or stairs underfoot, so the retreat stair scum planned for is overridden. Filed as
  [Parametrized-Borg#1745](https://github.com/diegoami/Parametrized-Borg/issues/1745) (the repository
  formerly named borg-reborn-rs): at low HP, check whether the stairs can be reached before attacking.

## Playing them

A play pack (X11 build of `608b670a`, 4 saves per death) was built as `~/borg-play/608b-rangers` on the
session's machine: `./play.sh ranger-413321922 --to 7395` and `./play.sh ranger-1756050355 --to 1700`
replay the exact game to that turn. Loading a save and pressing Ctrl-Z starts a new Borg that plays a
different game. The dossiers here are seed dossiers without a recording; their `watch.sh` is not the way to
watch them.
