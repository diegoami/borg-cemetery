# Case 1 (viewer: death 3): the Paladin's sequence from the first louse

Half-Troll Paladin 1647850739, died to a giant white louse at game turn 23,927 on DL1 (CL11, HP 130). From the zoo cell's raw `messages.log` and `trace-core.jsonl` (500k run 47663998789); the replay matches the cell's `play_sha256` (`8183e7a4af94bd78`). "New lice in the Borg list" counts the Borg's own `# Creating a monster 'giant white louse'` notes, one per louse the Borg first tracks: a floor on the births, not a count of them. Game turns are 10 per player turn at normal speed.

## From the first sighting to the first leave note (8,418 to 9,327)

| game turn | what happens |
|---|---|
| 7,888 | Arrives on DL1 from town by the down staircase (CL3, HP 42/42), standing on an up staircase. |
| **8,418** | **First louse sighting** (tracker entry 1, 1 HP) at (45,63), 530 turns after arrival, HP 42/42. "Attack on sight: giant white louse (breeder), 1 HP (#760)". |
| 8,428 to 8,798 | The Borg explores ("Flowing toward dark-mix"), attacks lice on sight when they come into view (`fight_before_flight`), 15 new lice entries, no bite yet. |
| 8,798 / 8,808 | First bite (HP 41/42); first louse killed. |
| 8,821 | "Leaving (breeders: 1 known, 0.25 births a turn at 400%, 1.00 kills a turn, 5 thinks in a row) (#1740)". |
| 8,844 | "Not leaving: no breeder known any more (#1740)" (the Paladin levels up: HP 40/51). |
| 8,937 to 9,000 | `borg_flow_old`, then `borg_recover` (rest), HP 45 to 48 of 51. |
| 9,007 onward | `borg_flow_kill`: "Flowing toward kill" at each louse in view (the hunt-before-take walk). **The game splits from the earlier head here, at 9,175** (`caution_breeder_hunt_before_take`; see the case page). |
| 9,241 | "Leaving (danger high, no ranged attack) (#1770)", "Fleeing ... (Looking for any stair)": the Paladin has no ranged attack. HP 51/51, danger 2. |
| 9,327 | "Breeders cannot be stopped: 4 known, 0.60 births a turn, 1.00 kills a turn (best attack 3 damage), 5 thinks in a row, danger 6, HP 51" (#1740). |

## 9,330 to 9,700: leaving is set and the Borg does not leave

`goal.leaving` and `goal.fleeing` stay set from 9,241. Every think alternates between "Fleeing and leaving the level (Looking for Up Stair)" flows (`borg_flow_dark`, `borg_flow_old`, `borg_flow_spastic`, one `boost_bravery_1` run: "heading up (bored and unable to dive: 9 clevel)") and `borg_attack` on a louse in reach (1 louse killed per think, HP 41 to 51 of 51). "Flight Recall forecast" and "Refusing flight Recall ... modelled contact exposure 87 HP during 34 world ticks, HP 51 (#758)" start at 9,241 and then appear in about 12 of every 100 thinks to the end. At 9,667 the first Cure Light Wounds is quaffed (HP 42/61, "modelled reply 2", #1194). At 9,690 `borg_flow_stair_less` "Flowing toward up-stairs at cost 5" (the staircase is five steps off, HP 59/61) and the next think (9,700) is `borg_attack` again.

## 9,418 to 23,417: fifteen thousand turns at near full HP

| game turns | thinks | new lice in the Borg list | lice killed | swings at lice | HP range / max | Recall refusals | "unable to flow to up stairs" | most common checks |
|---|---:|---:|---:|---:|---|---:|---:|---|
| 8,418-9,417 | 110 | 47 | 17 | 17 | 40-51 / 51 | 19 | 0 | fight_before_flight 36, borg_flow_old 30, borg_flow_dark 22 |
| 9,418-10,417 | 157 | 157 | 86 | 96 | 41-73 / 77 | 118 | 21 | borg_attack 84, borg_caution 17, boost_bravery_1 15 |
| 10,418-11,417 | 164 | 356 | 96 | 107 | 70-77 / 83 | 119 | 2 | borg_attack 96, borg_flow_kill 27, borg_caution 23 |
| 11,418-12,417 | 155 | 203 | 80 | 86 | 76-83 / 83 | 135 | 19 | borg_attack 80, borg_flow_dark 31, borg_flow_kill 18 |
| 12,418-13,417 | 160 | 242 | 90 | 99 | 81-90 / 90 | 136 | 5 | borg_attack 90, borg_flow_kill 25, borg_flow_stair_less 15 |
| 13,418-14,417 | 148 | 270 | 72 | 78 | 86-90 / 90 | 106 | 7 | borg_attack 71, borg_flow_kill 23, borg_flow_stair_less 22 |
| 14,418-15,417 | 151 | 261 | 78 | 90 | 85-90 / 90 | 118 | 4 | borg_attack 78, borg_flow_kill 28, borg_caution 13 |
| 15,418-16,417 | 160 | 207 | 87 | 92 | 84-107 / 107 | 130 | 9 | borg_attack 87, borg_flow_kill 28, borg_flow_stair_less 16 |
| 16,418-17,417 | 146 | 213 | 69 | 76 | 103-107 / 107 | 107 | 9 | borg_attack 69, borg_flow_stair_less 26, borg_flow_kill 23 |
| 17,418-18,417 | 129 | 102 | 44 | 50 | 105-107 / 107 | 81 | 9 | borg_attack 44, borg_flow_stair_less 35, borg_flow_kill 17 |
| 18,418-19,417 | 174 | 426 | 110 | 120 | 103-107 / 107 | 122 | 5 | borg_attack 110, borg_flow_stair_less 19, borg_caution 17 |
| 19,418-20,417 | 166 | 363 | 99 | 109 | 103-114 / 114 | 122 | 6 | borg_attack 99, borg_flow_kill 22, borg_flow_stair_less 17 |
| 20,418-21,417 | 185 | 486 | 123 | 127 | 103-114 / 114 | 137 | 0 | borg_attack 123, borg_flow_kill 29, borg_caution 21 |
| 21,418-22,417 | 190 | 517 | 132 | 142 | 111-114 / 114 | 152 | 0 | borg_attack 132, borg_flow_kill 28, borg_caution 20 |
| 22,418-23,417 | 193 | 555 | 141 | 159 | 82-114 / 114 | 180 | 60 | borg_attack 138, borg_caution 25, borg_flow_kill 20 |
| 23,418-24,417 | 109 | 218 | 89 | 105 | 0-95 / 130 | 47 | 50 | borg_caution 70, borg_attack 25, healing_restock_return 14 |
The Paladin's max HP rises 51 to 114 in this stretch (CL3 to CL10 on louse kills) and its HP stays within about 10 of the maximum for the first 14,000 turns; the lice never threaten it. The Borg kills about 1 louse per `borg_attack` think and 15 to 35 of the roughly 150 thinks per 1,000 turns are `borg_flow_stair_less` ("Flowing toward up-stairs"), none of which arrives; "unable to flow to up stairs" is rare (0 to 21 per 1,000 turns) until 22,418. The Borg stands on 35 distinct grids from 9,327 on, most of them (68,45) and (69,45). New lice entries per 1,000 turns grow from about 200 to 555 by 22,418.

## 22,418 to 23,927: the last 1,500 turns

- **From about 23,300** the Borg reports "Possibility of being surrounded (monsters/safegrids)" with 11 to 17 lice in reach against 0 to 4 safe grids; thinks alternate between `borg_attack`, `borg_caution` ("Backing up to 70,45 (46 > 20)") and `healing_restock_return` ("Flowing toward up-stairs at cost 21 to 33", the route to the up staircase is 21 to 37 steps). HP 96/114 at 23,306, 82/114 by 23,400, flat until 23,550.
- **23,640** is the turn the slide starts: a burst of 22 new louse entries in one think, danger 72, HP 85/114. From then every think is `borg_caution`; HP goes 85, 73, 60, 50, 42, 35, 29, 25, 21, 16, 14 at 23,640, 23,655, 23,679, 23,691, 23,712, 23,727, 23,739, 23,751, 23,772, 23,784, 23,806. The Borg kills one louse per think and takes 1 to 3 bites a think. The pack has no cure potion left (4 quaffed during the game).
- **23,860** at HP 13/130 (danger 32) the Borg reads its last Phase Door ("Phase (escape 1 emergency): done ... nearest awake monster 1"). Then `healing_restock_return` flows toward the up stairs at cost 37, 32, 31, 30 for 60 turns while HP stays 10 to 14 and lice entries rise.
- **23,910 to 23,927**: `borg_attack` at HP 6, 4, 3, a last `healing_restock_return`, and the death at 23,927.
- Word of Recall is in the pack the whole time: "Refusing flight Recall: modelled contact exposure 347.81 HP during 34 world ticks, HP 3 (#758)" is the last note before death (1,829 refusals in the game).

## What this shows and what it does not

- The Paladin sees the first louse on turn 8,418, 530 turns after arriving, and every rule that matters for the stay is already visible within 1,000 turns of that: `leaving` is set three times (8,821 by #1740, 9,241 by #1770, 9,327 by #1740), and none of them gets the Borg onto the staircase it stood on at 7,888.
- The Borg never had to be in danger to stay: for 14,000 turns it was healthy, levelling, and the leave goals were set. Why the up-stair flow did not arrive from 9,330 on is **not established**: the notes name the flow ("Flowing toward up-stairs at cost N") and, 206 times, "Bored but unable to flow to up stairs", but not what blocked it (lice in the corridor is a guess, not checked).
- Not established: whether a Recall read at full HP, before 22,418, would have completed (#758 refused it by a modelled 87 to 348 HP contact exposure; the model was never tested against a real read).

## Replays with the two switches under trial (descriptive; not a measurement)

Source: Parametrized-Borg branch `claude/peaceful-lovelace-h8acyf` (no PR), commits `bd6e167f` / `7e147553` / `0f857370` (`caution_breeder_push`, first named `caution_surround_push`) and `607a8da0` (`caution_breeder_trail`), both shipped at 0. Each replay is one start (Half-Troll Paladin 1647850739), from birth, with the setting given as `BORG_PARAM_<NAME>=1`.

**Switches at 0.** The keys are byte-identical to the zoo cell (7,577 keys, `8183e7a4af94bd78`), dying to the giant white louse at 23,927. The other three non-Druid starts (Blackguard 312081895, Rogue 917392404, Human Blackguard 1348005521) are also identical with the switches at 0 and at 1 on the push build: the push never fired in them. The two Druid starts differ from the zoo by design (the branch carries `stair_scum_max_hp__druid: 30`).

**`caution_breeder_push` = 1** (a departing Borg among breeders only, danger under 50% of HP and a free staircase within 8 grids does not retreat or back away). The first different key is at game turn 9,703. The Borg fights through and leaves by the up stairs at 9,810 (16 lice killed from 9,690 to 9,900, no retreat note in that window). Alive at game turn 100,000, CL5, DL1 (stair-cycling, 6,716 of 10,134 player turns resting); not diagnosed.

**`caution_breeder_trail` = 1** (after a breeder kill with none in view, search on from where it died for 60 Borg turns). From birth it fires on a white worm mass kill at 3,634, the game takes another path and never meets the lice, so the lice case cannot be reproduced that way. Run on a scratch build that ignores breeder kills before game turn 8,400 (not the committed code, not in the repository): the first different key is at 8,428, the first think after the first kill (control steps west, trail steps east).

| game turn | trail-on replay (scratch build) |
|---|---|
| 8,418 | first louse at (45,63) killed with a flask of oil |
| 8,428 | "Breeder trail: searching on from the last breeder kill at 45,63 (7 grids to search)": east |
| 8,438-8,448 | second louse at (45,64), next to the first kill; one flask misses, one kills it |
| 8,458-8,540 | the trail goes on east (6 grids to search); rock lizards met, one killed |
| 8,859 | "Breeder trail: nothing unexplored left near the last kill"; the trail ends |
| 9,159 | exploration finished, leaves by the up stairs |

Two lice killed and none seen after 8,448; the control killed about 13 by 8,844. The game's random sequence diverges at 8,428, so this does not show that the trail eradicated the colony or that it finds lice in general. Alive at 100,000, CL5, DL1. With `caution_breeder_push` also on, the push never fired (same keys as the trail alone).

Nothing here is a claim of improvement (RULES 14): one start per arm, no prespecified endpoint.

