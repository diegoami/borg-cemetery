# The ironfist priest death of the reborn-home-budget-ship Warrior (track-p 1c9f3ed9)

Source: borg-zoo run [46223496874](https://github.com/diegoami/borg-zoo/actions/runs/46223496874), experiment `reborn-home-budget-pilot` (issue 834), suite `classes-9-full-3m`, 3,000,000 turns, 9 paired starts. The death is in the `reborn-home-budget-ship` arm; the control arm (`reborn-home-budget-off`) also died on this seed, much later. The game was replayed from birth with the commit's own recorder build and its key log (142,812 keys) matches the zoo cell's `play_sha256` (`d6ae08a5…`). One replay detail: the zoo cell plays with the bundle's `user/pborg.yaml`, which the death-report scripts did not copy at first, and the keys differed from the first key until it was.

Report with the last 100 recorded screens (private page): https://claude.ai/artifact/EEh3ri88Bt5xW112XnFy49

| Dossier | Seed | Character | Killed by | Turn | CL / DL | Control (same seed) |
| --- | --- | --- | --- | ---: | --- | --- |
| [D-79e2b7609b10](../../deaths/D-79e2b7609b10a7b35c26dd4c927b7c39d38e817e5d95a1092b6c5eae8061dce4/README.md) | 212818316 | Human Warrior | an ironfist priest | 771,006 | 17 / 7 | died at turn 1,069,484, CL22, DL15, to a giant clear centipede |

## Observations

- **The fight was not chosen.** At turn 770,643 the Borg had 185/185 HP and 11 healing potions. A metallic green centipede (12 HP) came into view with danger 675 and the Borg read its last Scroll of Teleportation. It walked toward a staircase (path cost 71), found a trap and logged `# Disarming a trap`. `You set off the strange rune!` / `You are enveloped in a cloud of smoke!` is the rune of summoning (`trap.txt`, `SUMMON:ANY`). It brought an orc tracker, an ironfist priest and Lagduf, the Snaga (190 HP) next to it. `borg_flow.rs:1818` disarms a known trap on the flee path unless a scary monster is flagged on the level.
- **The priest** (`monster.txt`: depth 12, speed 120, spells `BLIND | WOUND | CONF | DARKNESS | HEAL`, 1 in 5) is out of depth on DL7 only because of the rune. In the fight the log counts 4 blinding flashes (2 resisted), 3 darkness, 4 confusions and 4 curses. Hits taken: Lagduf 32, priest 25, orc tracker 11, "Someone" (blind) 19.
- **11 potions in about 31 player turns** (4 Cure Critical, 4 Cure Serious, 3 Cure Light, all by turn 770,880). 4 cleared blindness and 3 cleared confusion (one did both), so 6 of the 11 were status cures. The priest blinded it again at 770,906 and it stayed blind for the last 100 game turns, confused at the end.
- **Phase Door was refused at all 22 emergency checks** although the Phase rule allowed it each time (`fight looks lost (danger 284)`). Scary landing grids were 92 to 100 of 100. In 20 of the 22, 89 to 97 of the sampled grids were "never seen" (#1066 `escape_phase_unknown_scary`, off below 50% HP; `params.rs:95`). The last two refusals, at HP 89 and 54, still counted 100 scary. 15 fell before the final blindness, 7 after (no scroll can be read blind). 34 Phase Door were in the pack at death.
- **Flight Recall was refused** at 22 thinks for `unmodelled spell/status risk from 2 reachable monsters` (first exposure 863.55 HP over 34 world ticks) and at the last 2 for exposure 10.25 HP. 18 Word of Recall were in the pack. Recall fires 15 to 34 player turns after the read (`effect-handler-general.c:1145`); the fight was about 31.
- **Unused at death:** 3 Potions of True Seeing (engine effect `CURE:BLIND`) and 1 Potion of Speed. `borg_caution.rs:388` lists mushrooms, Cure Light/Serious/Critical, staffs and Healing as blind cures, not True Seeing, which the Borg uses only as Detect Invisible. The fatal fight never considered speed; the last Speed was spent at turn 761,941 on a salamander and a scout (danger 110).
- **The paired control says nothing about this death.** The two arms split at game turn 225,268: the ship arm kept a spare War Hammer the off arm dropped (`town_home_melee_spares`), and the games differ from there.

## Follow-up

- True Seeing as a blindness cure, behind a flag that ships at 1 (owner, 2026-11-29): [Parametrized-Borg#1499](https://github.com/diegoami/Parametrized-Borg/pull/1499), issue [Parametrized-Borg#1498](https://github.com/diegoami/Parametrized-Borg/issues/1498). On this game, with the flag on, a replay from birth matches the original until turn 770,911, where the Borg quaffs True Seeing, and it was alive at turn 900,000 (CL19, max DL8). One game on a patched copy of the specimen, not a rate.

## Not checked

- What produced danger 675 from a 12-HP centipede at turn 770,643.
- Whether Phase Doors would have landed safely without #1066 (the sampled landings are not recorded), and whether Recall or True Seeing would have saved the game. No counterfactual replay was run and no save was loaded into a fresh Borg.
- Who the two unseen monsters killed while blind (`You have killed it`, turns 770,911 and 770,947) were.
- The dossier's `assessment.json` stays `unassessed`; this note is not an upgrade of it.
