# Analysis: Gnome Mage surrounded by snagas on DL12 (borg-reborn-rs#1677)

Death report for [borg-reborn-rs#1677](https://github.com/diegoami/borg-reborn-rs/issues/1677).
The evidence is this case's own files ([README](README.md)): the decision trace
`final-decisions.jsonl.gz` (66 thinks, turns 2,709,229–2,710,095), the message
excerpts `messages-excerpts.jsonl.gz`, the final frames and the runtime profile
in `settings/`. The source is borg-reborn-rs at the recorded build
`e1ce74903424b381a5d49f08bb1416b036204fb7`. All `borg-core/src/...` references
below are at that commit. The effective settings are `settings/pborg.yaml`
(= `settings-resolved.json`), not `settings/borg.txt`: several values differ.

Each statement is labelled as **recorded** (in the trace or messages),
**source** (read in the code at the pin), **inferred** (follows from both, not
observed directly) or **hypothesis** (not measured; RULES 14).

## Summary

1. **The last teleport was spent at 2,709,229, but the Borg read Recall
   only 816 game turns (61 thinks) later, at 2,710,045.** From the very next
   think the depth check reported `teleports: 0 < 1` (recorded). At thinks
   2,709,386–2,709,486, borg_caution declined and the think reached
   `borg_must_return_to_town` (borg_think_dungeon.rs:1104) with
   HP 65–71/71 and danger 130–270. No return was started. The Borg used
   staves and wands instead (`borg_attack`). The restock rule that
   eventually fired is the teleport minimum (`restock_dl10_min_teleports = 1`).
   That rule was already failing at those thinks. The only gate left that
   explains the silence is "Always spend time on a level" (borg_prepared.rs:1330):
   no return until 100 Borg turns after arrival. Recall followed at the first
   think where that gate could have opened (inferred; the arrival think is
   not in the excerpt).
2. **Phase Door was never a restock trigger.** The effective
   `restock_dl6_min_phase_door` is 0 (pborg.yaml:842). So the 15 scrolls
   bought time but could not start the return. Every Phase Door was read
   with "100 scary landing grids of 100" (recorded). In the orc horde it
   was a stall, not an escape.
3. **With Recall pending and 11 CCW, 5 CSW and 3 CLW in the pack, no rule
   could drink.** All the healing rules met the same gate:
   - The combat-heal policy (`caution_combat_heal = 1`, #1194) drinks only
     a potion whose restored HP exceeds its modelled monster reply.
     It also switches off the legacy wound bands and the outmatched-heal
     rule whenever it is consulted.
   - With 12–14 monsters around the Borg and 0–1 safe grids, the reply was
     at least 71, the Borg's maximum HP. No potion can restore beyond 71.
   - The recall-wait cure (`buy_time_for_recall`, #749) is disabled below
     DL1 by `caution_recall_wait_as_usual = 1` (#603).

   So every turn fell through to `borg_attack`. The Borg went 48 → 40 → 21 → 8
   and died during its fourth attack of the wait (source + recorded;
   the size of the modelled reply is inferred, see below).
4. **Tested: drinking the potions saves the Mage in most runs.** A
   constructed scenario put the real character from the living save in the
   recorded death situation, 100 runs per arm:
   - 47/71 HP, Recall pending, no Phase Door or teleport, 0 charges on the
     staves, open room at the death grid, about 11–15 orcs around it.

   | | shipped Borg | drinks when nothing "covers" (scratch patch) | `caution_recall_wait_as_usual = 0` (setting only) |
   |---|---|---|---|
   | Reaches town by Recall | 0/100 | 76/100 | 94/100 |

   - The shipped Borg never drank and died in all 100 runs, 2–7 actions in.
     That is the recorded behaviour.
   - In this situation the modelled reply was 180–248, against 71 maximum
     HP. This confirms the inference in §2.
   - Every death in the "drink" arm came after its 19th and last potion.
   - Drinking only once 30% of HP is lost (the setting arm) lasts longer.

   See [§5](#5-counterfactual-test-drinking-during-the-recall-wait). This
   is a constructed scenario with a fresh Borg, not this life. An earlier
   Recall (from 2,709,243 to about 2,709,486) remains a hypothesis
   ([§3](#3-could-healing-or-an-escape-still-have-changed-the-outcome)).

5. **The fix that emerged: a "hopeless fight" branch** ([borg-reborn-rs#1678](https://github.com/diegoami/borg-reborn-rs/issues/1678), §6–§11). The owner proposed it and the review shaped it. In its final form:
   - **Hopeless test:** a horde verdict. Only as many attackers as there are open squares around the Borg hit at once; the rest queue. The Borg kills one at a time with its pooled attacks. Each cure potion counts only for what it heals beyond the damage taken during that drinking turn.
   - **Actions:** teleport, else read Recall at once and walk to a reachable staircase while it counts down. While waiting, Phase Door when surrounded, a cure past 30% HP lost, and mana kept for Teleport Self.
   - **Results in the constructed scenarios** (50 seeds each):
     - the horde from when the staff emptied: 1 death, against 12 for the shipped Borg;
     - a 7-orc fight: judged winnable on the first decision whenever 7 attackers were counted, with no deaths.
   - **Not yet measured:** how often it fires in ordinary play, and what each early trip costs. That is a borg-zoo request ([counterfactual/zoo-request-1678.md](counterfactual/zoo-request-1678.md)).

## The fight, from the recording

The Mage reached this DL12 level by fleeing down a staircase from DL11
(Brodda, "Scary guy on level"). The living save at 2,706,814 was written at
arrival: its stored message history ends "You enter a maze of down
staircases." (recorded, read from the save by loading it; see
[Reproduction](#reproduction)). The level holds an orc horde: about
30 snagas, more than 10 cave orcs, orc trackers and orc shamans (final
frame, diagnostic state). From 2,709,229 the goals are `leaving` and
`fleeing` throughout. `fleeing_to_town` is never set.

| Turn | HP | Danger | Think | What happened (recorded) |
|---|---|---|---|---|
| 2,709,229 | 67 | 51 | caution | Staff of Teleportation, **last charge**: "You have 0 charges remaining." |
| 2,709,243 | 67 | 247 | caution | From here on, every think reports `teleports: 0 < 1`. Three Wand of Hold Monster shots at an orc shaman. |
| 2,709,286 | 68 | 247 | caution | **Casting Teleport Self** with SP 6/33, the spell's full cost (class.txt: 6 SP). SP then stays at 0–1 to the end. |
| 2,709,300–343 | 69–70 | 1,282–1,738 | caution | Staff of Slow Monsters three times (17–18 snagas slowed), first Phase Door at 2,709,314 (14 left). |
| 2,709,357 | 70 | 2,000 | caution | Phase Door (13 left). |
| 2,709,372 | 71 | 110 | caution | Magic Missile at an orc shaman. |
| **2,709,386–486** | **62–71** | **130–270** | **attack** | **borg_caution declines and the think reaches the return check (line 1104), which does not act.** It uses the last 3 Slow Monsters charges, the last Hold Monster charge and Magic Missile wand shots. No Recall. |
| 2,709,500–907 | 42–71 | 264–1,966 | caution | Five Cure Light Wounds by the #1194 policy (modelled replies 48–68, each covered by +20). Phase Doors continue. |
| 2,709,932–2,709,995 | 62–71 | 132–2,000 | caution | "Phase rule: attacked instead of a Phase Door"; Magic Missile fails ("You failed to concentrate hard enough!"); sling, wand. |
| 2,710,007–2,710,032 | 55–62 | 355–2,000 | caution | Last three Phase Doors. "You have no more Scrolls of Phase Door." |
| **2,710,045** | **47** | **2,000** | **leave_level** | "Possibility of being surrounded (8/2)". "heading up, not prep for current level: teleports: 0 < 1". "Trip: return via recall (plan 9): restock". **Reads Word of Recall.** |
| 2,710,057 | 48 | 2,000 | attack | Magic Missile (spell) at a snaga (35 HP), surrounded 11/2. |
| 2,710,070 | 40 | 2,000 | attack | Wand of Magic Missile, surrounded 13/1. |
| 2,710,082 | 21 | 2,000 | attack | Throws a Flask of oil and kills a snaga, surrounded 14/0. |
| 2,710,095 | 8 | 2,000 | attack | Wand of Magic Missile at a snaga with 43 HP, surrounded 12/0. |
| 2,710,105 | — | — | — | "The snaga hits you. You die." |

Correction to the issue text: the Borg drank **five** Cure Light Wounds on
this trip's last fight (2,709,500, 529, 586, 695 and 907), not one. The pack's
`healing_potions` went 24 → 19. It died with 11 CCW, 5 CSW and 3 CLW
(final frame).

Damage taken per action during the Recall wait: 0, 8, 19, 13, then at least
8 (lethal). The mean is about 12. The danger estimate stayed at 2,000 on
every think of the wait.

## 1. When the last reliable escape was spent and when the Borg could have left

**Last reliable escape.** The Staff of Teleportation's last charge went at
2,709,229 (recorded). Teleport Self was cast once at 2,709,286, at exactly its
6 SP cost. After that, Magic Missile ('maa', 1 SP) was cast whenever SP
reached 1 (2,709,372, 2,709,472, 2,709,670, 2,709,757, 2,709,845,
2,709,932 and 2,710,057). SP therefore never rose back to 6, and the spell stayed
uncastable for the rest of the fight (recorded). The spell is also not
counted as a teleport. `borg_trait.rs:2517` counts Teleport Self only when
its failure is at most 1%, and the trace's `teleports` is 0 from 2,709,243
(source + recorded). From 2,709,229 on, the Borg's only escapes were Phase
Door scrolls and Recall.

**First safe opportunity to restock.** At 2,709,243 the depth check already
failed on teleports, and there was no enemy adjacent (HP 67, danger 247).
The clearest window is 2,709,386–2,709,486: eight consecutive thinks in
which borg_caution returned false and the think fell through to
`borg_attack` (borg_think_dungeon.rs:1140). In that window the Borg was at
62–71 HP, with danger 130–270 and 13 Phase Doors. Every one of those thinks
passed `if borg_must_return_to_town(st).is_some() && borg_leave_level(st, false)`
(line 1104) without acting. Had `borg_leave_level` run, it would have
written the "heading up, not prep for current level" note it writes at
2,710,045. No such note appears in the window. So `borg_must_return_to_town`
returned `None` (inferred).

**Why `None`.** `borg_must_return_to_town` (borg_prepared.rs:1315) has
three exits before the restock rule:
- a healing-restock requirement (it returns `Some`);
- `borg_timer(time.level) < 100` returns `None` ("Always spend time on a
  level unless 100");
- a worn mild curse (`Some`).

The restock rule (`restock_static`, borg_prepared.rs:1127) checks, in order:
light, fuel, food, Phase Door (minimum 0), cures, light radius 2, cures,
then `restock_dl10_min_teleports` (borg_prepared.rs:1216). The Borg had a
lantern, 18 Remove Hunger and 24 cures. So the first failing check was the
teleport minimum: 0 < 1, the exact reason printed at 2,710,045. Nothing that
check reads changed between 2,709,486 and 2,710,045, apart from the Phase
Door count, which the minimum of 0 ignores. So the restock rule was failing
in the window too, and the 100-turn level timer is the only exit that
returns `None` there (inferred).

`time.level` is set only on a new level (borg_update.rs:1477, 2224). The
timer counts Borg turns (thinks), not game turns. A rest such as `R&` is one
think for hundreds of game turns. The fresh-Borg reload of the arrival save
shows this. It made 26 thinks between 2,706,814 and 2,709,829, three of them
rests worth 800, 571 and 1,314 game turns (recorded, [Reproduction](#reproduction)).
For the timer to be under 100 at think 131,808 (2,709,486) and at least 100 at
think 131,851 (2,710,045), the original arrival must fall between Borg turns
131,709 and 131,751. That is 39–81 thinks before 2,709,229, over the 2,415
game turns since the save, which is consistent with a few rests (inferred).
The original's thinks before 2,709,229 are not in the excerpt, so this
remains the best explanation, not an observation. The full original trace,
if it was kept outside Git, settles it: find the `borg_turn` of the first
DL12 think after 2,706,814.

The coincidence that both triggers fell together at 2,710,045 has a reason.
The Phase Door stack ran out on the previous think. With no scroll left,
borg_caution had nothing to take the turn (no escape, no cure that covered
the reply), so the think reached line 1104 again, now with the timer past
100 (inferred).

**The flight Recall.** borg_caution also has its own Recall for a fleeing
Borg (borg_caution.rs:4860). It is gated by `stairs_before_recall` (#539: a
reachable free staircase comes first), by `ranged_before_recall`, by
breeders, and by the #758 survivability forecast. The excerpt notes no
reason, so which gate held in the 2,709,386–486 window is not recorded. On
every other think of the fight, an earlier branch of borg_caution took the
turn first (recorded checks).

## 2. Why the pending-Recall turns took the attack path

After the Recall read, the four thinks at 2,710,057, 070, 082 and 095 are
`borg_attack`. borg_caution returned false each time (recorded). The source
gives the reasons:

1. **Escapes.** No Phase Door, no teleport, 0–1 SP, so no Phase Door or
   Teleport Self spell. Only cures could take the turn.
2. **`borg_heal`** (borg_caution.rs:315; called while fleeing at line 4360).
   With `caution_combat_heal = 1`, `borg_combat_heal::quaff_in_combat`
   (borg_combat_heal.rs:97) owns the choice whenever the modelled reply is
   above 0. It drinks only a potion for which
   `min(hp + restored, max_hp) > reply` (`covers_reply`, line 87). CLW/CSW/CCW
   restore 20/40/60 (object.txt: CCW `HEAL_HP` dice 60). If no potion covers
   the reply, it returns `Some(false)`. That sets `legacy_wound_potions =
   false` (borg_caution.rs:561), which also disables the legacy wound
   bands, "Healing Level 5" and "5B".
3. **`buy_time_for_recall`** (borg_caution.rs:7372) is the block meant for
   this situation. Its rule (3) drinks CCW, then CSW, then CLW once 30% of max
   HP is lost (`caution_recall_cure_min_loss_percent = 30`). Its caller is
   gated by `recall_restricts` (line 4886), which is `recalling && (!as_usual
   || depth <= 1)` (line 5397). With `caution_recall_wait_as_usual = 1`
   (#603: "the ordinary escape and attack decisions apply instead"), the
   block is off at DL12.
4. **`borg_heal_outmatched`** (#457, line 248; called at line 4900) is "the
   last stop before borg_attack": a hurt Borg whose danger reaches its HP
   drinks a cure "even if the potion cannot cover the danger". With combat
   heal on, it delegates to `borg_combat_heal::quaff` (line 249), the same
   covering test as step 2. The #457 intent is therefore unreachable while
   #1194 is on.

**The modelled reply.** At every one of the four thinks, `heal_due` held:
the reply was above 0, and either HP was below the reply or at least 30% of
max HP was lost (48/71 is 32% down). `heal_banned` (#842, fast-fragile
monsters) applies to no monster present: snagas, cave orcs and orc trackers
are speed +0, and the final frame shows speeds 109–111. Yet no potion was
drunk. So the CCW cover test failed: `min(hp + 60, 71) <= reply`. At 48, 40
and 21 HP, `hp + 60` exceeds 71, so the modelled reply was at least 71 at
each of those thinks, and at least 68 at 8 HP (inferred). If instead the
reply had been modelled as 0, the legacy path would run, and it fails too:
every level demands `danger < hp + heal`, or `danger < max_hp` at Level 5,
and danger was 2,000 (source). Either way, no rule drinks.

The model's view: before the horde closed in, the same policy priced the
reply at 48–68 with 5–7 monsters near (recorded "modelled reply" notes), and
drank five CLW. With 11–14 monsters, it exceeds any cure. The engine dealt
8–19 per action. **The policy is sound when a cure can outpace the reply. It
has no answer when nothing can, and then it suppresses the older rules
whose job is exactly that case.**

## 3. Could healing or an escape still have changed the outcome?

**Recall arithmetic** (source: effect-handler-general.c:1145 and
game-world.c:709–714 at 574b618c). Reading sets `word_recall = 15 +
randint0(20)`, and the counter drops once per 10 game turns. Read at
2,710,045, Recall fires between about 2,710,195 and 2,710,385. At death
(2,710,105), 9–28 decrements remained. At this Mage's pace of about 12.5
game turns per action, that is 7–23 more actions.

**Earlier Recall (hypothesis).** A Recall read at 2,709,243 fires by about
2,709,583. Read at 2,709,486, it fires by about 2,709,826. The original
Borg was alive throughout both windows (HP 42–71, with Phase Doors and five
CLW drinks to spare). That is strong but indirect evidence that an earlier
Recall survives. The read costs one action, and later rolls would differ.

**Healing during the wait (tested, §5).** With 11 CCW (+60), 5 CSW (+40)
and 3 CLW (+20), the 7–23 actions the wait needed are within reach. In the
constructed scenario, two ways of drinking reached town in 76 and 94 of 100
runs. The shipped rules reached town in none.

**Phase Door reserve (hypothesis).** The trip's stack was 15, which is
`town_phase_max = 15` (pborg.yaml), the cap. A larger reserve would not
have started the return, because the trigger ignores Phase Door. But it
would have left scrolls in hand at 2,710,045, and the ordinary escape path
(`caution_recall_wait_as_usual`) reads Phase Door during the wait. The two
surplus drops the issue cites happened on earlier trips: 27 at turn
1,725,961 (8 kept) and 18 at 2,201,809 (17 kept). On this trip's last town
visit, the cap already bounded the stack.

## 4. Supply history and the other inventory observations

- **Staff of Teleportation**: bought at 2,618,069 (8 charges, 2,800 gold).
  The planner noted it was buying "16 charges". Recorded empty at 2,709,229.
  It was still in the pack at death (`Teleportation`, 0 charges).
  The README says it was recharged on the trip. The excerpt does not
  cover those reads.
- **Escape devices exhausted in the fight**: Staff of Slow Monsters (6 → 0),
  Wand of Hold Monster (4 → 0) and Wand of Magic Missile (11 → 3) (recorded).
- **Not used, and none would have escaped**: Scroll of Deep Descent (none
  carried); 6 Word of Recall (one read); 4 Door Destruction; 3 Remove
  Curse; 21 Identify Rune; 2 Clear Mind; 6 Neutralize Poison.
- **Identify Rune backlog (21), the 12 Detect Evil charges at
  2,631,139–2,631,563, and the spare-gear disposal** of the Cap of
  Intelligence and Forasgil at 2,418,870–876: these are recorded in the
  excerpts, but none bears on the fatal sequence. The Detect Evil uses were
  on a different level, 78,000 turns earlier. They belong to the inventory
  review, not to this death.

## 5. Counterfactual test: drinking during the Recall wait

**What was run.** The game ran on the recorded build (`e1ce7490`) with one
scratch frontend hook, `SCEN_1677`. The hook is in
[counterfactual/scenario-and-arm-b.patch](counterfactual/scenario-and-arm-b.patch)
and is not in any repository's source. It loads the living save
(2,706,814, the same DL12 level and orc horde) and then sets up the death
situation:
- removes the Phase Door scrolls and empties the Staves of Teleportation
  and Slow Monsters and the Wand of Hold Monster;
- leaves the Wand of Magic Missile with 5 charges and the potions at
  11 CCW, 5 CSW and 3 CLW, as at death;
- sets HP 47, SP 1, `word_recall = 15 + randint0(20)` (as reading the
  scroll does) and no staircase within 30 grids;
- moves the Mage to the nearest open-floor grid to the recorded death grid
  (145,19);
- places awake orcs with the frontend's `-start-monsters` placement.

The Borg reads the pending Recall from the engine (`borg_trait.rs:2879`).
It starts with fresh memory, and the engine RNG is reseeded per run
(`-seed 1..50`, no `-keep-load-rng`). Each run stops at game turn 2,707,300,
which is after the latest possible Recall.

Two crowd sizes were run:
- `recorded`: snaga 4 at distance 1, 4 at distance 3, cave orc 2 at
  distance 3, orc tracker 1 at distance 4. This resembles the recorded
  8–14 around and 2–0 safe grids.
- `heavy`: 8 snagas adjacent, plus 2 snagas, 3 cave orcs and 1 tracker.

The three arms were:
- **A**: the shipped Borg.
- **B**: patch `ARM_1677_DRINK` in `borg_combat_heal::quaff_for_reply`.
  When no cure covers the modelled reply and Recall is pending, drink
  CCW, else CSW, else CLW.
- **C**: the shipped binary with the setting
  `borg_param_caution_recall_wait_as_usual=0`. This re-enables
  `buy_time_for_recall`, which drinks once 30% of max HP is lost.

| Crowd | Arm | Runs | Reached town (Recall) | Died | Potions drunk before Recall (median) |
|---|---|---|---|---|---|
| recorded | A shipped | 50 | 0 | 50 | 0 |
| recorded | B drink when uncovered | 50 | 39 | 11 | 16 |
| recorded | C recall-wait cure | 50 | 49 | 1 | 11 |
| heavy | A shipped | 50 | 0 | 50 | 0 |
| heavy | B drink when uncovered | 50 | 37 | 13 | 16 |
| heavy | C recall-wait cure | 50 | 45 | 5 | 12 |

What the runs show (recorded in [results.jsonl](counterfactual/results.jsonl),
with the seed-1 message logs of each arm):

- **Arm A reproduces the recorded death.** In 100 of 100 runs it reported
  "surrounded (15/0)" and "Danger:p=2000", then cast or aimed Magic Missile
  and threw oil, never drank, and died 17–72 game turns in. The original
  died 60 game turns after its read.
- **The modelled reply in this situation is 180–248**, against a maximum of
  71 HP (the arm B notes). No potion can "cover" it, which confirms §2's
  inference that the reply was at least 71.
- **Arm B's 24 deaths all came after its 19th, last potion.** It drinks at
  every think, even at 53/71, so a late Recall outlasts the supply.
- **Arm C drinks only past 30% lost** and keeps potions in reserve, so it
  runs out less often (6 deaths in 100).
- No arm cast Teleport Self or read Phase Door. One arm B run (recorded,
  seed 7) was recalled at 7 HP and then took the town's down staircase. It
  is counted as reaching town.

Limits:
- This is a constructed scenario with a fresh Borg, not the original life
  or its exact state at 2,710,045. That state is not in any retained save.
- The monster positions and the Recall delay are drawn per run.
- The runs are 50 samples of one encounter, not independent lives.
- The scratch patch for arm B is a test of the idea, not a proposed
  implementation.

Reproduce it as follows. Build `e1ce7490` with the patch applied, then run
[counterfactual/one.sh](counterfactual/one.sh) `ARM CROWD SEED` for
ARM in A, B or C, CROWD `recorded` or `heavy`, and SEED 1 to 50. Copy the
living save to `$SCRATCH/runs/in.save` and set `ANGBAND_BIN` to the built
binary, which must sit next to its `lib/`. The binary used here had
SHA-256 `2bae7567d6947745a741f17e5cc0803cbc34cbb8e8818656827f9f6c6278e4a0`.

## 6. Prototype test: the "hopeless fight" branch ([borg-reborn-rs#1678](https://github.com/diegoami/borg-reborn-rs/issues/1678))

The owner's proposal (2026-12-01): when a fight is hopeless (the Borg will not kill its enemies before they kill it), escape if possible. If not, read Word of Recall at once and stay alive with cure potions until it fires.

**Prototype.** The scratch code is in [counterfactual/hopeless-1678-prototype.patch](counterfactual/hopeless-1678-prototype.patch), behind the environment variable `ARM_HOPELESS`, not a repository change. It is `hopeless_branch` in `borg_caution`, placed right after the standing-on-stairs note, before the healing and escape blocks.
- **Hopeless** means one of two things:
  - the #759 race is certified lost;
  - or the race cannot be certified, danger is at least HP, and three or more awake monsters are within 6 grids.
- **Latch.** Once judged hopeless, the decision stays until the Borg leaves the level, or until no awake monster is within 10 grids.
- **Actions, in order:**
  1. Escape: Teleportation scroll, staff or activation; Teleport Self or Teleport Level at most 40% failure.
  2. Otherwise read Word of Recall.
  3. Then cure, strongest potion first, once 30% of HP is lost or HP is at most twice the expected reply.
  4. Then `buy_time_for_recall`'s Phase Door with its landing check.
  5. Otherwise fall through to the ordinary rules.

**Scenario "early".** It starts from the recorded state at 2,709,243, when the staff had just emptied:
- the living save loaded, staff of Teleportation empty, 15 Phase Doors, Staff of Slow Monsters 6 charges, Wand of Hold Monster 4, Wand of Magic Missile 11, 24 cure potions;
- HP 67, SP 5, no Recall pending;
- the Mage at the death grid, with every monster within 30 grids woken;
- added orcs at a few grids' distance. The recorded crowd is 8 snagas, 4 cave orcs, 2 orc trackers and 2 orc shamans. The heavy crowd is 14 snagas, 6 cave orcs, 2 trackers and 2 shamans.

Each run lasts 3,000 game turns, about 240 actions and three times the recorded fight. Each crowd was run with seeds 1–50, a fresh Borg each time.

| Arm (100 runs each) | Died | Reached town by Recall | Left by stairs | Still fighting on DL12 at the end |
|---|---|---|---|---|
| A: shipped Borg | **23** | 28 | 8 | 41 |
| H: hopeless-fight prototype | **0** | **100** | 0 | 0 |

The deaths per crowd were 9 (recorded) and 14 (heavy) for the shipped Borg, and 0 and 0 for the prototype. The results, runner and seed-1 logs are in `counterfactual/` (`results-hopeless-1678.jsonl`, `two.sh`). The binary's SHA-256 was `eaf1b86c7e2dbc0ff66d9d1f4b11ed02bb751a66c26b8198ba5430708f7eeac9`.

**What the runs show.**
- **The shipped Borg** read Recall in 33 of 100 runs (12 in the recorded crowd, 21 in the heavy one), at a median of about 1,300–1,600 game turns into the fight. Of those 33, 28 reached town, 4 died before Recall fired and 1 was still waiting when the run ended. *Corrected after review: an earlier version said 16, a miscount.* Its 23 deaths came 282–2,360 game turns in. The 41 still fighting when the horizon ended had not resolved anything, which is the recorded game's position: it died 862 game turns after this state.
- **The prototype** judged the fight hopeless on its first decision in every run. The trigger was the second test (the race could not be certified) in 104 notes, and a certified lost race in 1. With no teleport available, it read Recall at once in all 100 runs.
- While waiting, the prototype cast **Teleport Self in 90 runs**, once its SP reached 6 again. The shipped Borg spends that mana on Magic Missile. It needed a median of 1 Phase Door and 1 cure, against 3 and 1–3 for the shipped Borg.
- 43 of the 100 runs reached town and then recalled back down to DL12 within the horizon. That is normal play, counted here as reaching town.

**Limits.**
- This is a constructed scenario with a fresh Borg, 50 seeds per crowd. These are samples of one encounter, not independent lives.
- The hopeless test is the prototype's own, uncalibrated choice. It costs a trip whenever it fires, so how often it fires in ordinary fights, and what that costs in depth and time, needs a borg-zoo measurement.
- One run tried the empty Staff of Teleportation once (prototype bug: it does not check the charges).
- The prototype has no mana reserve and no stairs-first step.

## 7. Prototype v2, after review: which part prevents the deaths

A static review of #1678 and of §6 raised three findings:
- **P1:** a failed win check is not a certified loss. The first prototype's fallback trigger also pre-empted the status rules.
- **P2:** with Recall pending, the escape step can keep teleporting. The ordering against #539's stairs and #758's survival forecast was untested, because the scenario removed the stairs.
- **P3:** the prototype did not isolate which change helps. The §6 Recall count was also wrong; it has been corrected.

All three were checked and hold. The v2 prototype answers them. It is in [counterfactual/hopeless-1678-prototype-v2.patch](counterfactual/hopeless-1678-prototype-v2.patch), scratch code on `e1ce7490` behind environment variables.

**Triggers (P1).**
- **Race trigger:** an *optimistic* race. Each attacker stops hitting once killed, and the Borg's attacks never fail and nothing regenerates. The fight is hopeless only if even this race loses.
- **Horde trigger:** the race cannot be certified, danger is at least HP, and three or more awake monsters are within 6 grids. It has its own switch.
- **Status:** the branch stands aside while the Borg is poisoned, cut, confused, blind or hallucinating.

**Actions, each with its own switch.**
- **R, early Recall.**
  - If immediately threatened (danger at least HP, or an awake monster adjacent), teleport.
  - Otherwise, if a staircase is reachable (#539's check), let the flee flow take it.
  - Otherwise read Recall even when #758's forecast refuses; the run records the override.
- **S, survival with Recall pending.** A Borg that is not immediately threatened waits out the countdown (P2). When threatened, it teleports once and reassesses next turn. Otherwise it cures once 30% of HP is lost, then reads the Recall-wait Phase Door.
- **M, mana reserve.** In a hopeless fight, no attack spell may take SP below Teleport Self's cost.

**Runs.** The scenario is §6's "early" one: the state when the staff emptied, the horde awake.
- Two crowd sizes, 50 seeds each, 3,000 game turns per run, a fresh Borg each run.
- R, S and M use both triggers, so they isolate the actions. F1 and F2 use all three actions and isolate the trigger.
- A stairs-kept variant (no stair removal) ran A, F1 and F2 on the recorded crowd.
- The results are in [results-hopeless-1678-v2.jsonl](counterfactual/results-hopeless-1678-v2.jsonl), the runner is [three.sh](counterfactual/three.sh), and seed-1 logs are kept for A, R and F2.
- The binary's SHA-256 was `81ba7613a7ac7679e4f217c443935c47e2aa6418d7355ec3b9c9fb3c57a49ffe`.

| Arm | Trigger | Runs | Died | Reached town by Recall | Left by stairs | Still on DL12 at the end | Branch fired | Read Recall |
|---|---|---|---|---|---|---|---|---|
| A shipped | – | 100 | 23 | 28 | 8 | 41 | – | 33 |
| R early Recall | race + horde | 100 | **1** | 99 | 0 | 0 | 100 | 100 |
| S pending-Recall survival | race + horde | 100 | 20 | 31 | 8 | 41 | 100 | 33 |
| M mana reserve | race + horde | 100 | 11 | 28 | 10 | 51 | 100 | 31 |
| F1 all actions | race only | 100 | 23 | 28 | 8 | 41 | **0** | 33 |
| F2 all actions | race + horde | 100 | **0** | 100 | 0 | 0 | 100 | 100 |
| A shipped, stairs kept | – | 50 | 9 | 12 | 8 | 21 | – | 12 |
| F1, stairs kept | race only | 50 | 9 | 12 | 8 | 21 | 0 | 12 |
| F2, stairs kept | race + horde | 50 | **0** | 50 | 0 | 0 | 50 | 50 |

Deaths per crowd (recorded / heavy): A 9/14, R 0/1, S 9/11, M 4/7, F1 9/14, F2 0/0.

**What the runs show.**

1. **Early Recall carries the effect.** R alone took deaths from 23 to 1. The one death was heavy crowd, seed 26: it read Recall at once, then died to a cave orc before Recall took effect, with no cure drunk, because R has no survival step. S adds little on its own (20 deaths), because the shipped Borg reads Recall in only a third of runs, so S has little to act on. With both, F2 had 0 deaths in 150 runs, stairs-kept included.
2. **The mana reserve helps by itself.** M halved the deaths (23 to 11), mostly by leaving the Borg alive and still on the level (51). Teleport Self moves it away from the crowd but does not end the fight.
3. **The optimistic race never fires in this encounter.** F1 never triggered and behaved exactly as the shipped Borg: the same 23 deaths and the same outcome in every run. The race cannot be certified in a horde, because some attacker is always unseen or its damage unknown. Every trigger here came from the horde test. So the corrected modelled trigger is safe, but by itself it would not have saved this Mage. Whether the horde test fires in fights the Borg would win is the open question. Only ordinary play can answer it.
4. **#758's forecast refused Recall in every hopeless run.** All 250 reads in R and F2 overrode it. In a horde, the forecast says the wait is not survivable whether or not the Borg reads Recall, so last-resort Recall has to override it. That is a design decision for the owner, not a tuning detail.
5. **The stairs-first step never applied.** #539's reachable-stair check found no free staircase the flee flow could reach in any hopeless moment, stairs kept included, so the step was not exercised. In the stairs-kept runs, the shipped Borg left by stairs in 8 of 50, all later in the fight, after the horde had thinned. A scenario with a reachable staircase at the first hopeless decision is still needed to test the ordering.
6. **P2 behaviour.** In F2, teleports while Recall was pending happened only when threatened: 90 across 100 runs, at most one per threatened decision. A safe Borg waited ("Resting for Recall").

**Still open.**
- How often the horde trigger fires in ordinary play, and what each early trip costs in time and depth (P3's last point). That is a borg-zoo measurement over many starts (RULES 20), not a local batch.
- A scenario with a reachable staircase.
- These are constructed scenarios with a fresh Borg: one encounter, not independent lives.

## 8. Prototype v3: the horde verdict (owner decisions, 2026-12-01)

The owner's point: a horde is hopeless when it can't be channelled. In a big room the Borg is surrounded, Magic Missile is too slow, and only teleport works. The owner then answered four design questions:
- **Exposure** counts the open floor squares around the Borg. Only that many attackers hit in melee at once; the others queue.
- **Attackers** are those that reach the Borg within about 10 of its turns, plus archers in view.
- **Cure potions count**, capped: a drink counts only for what it heals beyond that turn's damage, and two Cure Critical Wounds are kept for the Recall wait.
- **The last-resort Recall overrides** #758's forecast.

**The verdict.**
- Incoming damage is the strongest attackers that fit the open sides, plus a tenth of the archers' damage.
- The Borg kills one attacker at a time, weakest first, at its sustained rate: limited charges and mana first, then its fallback attack.
- Because the queue refills the open sides, incoming damage drops only once fewer attackers remain than open sides.
- The fight is lost if the damage taken while clearing the attackers exceeds HP plus the capped cure budget.

**The actions.**
1. **Channel:** fight from a square with at most 2 open sides within 6 steps, if the Borg gets there before any attacker and the verdict is won there.
2. Otherwise **teleport**.
3. Once no longer threatened, **leave**:
   - **v3:** a reachable staircase, else Recall.
   - **v3b:** Recall at once, then walk to a reachable staircase while it counts down.
4. While Recall is pending: teleport only when threatened; otherwise cures, or Phase Door with the Recall-wait landing check.

The v2 rules stay: status first, the latch, mana kept for Teleport Self. The patch is [counterfactual/hopeless-1678-prototype-v3.patch](counterfactual/hopeless-1678-prototype-v3.patch), the runner [four.sh](counterfactual/four.sh), the results [results-hopeless-1678-v3.jsonl](counterfactual/results-hopeless-1678-v3.jsonl).

**Fixes forced by the first runs.**
- The kill rate first took a one-cast spell's per-turn damage (36–45 HP a turn). It now uses the sustained rate: 10–13 HP a turn for this Mage against the horde.
- A reloaded Borg doesn't know the map. The corridor scenario therefore reveals the explored map within 12 squares.
- Stairs-first first handed the turn back to the other rules. It now walks to the staircase itself.

**Scenarios.** All start from the living save, recorded crowd plus the woken horde, 50 seeds, 3,000 game turns per run, fresh Borg.
- **arrival:** the Staff of Teleportation still has 5 charges.
- **corridor:** the Mage 4 steps from the room's south exit into a corridor at (144,26).
- **small:** 3 snagas placed, a wake radius of 6, others joining.
- **stairs:** an up staircase 3 steps away. 9 seeds put an orc on the staircase square and failed to start in every arm, leaving 41.

| Scenario | Arm | Runs | Died | Reached town by Recall | Left by stairs | Still on DL12 |
|---|---|---|---|---|---|---|
| arrival | shipped | 50 | 0 | 38 | 1 | 11 |
| arrival | v3 | 50 | 0 | 50 | 0 | 0 |
| corridor | shipped | 50 | 9 | 18 | 0 | 23 |
| corridor | v3 | 50 | **0** | 50 | 0 | 0 |
| small | shipped | 50 | 3 | 17 | 5 | 25 |
| small | v3 | 50 | 0 | 50 | 0 | 0 |
| stairs | shipped | 41 | 9 | 14 | 3 | 15 |
| stairs | v3 (stairs, then Recall) | 41 | **7** | 34 | 0 | 0 |
| stairs | v3b (Recall, then stairs) | 41 | **2** | 39 | 0 | 0 |

**What the runs show.**

1. **Arrival:** with 5 staff charges, the shipped Borg survives too (0 deaths), but 11 of 50 runs are still fighting at the end. v3 teleports out and leaves in every run. So the recorded death needed the charges to run out first, which matches the recording.
2. **Corridor:** the channel was found (144,26 in seed 1), but the verdict was lost there too. 26 orcs at the Mage's 10–13 HP a turn is about 70–90 turns of fighting, even 2 at a time, so v3 read Recall instead. That avoided 9 deaths. A corridor saves a Mage against a smaller horde or with more damage, not against this one. No run moved to the channel.
3. **Small group: false alarms.** About 7 attackers took part in every run, the 3 placed plus others from the level. The verdict called the fight lost in all 50 runs: 33 on the first decision, 17 after an initial "won" as more arrived. v3 left the level each time. The shipped Borg won most of these fights (3 deaths in 50, a median of 4.5 kills, up to 17), so v3 spent a trip home in 47 runs the shipped Borg survived. That is the cost of the verdict as calibrated here, and it needs a margin or better estimates before any zoo run.
4. **Stairs: the order matters.** v3, walking to the stairs before reading Recall, died 7 of 41 times. In seed 18 it took 21 damage in two steps, was blocked one step from the staircase, switched to Recall, and died on the next turn. v3b reads Recall first and walks to the stairs while it counts down: 2 deaths in 41. No run reached the stairs first in either arm; Recall fired before the walk through the crowd finished.

**Open.**
- **False alarms:** the small-group scenario says the verdict is too pessimistic around 7 attackers, or the shipped Borg's fighting is better than the model gives it credit for. Options: a margin (lost only when damage exceeds the budget by some factor), counting the cures uncapped for small groups, or calibrating the incoming estimate against the zoo's recorded damage.
- **Order:** Recall first, then stairs (v3b) beat stairs first. The spec should say so.
- How often the verdict fires in ordinary play, and what each early trip costs (borg-zoo).

## 9. Owner proposal: Phase Door when surrounded (2026-12-01)

**The proposal.** Read Phase Door whenever the Borg is completely surrounded, or has at least 3 monsters on adjacent squares, "unless you think you can win the fight anyway".

**The prototype.** It is in [counterfactual/hopeless-1678-prototype-v3-phase.patch](counterfactual/hopeless-1678-prototype-v3-phase.patch), switch `PHASE_SURROUNDED`.
- **When it fires:** 3 or more awake monsters adjacent, or no free adjacent floor with at least one monster adjacent.
- **What it does:** reads Phase Door, or casts the spell at a failure rate of 40% or less. It runs before every other caution rule.
- **The exception:** it skips the Phase Door when the #759 race certifies a win or the horde verdict says "won". Arm P0 is the same rule without the exception.

**Runs.** 50 seeds per arm, a fresh Borg each run, 3,000 game turns per run.
- **early:** the state when the staff emptied, with 15 Phase Doors, the crowd at 7 squares and the horde woken.
- **small:** 3 snagas placed, others joining, about 7 attackers.

The results are in [results-phase-surrounded.jsonl](counterfactual/results-phase-surrounded.jsonl).

| Scenario | Arm | Died | Reached town | Left by stairs | Still on DL12 | Surrounded Phase Doors | Skipped: winnable |
|---|---|---|---|---|---|---|---|
| early | shipped | 12 | 16 | 3 | 19 | – | – |
| early | P0, always | 13 | 17 | 4 | 16 | 158 | – |
| early | P, unless winnable | 11 | 19 | 3 | 17 | 140 | 60 |
| early | v3b | 0 | 50 | 0 | 0 | – | – |
| early | v3b + P | 1 | 49 | 0 | 0 | 99 | 5 |
| small | shipped | 3 | 17 | 5 | 25 | – | – |
| small | P0, always | 4 | 15 | 5 | 26 | 53 | – |
| small | P, unless winnable | 6 | 11 | 5 | 28 | 38 | 57 |
| small | v3b | 0 | 50 | 0 | 0 | – | – |
| small | v3b + P | 0 | 50 | 0 | 0 | 11 | 13 |

**What the runs show.**
- **On its own, the surrounded Phase Door does not change the outcome.**
  - In the horde: 12 deaths shipped, 13 always, 11 unless winnable.
  - In the small group: 3 shipped, 4 always, 6 unless winnable.
  - These differences are within what 50 seeds can resolve.
- **Why:** in the open room every landing within 10 squares is still among the horde, which matches the recorded "100 scary landing grids of 100". The Phase Door buys a turn or two, about 2–3 per run, but ends nothing. The shipped Borg already reads Phase Door in this fight (median 4.5 per run); the rule mostly moves those reads earlier.
- **Leaving is what saves the Mage.** With early Recall (v3b) the deaths are 0–1 with or without the rule. Inside v3b the rule is redundant: the Recall-wait step already reads Phase Door when threatened.
- **The exception fires, but its estimates are noisy.** It skipped 60 Phase Doors in the horde and 57 in the small group, without a measurable effect on deaths.

**Reading.** A general "Phase Door when surrounded" rule is cheap but, in this encounter, it neither saves nor costs lives. Its place is as the buy-time step while Recall or a teleport is coming, which v3b already has. It may still matter where a Phase Door lands somewhere safe: a corridor, or a smaller room. Only borg-zoo can show that over ordinary play.

**Owner decision (2026-12-01).** The surrounded Phase Door is kept only within an unwinnable fight, as a step of the Recall wait (3 or more adjacent, or no free adjacent square), not as a general rule. The consolidated spec is on [#1678](https://github.com/diegoami/borg-reborn-rs/issues/1678).

## 10. The owner's horde rule: sustained damage against what heals cover (2026-12-01)

**"Why 7?"** Seven is not a threshold in the verdict. The small-group scenario placed 3 snagas, and 4 more from the level joined, so 7 attackers took part.

**The owner's rule.** Count the sustained damage of every opponent that can hit the Borg at the same time and that it cannot kill fast enough. The owner's answers made that precise:
- **Who counts:** the attackers hitting now plus the queue that steps into each freed side.
- **Weighting:** each attacker's damage counts only while it lives, fastest kills first, which gives an average damage per turn over the fight.
- **Lost when:** that damage exceeds what heals cover.

**Two readings of "what heals cover".** The prototype is [counterfactual/hopeless-1678-prototype-v4.patch](counterfactual/hopeless-1678-prototype-v4.patch), switch `HORDE_RULE`.
- **Literal (one drink per turn):** lost if the fight's average damage per turn exceeds one drink of the strongest cure carried, and the damage exceeds HP. In the horde the average was 31.9 per turn, under Cure Critical Wounds' 60, so it called the recorded horde **won**. A turn spent drinking is a turn without a kill, so this reading fails exactly where it matters. It reached Recall only through later decisions.
- **Supply-aware (the whole fight):** lost if the damage taken while clearing the attackers exceeds HP plus everything the carried cures can heal, uncapped and with no reserve. In the horde: 2,820–3,690 damage against 1,087, lost. In the small group: 318–444 against 1,087, won.

**Two modelling fixes, on with `HORDE_POOL`.**
- **Pooled attacks.** The kill rate now pools the Borg's attacks by kind, each kind's uses at its rate, then the best unlimited fallback. Before, a single best attack with limited uses (one Magic Missile cast, 8 sling shots) made the rate 0 and called the fight lost.
- **No attack this turn means no verdict.** With no line of fire, there is now no verdict, instead of "lost".

**Runs.** These are inside v3b (Recall first, the surrounded Phase Door, the mana reserve), 50 seeds each. Results: [results-horde-rule.jsonl](counterfactual/results-horde-rule.jsonl).

| Scenario | Arm | Died | Reached town | Left by stairs | Still on DL12 | Runs judged lost |
|---|---|---|---|---|---|---|
| horde (early) | shipped | 12 | 16 | 3 | 19 | – |
| horde (early) | capped verdict (v3b + Phase) | 1 | 49 | 0 | 0 | 50 |
| horde (early) | literal | 0 | 50 | 0 | 0 | 50 (9 on the first decision) |
| horde (early) | **supply-aware + pooled** | **1** | 48 | 0 | 1 | 49 (49 on the first decision) |
| small group | shipped | 3 | 17 | 5 | 25 | – |
| small group | capped verdict | 0 | 50 | 0 | 0 | 50 |
| small group | literal | 0 | 50 | 0 | 0 | 50 |
| small group | **supply-aware + pooled** | **0** | 44 | 1 | 5 | 43 |

**What the supply-aware verdict does in the small group.** Its first verdict was **won** in 24 of 50 runs, all with 7 attackers. The 26 first verdicts that said lost came after the level's horde had joined, with 13–15 attackers and 1,146–1,721 damage against 1,087. Later lost verdicts had 8–29 attackers. So the verdict now tells 7 orcs from 13 or more, and in this scenario the "small" fight usually grows into a horde. That is why most runs still end in town.

**Still open.** In the same runs the shipped Borg survives most of these grown fights: 3 deaths in 50, by fleeing and phasing rather than killing. The supply-aware rule leaves as soon as killing them all is out of reach. Whether that costs too many trips is the borg-zoo question.

## 11. Correction: a turn spent drinking is a turn without a kill (owner, 2026-12-01)

The owner asked how drinking could ever make the horde winnable: a turn spent drinking is a turn the Borg can't fight back. Both readings in §10 ignored this, so both are wrong:
- **Literal:** it compared the fight's *average* damage per turn (31.9) with one Cure Critical Wounds (60), as though drinking were free.
- **Supply-aware:** it counted every carried potion at full value (budget 1,087) without the extra turns spent drinking. This made it too optimistic too; the horde was still called lost only because its damage was so large.

**The correct accounting** is the capped budget the owner chose in §8. Each drink is a full turn of incoming damage with no kill, so a potion is worth `heal − incoming` (never less than 0). Two Cure Critical Wounds stay in reserve for the Recall wait.
- **Recorded horde:** incoming about 42 a turn, so a Cure Critical nets about 18 and Cure Serious and Cure Light net nothing. The budget is about 265–273, against 2,800–3,700 damage: **lost**.
- **7 orcs:** incoming about 28 a turn, so a Cure Critical nets about 32 and a Cure Serious about 12. The budget is 405–423, against 318–444 damage: **won**, by a margin of 32–119.

§8's false alarms with this budget came from the broken kill rate: one limited attack gave a rate of 0, and no line of fire was called lost. They did not come from the budget. With the attack kinds pooled (§10), the capped budget works.

**Runs.** The capped budget with pooled attacks, inside v3b (Recall first, the surrounded Phase Door, the mana reserve), 50 seeds each. Results: [results-horde-net.jsonl](counterfactual/results-horde-net.jsonl).

| Scenario | Shipped deaths | Capped + pooled deaths | First verdict |
|---|---|---|---|
| Horde (early) | 12 | **1** | lost in 49, no verdict in 1 |
| Small group | 3 | **0** | **won in all 24 runs where 7 attackers were counted**; lost in the 26 where 13–15 were counted (the level's horde had joined) |

This replaces §10's proposal. **The horde trigger is the capped, net-of-incoming budget with pooled attack kinds.** The supply-aware reading is withdrawn.

## 12. The implementation (borg-reborn-rs#1679)

The final spec is implemented as `borg-core/src/borg_hopeless.rs`, with 15 `hopeless_*` parameters, off by default, in [borg-reborn-rs#1679](https://github.com/diegoami/borg-reborn-rs/pull/1679) on `track-p`.
- **With the branch off,** the smoke suite is identical to `smoke-borg-rs` (4 of 4 runs).
- **With it on** (`PBORG_SET=borg_param_hopeless_fight=1`), the same scenarios as §10–§11 ran on the implementation's own build plus this case's scenario frontend hook ([scenario-1677-frontend.patch](counterfactual/scenario-1677-frontend.patch)), 50 seeds each. Results: [results-hopeless-1678-impl.jsonl](counterfactual/results-hopeless-1678-impl.jsonl).
  - **Horde (early):** 2 deaths, 48 reached town. Shipped: 12 deaths; the prototype: 1.
  - **Small group:** 0 deaths, 50 reached town. The first verdict was won in 23 runs and lost in 27, once the level's horde had joined.

## 13. Reverted; the narrow rule instead (borg-reborn-rs#1690, `caution_recall_horde_wait`)

The hopeless-fight branch of §12 was reverted (borg-reborn-rs#1690, owner 2026-12-01): too invasive. With it on, a smoke run died. A lost race against one kobold made it read Word of Recall in a two-turn fight, in a game where Recall is disabled.

The owner's rule instead: while Recall counts down, with a horde attacking and no group attack, just heal (and Phase Door when surrounded). `buy_time_for_recall` already does that, but #603 keeps it to town and DL1 (§1, point 3). `caution_recall_horde_wait` (borg-reborn-rs commit `fe10ae06`) opens its one call site on DL2 and deeper when:
- Recall is counting down;
- at least 7 awake monsters are within 3 grids;
- the attack `borg_attack` would choose is not an area attack.

**Runs.** The §4 death situation: 47/71 HP, Recall pending, no escape, the recorded crowd. 50 seeds per arm, on `39140540` plus the scenario frontend hook. Runner: [five.sh](counterfactual/five.sh). Results: [results-horde-wait.jsonl](counterfactual/results-horde-wait.jsonl).

| Arm | Deaths | Reached town | Cures drunk |
|---|---|---|---|
| Shipped | 50 | 0 | 0 |
| `caution_recall_wait_as_usual 0`, everywhere | 1 | 49 | 582 |
| `caution_recall_horde_wait 1`, horde only | 1 | 49 | 577 |

**Reruns after each review fix of borg-reborn-rs#1691.** The same scenario, rule arm only, 50 seeds each. Each was built from `39140540` with the reviewed commit's `borg_caution.rs`, `borg_fight_attack.rs` and `params.rs`, the only files in `borg-core/` or `engine/` that #1691 changed after `39140540` (`git diff --stat 39140540 8d643193 -- borg-core engine`):

| Commit | What changed | Deaths | Reached town | Cures drunk | Results |
|---|---|---|---|---|---|
| `e54ee5d3` | area attacks by shape, any candidate; RNG restored; cure past the HP limit | 1 | 49 | 582 | [results-horde-wait-e54ee5d3.jsonl](counterfactual/results-horde-wait-e54ee5d3.jsonl) |
| `13d46e76` | group attack = damages 2 or more horde members; big heals first | 1 | 49 | 582 | [results-horde-wait-13d46e76.jsonl](counterfactual/results-horde-wait-13d46e76.jsonl) |
| `8d643193` (merged as `81a3deee`) | aim count paired with its score; status effects are not damage; wound floor in the last heal branch | 1 | 49 | 582 | [results-horde-wait-8d643193.jsonl](counterfactual/results-horde-wait-8d643193.jsonl) |

In this scenario the review fixes change nothing: the Mage's best attack hits one orc ("no group attack (best hits 1)"), so the rule fires every time.

The narrow rule does what the global setting did in §4 (94/100 there), and leaves #603's rules everywhere else. In seed 1 it saw 11–14 awake monsters within 3 grids and drank 9 cures before Recall fired. Smoke with the rule on is identical to `smoke-borg-rs`: it never fires there. Ordinary play is not measured.

## Competing explanations, ranked

1. **Return gated by the level timer, then no healing during the wait
   (preferred).** Recorded checks: the return check in the attack window
   is silent, and Recall comes at the first think where the timer can have
   opened. The source shows the only `None` exit. The arrival think is
   inferred, not observed.
2. **The return check ran but `borg_leave_level` refused.** This is
   rejected: `leave_level_choice` writes its "heading up" note before any
   refusal. That note appears at 2,710,045 but nowhere in 2,709,386–486.
3. **A cure was drunk but missed.** Rejected: there is no `q` key in the
   last four thinks (recorded keys `*p65maa5`, `*p65as5`, `*p65ve5`, `*p35as5`).
4. **Fast-fragile cure ban (#842).** Rejected: no monster present is faster
   than +1 (final frame).

## What this suggests (hypotheses for Track P; only H2 is tested, in a constructed scenario)

- **H1, return on a spent teleport.** When the teleport restock minimum
  fails in a fight the Borg is fleeing, let the return bypass the 100-turn
  level timer. The timer exists to stop a Borg leaving a level it just
  entered. Here it held a Borg on a level it had been fleeing since arrival.
  A narrow version: the timer does not apply when `goal.fleeing` is set and
  the restock reason is a teleport or escape minimum.
- **H2, a floor for the covering test.** When no cure covers the modelled
  reply, `quaff_for_reply` declines. It could instead hand the choice back
  to the outmatched rule (#457), which drinks the strongest wound cure
  rather than the weakest, while Recall is pending or HP is under a
  fraction of max. Alternatively, let `buy_time_for_recall`'s cure rule (3)
  run under `caution_recall_wait_as_usual` when no escape remains.
  **§5 tested both directions.** "Drink when nothing covers" reached town
  in 76 of 100 runs and the 30%-loss Recall-wait cure in 94 of 100, against
  0 of 100 for the shipped rules. The better variant drinks at a loss
  threshold, not at every think. Whether
  `caution_recall_wait_as_usual = 0` costs anything elsewhere (#603 chose
  1) needs the zoo.
- **H3, mana reserve for Teleport Self.** A Mage with no other teleport
  could keep 6 SP for Teleport Self rather than spending each point on
  Magic Missile. The setting `attack_reserve_spell_overexert = 0` and
  related rules are where to look.
- **H4, the Phase Door minimum.** `restock_dl6_min_phase_door = 0` means
  Phase Door never starts a return. Whether 0 is right for a caster whose
  Phase spell is not counted needs the zoo, not this one case.

Each needs a borg-zoo measurement before it becomes a rule (RULES 14, 20).
§5's scenario is reusable for H2 variants.

## Reproduction

The bounded reload from the case README, rebuilt at the recorded commit
(`harness/build.sh`, clean tree, `BUILD_ID` source `28fcbaea…`):

```bash
BORG_SCARY_LIST=incidents/2026-12-01-watch-gnome-mage-snaga-2710105/settings/scary_monsters.txt \
  harness/run.sh <out> 1 4 1 2710106 exact,keep-load-rng -- -load <private copy of Borg261201093957-predeath.save>
```

It survives to 2,710,106 at 71/71 HP, as the README records. Its
`messages.log` begins with the save's stored message history (Brodda on DL11,
fleeing down the stairs, "You enter a maze of down staircases."). Its
`trace-core.jsonl` has 26 thinks between 2,706,814 and 2,709,829, three of them
rests of 800, 571 and 1,314 game turns. That is the evidence for the think rate
used in §1. The fresh Borg does not meet the horde the way the original did,
so it gives no counterfactual for the death.
