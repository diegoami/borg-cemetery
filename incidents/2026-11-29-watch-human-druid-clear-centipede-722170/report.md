# Death report: Human Druid `Borg261129185859`, DL5, turn 722,170

**Killed by a giant clear centipede at 250 ft (DL5, max DL7), character level 16, −3/108 HP.**
Watched game, borg-rs core on Track P revision
[`1ae411b1f`](https://github.com/diegoami/borg-reborn-rs/commit/1ae411b1f0ba2b908fb85e9e8790100eb405d1c4),
recorder `borg-reborn-recorder-v0.3.1`. Evidence: [README](README.md) ·
[MANIFEST](MANIFEST.json) · Cemetery PR [#178](https://github.com/diegoami/borg-cemetery/pull/178).

This page is the analysis of that evidence. It changes none of the manifest's
files and is not listed in `MANIFEST.json`. All 18 retained files and all 6
uncompressed payloads were re-hashed against the manifest on 2026-11-29: no
mismatch.

**Status: analysis, not reviewed.** A watched death outside the seeded
population registry: one life, never a survival-rate sample. The startup seed
(4004229632, verified against the first frame, see `birth-seed.json`) reproduced
the birth in a headless trial. The trial diverged from the recording at game
turn 701. See [the replay and experiments](#replay-from-the-seed-and-two-experiments-2026-11-29).

How claims are marked: **Observed** is in the retained logs; **Source** is read
from the engine (`engine/angband` at `574b618c`) or from the core at the pinned
revision; **Inferred** follows from both but is not logged; **Hypothesis** is a
lead for an experiment, not a finding (RULES 14).

## In short

The Druid was already leaving the level (the `leaving` and `fleeing` goals are
set at every retained decision) and stood in a corridor against the wall of a
**monster nest**. Double-speed stegocentipedes, a killer brown beetle and an
invisible giant clear centipede came out. The Druid had rested before it walked
here, and it spent its mana on **ten spell casts** against the first arrivals;
by the time the stegocentipedes reached melee it had **no mana** and
**seven wound potions**. The potions were spent one turn at a time between 721,867
and 722,027 and did not end the fight. A Phase Door that two HP-dependent gates
refused at 70 and 61 HP, a retreat into a dead-end spur and a last Phase Door at 15
HP followed, and that last Phase Door landed the Druid **inside the nest**, among
five occupied neighbours. The three hits that finished it (a stegocentipede
sting, then an unseen bite and sting) came to 18 HP. **The "giant clear
centipede" is only the last-hit attribution.** The loss was decided earlier, by the
fight's arithmetic and by the Phase Door gates, not by the final blow.

## The character and what it carried

| | |
|---|---|
| Character | Human Druid, CL16, 108 max HP, 26 max SP, 6,851 gold |
| Weapon | Trident (1d10) (+5,+5); a Short Bow (multiplier 2) and arrows were also used |
| Plan | `errands_plan.txt`, `[druid]`: CL15–19 is *max-depth 12*. DL5 is far inside the cap (deepest DL reached: 7) |
| Pack at death | 15 Phase Door, 9 Word of Recall, **a Staff of Cure Light Wounds (pval 8)**, 4 Neutralize Poison, 11 Identify Rune, 2 Remove Curse, 4 rations |
| Wound potions | 7 at 721,857 (5 Cure Serious, 2 Cure Critical); none from 722,037 |
| Mana | 0 from 721,797, 1–2 for the rest of the fight |
| Speed | normal: the Borg's actions fall 10 game turns apart |

Sources: [terminal-frame.json](terminal-frame.json) (`details.gear`),
[final-decisions.jsonl.gz](final-decisions.jsonl.gz) (`sp`, `healing_potions`),
[recorded-actions.txt.gz](recorded-actions.txt.gz), [errands_plan.txt](errands_plan.txt).
The staff is identified by name, weight and `pval` (`object.txt`: staff, weight 50,
`charges:6+d5`, heals 20 HP); its charges were not otherwise confirmed.

## The monsters

Engine data (`lib/gamedata/monster.txt`; our digest is
[A1](https://github.com/diegoami/borg-reborn-rs/blob/main/docs/strategy/appendices/A1-monsters-by-depth.md)):

| Monster | Native DL | Speed | HP | AC | Blows | Notes |
|---|---:|---:|---:|---:|---|---|
| stegocentipede | 12 | +10 | 59 | 36 | bite 2d4, bite 2d4, sting 2d4 | bashes doors |
| killer brown beetle | 13 | +0 | 59 | 72 | bite 4d4 | bashes doors |
| giant white tick | 10 | −10 | 54 | 150 | bite 2d6 poison | immune to poison |
| giant clear centipede | 15 | +0 | 23 | 36 | bite 2d4, sting 2d4 | **INVISIBLE** |

A speed +10 monster gets 20 energy per game turn against the Druid's 10
(`extract_energy`, `src/game-world.c:68`): a stegocentipede delivers its three
blows about **twice per Druid turn**. The death map lists the live stegocentipedes
at speeds 118–122, the same ratio. The retained log has stegocentipedes attempting
117 blows and landing 70.

**Why four out-of-depth species at DL5: Inferred, strongly: a nest.** All four
belong to the `Creepy crawlies` nest of `pit.txt` (`room:2` is a nest;
`mon-base:` centipede, killer beetle, spider). The strategy manual
([ch. 9](https://github.com/diegoami/borg-reborn-rs/blob/main/docs/strategy/09-dungeon.md))
says nest monsters are drawn with `get_mon_num(depth + 10)`, which is level 15
at DL5: the giant clear centipede's native level exactly. They are generated
awake and are boxed in only by the inner door, and a monster that bashes doors comes
out. The geometry agrees. [death-map.txt.gz](death-map.txt.gz) shows a walled room
(x 38–50, y 53–57; walls at x 37 and 51, y 52 and 58; door at (44,58)) with the
corridor at x 52 running along its east wall, where the fight began. The Borg
writes `&` for a grid where the engine holds a monster the Borg has no record of
(`borg_log.rs:330–332`, `square_monster_midx`: the death dump reads the true game
state). **52 of the room's 65 grids carry `&`.**

## Timeline

Game turns; 10 turns are one Druid turn. HP is before the decision.
Coordinates are (x, y) as the recorder's frames give them; the Borg's own notes
print `Loc` as y,x.

### 1. Before the fight (721,427–721,847): the keys only

The combat messages start at 721,856, so this stretch is known from the key stream
and the frames, not from logged events. **Observed**: from 721,427 the Borg targets
and casts repeatedly (`m b e`, `m a d`); sends `q d` (quaff the item in slot d)
seven times between 721,487 and 721,677, the potion kind unlogged; sends `a q` nine
times between 721,727 and 721,827 and `f 0` from 721,587 to 721,847. Mana reaches
0 at 721,797 and stays there. The frames put HP at 82 at 721,767 and at 74 then 108
across a quaff at 721,797. Position is (52,57) from 721,767 to 721,917.

**Before the contact the Borg rested.** The last rest key (`R &`) is at 720,306 and
the next key comes 590 game turns later (59 Druid turns, the length of a rest from
low to full; its end state is not logged). It then walked about 26 turns (721,056 to
721,307) and made contact at 721,427. So the engagement did not start from a skipped
rest. SP at 721,427 is **not logged** (the frames start at 721,767, at 1 SP), but the
stream has **ten spell casts** between 721,427 and 721,787 (`m b e`, `m a d`, at
721,427–721,477, 721,507, 721,517, 721,567 and 721,787) and mana reaches 0 on the
way. **Inferred:** the mana pool was spent on earlier targets while the nest kept
sending more, with no gap long enough to rest.

The retained logs do not identify the first targets. By 721,857 the Borg was out of
mana, and its candidate list shows every spell and device at `nonpositive_return`
and only `BF_THRUST` positive (raw utility 18): a Druid with no mana has one attack.

### 2. The first stegocentipede (721,857–721,907)

Danger 74 with fear, 48 without; HP 77/108. The Phase rule judged the fight not lost
(`#878`, danger without regional fear) and the Borg meleed. One Cure Serious at 67 HP
took it to 107. The stegocentipede died on the fifth melee turn (hits at
721,857, 721,877, 721,887 and 721,907; a miss at 721,897). **That fight was winnable
and was won**, at the cost of one potion.

### 3. The one-turn healing loop (721,917–722,037)

At 721,917 a second stegocentipede and the beetle came into view; another
stegocentipede was tracked at 722,017. The Borg then repeated *quaff, attack, step
back, quaff*. **Source** (`borg_combat_heal.rs`, #1194): a quaff is chosen when HP is
due (a loss of 30% of maximum, or a reply at least equal to HP) and a potion lifts HP
above the **modelled reply**, the damage the awake known monsters are expected to deal
in the next turn. It answers "is the next turn survivable?" and has no horizon for the
fight. The log gives that reply as 48 at the first quaff and 72 from 721,917 on.

| Turn | HP before | Potion | HP at next decision | Net |
|---:|---:|---|---:|---:|
| 721,867 | 67 | Cure Serious | 107 | +40 |
| 721,917 | 65 | Cure Serious | 89 | +24 |
| 721,947 | 42 | Cure Serious | 66 | +24 |
| 721,957 | 66 | Cure Serious | 85 | +19 |
| 721,987 | 75 | Cure Serious (last) | 78 | +3 |
| 722,007 | 65 | Cure Critical | 86 | +21 |
| 722,027 | 71 | Cure Critical (last) | 98 | +27 |

Between the quaffs the Borg attacked the stegocentipede it faced, which went from
49 HP (721,937) to 20 (722,037): a miss at 721,937 and a hit at 721,997 and
722,057, a Stinking Cloud at 722,017 (the only spell of the stretch, on 2 SP) and
misses at 722,037 and 722,047. Seven potions (320 HP nominal) bought one more turn
each: after the first, HP stayed between 42 and 98. The Borg's own fight race
had already said so at 721,977: `1 attackers, 7.000 turns to kill, 16.929
damage/turn, HP 85: not winning (#759)`. **Observed.** The observed loss
per quaff turn (potion minus net) was 0–39 HP, below the modelled 72: the model is a worst case.
The turn after a retreat step and a missed attack, 721,927 to 721,947, cost 47 HP (89 to 42).
That a step away from a double-speed pursuer gives it free rounds is **Inferred**; the
log shows the steps ("90 > 34", "93 > 30", "80 > 24") and the HP only.

### 4. Phase Door refused (722,047–722,057): the unknown-landing cliff

At 722,047 and 722,057 the Phase rule said the fight "looks lost" (danger 72; HP 70
and 61) and *allowed* a Phase Door, and **all five escape tiers then refused it**:
91–95 of 100 sampled landing grids were scary, `93 of them never seen (#1066)`.
Recall was refused too: `modelled contact exposure 1072.68 HP during 34 world ticks`.
The Borg attacked (a miss at 722,047, a hit at 722,057). HP went 70, 61, 44.

At 722,067, **same grid, ten game turns later**, the sample read `0 scary landing
grids of 100` and the Phase Door was read. **Source:** `caution_phase` and
`phase_unknown_policy` (`borg_escape.rs:1442` and `:1487`; `unknown_counts_scary`,
`:1566`) count a never-seen grid as scary only while HP is at least
`escape_phase_unknown_hp_percent` of the maximum. That parameter is 50 (default;
`escape_phase_unknown_scary` = 1 comes from `borg.txt`). The HP percentages match:
70/108 = 65% and 61/108 = 56% (unknown grids counted, Phase refused); 44/108 = 41%,
47/108 = 44% and 15/108 = 14% (unknown grids skipped). The note's
`, N of them never seen (#1066)` suffix, printed only while the policy is on, is
present at 722,047 and 722,057 and absent at 722,067, 722,117 and 722,167. The
parameter text calls the threshold *"Hypothesis: no measurement chose it"*. **A
single HP threshold, not the tactical situation, decided that the Druid took two
more rounds from three attackers.** The 34 "world ticks" equals the engine's
longest Recall delay, `randint0(20) + 15` turns (`effect-handler-general.c:1145`).

### 5. Two Phase Doors and a rest (722,067–722,147)

The first Phase Door (44 HP) landed ten grids east at (64,55) with nothing in view.
The Borg rested three turns (+3 HP) until a stegocentipede came into view at
722,107, stepped, and read a second Phase Door at 47 HP (`25 scary landing grids of
100`). That landing was **nine grids west at (56,54)**, back toward the monsters; that
they had followed along the corridor is **Inferred**. At 722,127–722,147 the Borg
retreated (55,55), (56,56), (56,57) through "possibility of being surrounded"
notes and lost 13 HP (722,147: `Fight race: 3 attackers, 21.000 turns to kill, 34.297
damage/turn, HP 35: not winning`).

### 6. The spur (722,157–722,167)

(56,56) to (56,59) is a one-wide dead-end spur south of the east–west corridor
(death map: `K` at (56,56), `@` at (56,57), wall at y 60). It acts as a choke point:
between 722,157 and 722,167 the log shows **only the beetle attacking**; that the
stegocentipedes were queued behind it is **Inferred**. At 722,157, HP 36, the Phase
rule gave `danger 32 without fear (with fear 72) ... enemy adjacent but the fight is
not lost` and the Borg meleed the beetle (AC 72, 32 HP left). It missed, and two
bites (4d4) took HP from 36 to 15.

### 7. The last Phase Door (722,167–722,170)

At HP 15 the rule judged the fight lost (danger 32 against HP 15), the sample read
`22 scary landing grids of 100 (at most 75)` and the Druid read Phase Door (15 left
in the pack). The terminal frame places it at **(48,53)**, a never-seen grid on the
north row of the nest room. **Observed:** the Borg's map holds `&` at (47,53),
(49,53), (47,54), (48,54) and (49,54), all five of its non-wall neighbours, and wall
above. A stegocentipede attacked at 722,169 (two misses, a sting) and an unseen
monster bit and stung at 722,170: `You die`. That is 18 HP in three hits.

The giant clear centipede is INVISIBLE (`monster.txt`): it was never in the Borg's
view, so no earlier record of it exists, and the Borg could not have reasoned about
it.

## What decided it

| # | Factor | Evidence | Strength |
|---|---|---|---|
| 1 | Fought on after the mana ran out, against a double-speed group next to a nest | mana 0 from 721,797; one positive attack candidate; 117 stegocentipede blows; the Borg had rested at 720,306 | Observed; the full-rest start is **Inferred** |
| 2 | Healing judged one turn at a time | seven quaffs, each lifting HP over the modelled reply; "not winning" already logged at 721,977 | Observed + Source |
| 3 | The 50%-HP cliff in the unknown-landing gate | refused at 65% and 56%, accepted at 41%; the log suffix and the code agree | Observed + Source |
| 4 | The last landing sample cannot see unexplored ground | below 50% HP never-seen grids are skipped (Source); the landing grid was never seen and had five occupied neighbours (Observed); the sample's contents are **not** logged | Observed + Source; the link is **Inferred** |
| 5 | Meleeing the beetle at 36 HP on "danger 32 without fear" | HP 36 against a one-turn danger of 32; HP 15 two bites later | Observed |
| 6 | Not reading Recall | refused on modelled exposure; shortest delay 15 turns | Inferred (below) |

**Recall.** A read at 722,047 or later fires, at the earliest, 15 Druid turns later
(722,197 or after), so it could not have saved the run as played. A read at 721,857,
the first retained decision, fires between 722,007 and 722,197; death came at 722,170,
so 17 of the 20 possible delays (15 to 31) would have landed first **if** the Borg
had stayed alive. That is a **Hypothesis**: a different action changes the random stream
and the fight. It does not show the refusal was wrong.

**Left unused at death:** 15 Phase Door (3 read), 9 Word of Recall, the Staff of Cure
Light Wounds (20 HP per use; a use costs a turn and can fail) and the gold. At
the spur, 20 HP a turn would have exceeded a lone beetle's roughly 10 HP a turn.
Whether the core ever uses a staff in combat healing is not answered here (all quaffs
are potions; no `u` appears).

## Could it have rested?

Before the fight it did (above). During it, the evidence points the other way.

**Source** (`borg_recover.rs` at the pin). A mana rest starts when SP is below 80% of
the maximum (`recover_mana_rest_sp_tenths` 8: 20 of 26 here), the danger is low enough
(`avoidance` over `recover_danger_divisor` 4, or the stricter divisor 10), nothing in
view blocks it (`borg_check_rest`), and food, cuts and poison allow it. The setting
`recover_mana_rest_full_hp` is on. Both holds that keep a Borg from resting near a
monster are **off** in this run: `recover_rest_monster_turns` = 0 and
`recover_rest_reach_stairs` = 0. So nothing in the settings stopped a rest
that the game itself would allow. The game does not allow one with an awake monster in
view: a rest breaks at once, and the contact here was continuous from 721,427 (keys
every ten turns, all attacks, casts, quaffs, shots or steps).

**Observed:** the one rest during the retained fight is `R &` at 722,077, after the
first Phase Door. It ran three turns (44 to 47 HP, 0 to 1 SP) and ended when the next
stegocentipede came into view at 722,107. Against monsters at speed +10 that follow
by smell (20) and hearing (12), a rest that needs a quiet minute is not available once
they are awake and tracking. The question is therefore not "why did it not rest" but
"why did it not leave before it ran dry".

**Where the choice was.** The ranged exchange from 721,727 (`a q`, then `f 0`) means
the stegocentipede was still at range for several Druid turns while mana was already
at 0 to 1 and `BF_THRUST` was the only positive attack. That window, roughly 721,727
to 721,857, is where leaving (stairs, Recall, Phase and rest) was cheapest. Its notes
are not retained (the messages start at 721,856), so what the core considered then,
and whether it logged a Recall forecast, is unknown.

**How to change it: hypotheses, each testable.**

1. **A "mana gone" trigger for casters.** When a caster whose best attack was a spell
   is at or below a floor of its mana (for instance below `recover_mana_rest_sp_tenths`),
   an awake mover is known that is faster than the Borg, and the fight race
   (`#759`) is not clearly winning on melee alone, do not wait for the monster to arrive:
   read Phase Door or Recall, or walk to a close staircase, while the monster is still
   at range. Cost to measure: it will also fire on fights the Borg wins today.
2. **An earlier Recall.** `caution_recall_survival` refuses a flight Recall when the
   modelled contact exposure over the longest delay (34 turns) reaches HP. At 722,047 that
   figure was 1,072 HP. The same forecast taken while the first monster is still ten
   grids away should pass. Test: log the forecast on every think from the first
   awake mover in view, and read Recall at the first pass when the Borg is `leaving`.
3. **Count the mana in the fight race.** `#759` uses "finite supplies"; give a caster's
   mana the same treatment, so "not winning" appears when the SP for the kill is not
   there, not only when HP loses the race.
4. **A pre-fight floor.** Resting to full before the walk already happened here. A
   higher floor would not have changed this death, since the pool was spent during
   the fight. It is not the lever.

**How to test any of them.** The startup seed is now in the record and the key stream
is retained, so the run can in principle be rebuilt from birth with the recorder build
and the recorded inputs; that would also give the missing messages and notes for
721,427 to 721,856, the SP history, and saves just before contact for counterfactual
starts. That needs the build at `1ae411b1f` with the same compiler as the originating
machine, and a replay that matches the recorded RNG state at frame 1 and the death
at 722,170. A saved start restores the game but not the Borg's memory, so results on a
loaded save are fresh-Borg trials, not the original life.

## Replay from the seed and two experiments (2026-11-29)

**Replay.** Build: `1ae411b1f` with GCC 13.3 on x86-64 (argument order right to left,
as the harness requires), recorder on, `harness/run.sh OUT 4004229632 0 2 730000 menu,exact`
(Human, Druid), the settings in this directory.
- **The birth reproduces exactly.** Frame 1 has the same RNG state and index (17) as
  `birth-seed.json`.
- **The play does not.** Comparing the Borg's keys with `recorded-actions.txt.gz`
  (leaving out the pseudo-keys 57344 and the spaces that the X11 stream logs and the
  headless frontend does not), 118 keys agree and the 119th differs at **game turn 701**:
  the original steps `9`, the replay `3`, during exploration on DL1 after several
  town/DL1 stair changes. Two independent replays are identical to each other (66,861
  keys), so the build is deterministic; the original differs from it for a reason this
  evidence does not show. **No code path before turn 701 in the retained files can
  explain it**; the owner's full native recording (inputs, RNG stream) is the missing
  evidence. Until then **the original life cannot be rebuilt**, so the missing notes
  (721,427 to 721,856), the SP history and a save before the contact are still
  unavailable.
- **The replay is another life from the same seed**, and it ends at game turn 513,437,
  CL7, DL1 (max DL2): out of light (`Need to refuel but cant!`), tunnelling, killed by
  an unseen monster (`Something bites you`). It is a reproducible death in its own
  right (same command), unrelated to the nest. It was not analysed further here.

**The mana test (experiment).** `caution_mana_gone_percent`: a caster below a share of its
SP, with an awake faster monster in view, tries the flight Recall before the fight. In
three short fresh-start runs it fired twice (a giant white mouse, speed +10), and the
existing survival forecast refused both times (`modelled contact exposure 105.96 HP`
against 35 HP). The same forecast refused Recall for the stegocentipedes at 722,047
(1,072 HP against 70). **A mana test that only starts Recall cannot make this Borg leave**
while a double-speed monster is in view: the forecast charges the longest delay (34 turns)
at the full contact rate. Leaving on foot was not possible either (the stairs were over 20
steps away, the monsters move two grids a turn). So, on this evidence, the point where a
mana test could matter is before the monsters are awake and near, which is what
detection is for.

**Detect Life for the Druid (experiment).** The core's panel check tries Detect Evil,
Detect Monsters, Read Minds and Seek Battle; none is a Druid spell, and Detect Life is only
in the study ratings. Switch `light_detect_life` adds it. It needs the Druid's own override
`light_detect_evil_spell_min_level__druid` (shipped at 10, the #685 mana rule) to be at or
below the Druid's level, otherwise the whole chain is skipped; the global value does not
override the class value. From a saved CL6 Druid on DL1/town, with that override at 1,
it cast Detect Life **98 times in about 3,000 Druid turns** (6% failure, 1 SP), logged
`You sense life!` and `Detected evil` and marked each panel. The control run with the
same save and seed never cast it. Not shown: what the Borg does with a detected nest,
whether the mana it costs is worth it, or whether it avoids a death like this one. That
needs exploring play at CL10 or more, on many starts (a borg-zoo request, RULES 20), and
the nest-avoidance rule itself is still to be designed. The patch
([experiment-detect-life-and-mana-gate.patch](experiment-detect-life-and-mana-gate.patch),
three files, both switches default 0) is not applied to any repository.

## What this evidence cannot show

- **No pre-fight checkpoint.** Only the exit save exists, so there is no saved
  position from which to try an alternative. The "first observable contact"
  start the Cemetery prefers cannot be made from this recording; the full recorder
  streams and the matching executable remain on the originating machine.
- **No exact replay.** The startup seed reproduces the birth but not the play (diverges
  at game turn 701, see above); the exit save was not reopened and the recording was not
  replay-verified. The frame excerpt starts at 721,767 and the
  messages at 721,856.
- **The landing samples are not retained.** Which grids the 22-of-100 at 722,167
  counted is unknown, and so is whether a sampled grid lay in the nest.
- **One life.** The numbers describe this death; none is a rate, and no parameter
  value here is a recommendation.

## Questions for the core, as hypotheses to test

None is proposed as a change; each needs a measurement before it is a claim.

1. **The #1066 cliff.** Does a hard threshold at 50% HP help or hurt? Here it refused
   a Phase Door at 65% and 56% and accepted it at 41%. Test
   `escape_phase_unknown_hp_percent` at 0, 50 and 100 on a shared start, and on the cases
   the gate was written for (Priest 694417276, Blackguard 2025089708).
2. **Healing that buys turns but not the fight.** `#1194` asks whether the next reply is
   survivable. Compare it, on a start like this one, with a rule that also reads the fight
   race (`#759` said "not winning" at 721,977, three potions before the last).
3. **A landing sample blind to unexplored ground.** Below the threshold the sampler
   skips unknown grids, which is when an unexplored room is most likely to be the
   landing. What the Borg should assume about unseen ground near a nest is a design
   question, not a patch.
4. **Nest awareness.** Out-of-depth `c`, `K` and `S` at DL5 are the signature of a
   Creepy crawlies nest, and the engine lets the Borg's own death dump see it. Does the
   core treat a nest as a room to keep away from, and does the stairs-or-Recall decision
   happen early, while the first monster is still alone?
5. **What a caster does when its mana is gone and a faster group is still coming.**
   See [Could it have rested?](#could-it-have-rested) above. Also **the Staff of Cure
   Light Wounds** in combat healing.

## Where the evidence is

| Question | File |
|---|---|
| Final messages and the Borg's own notes, 721,856–722,170 (705 lines) | [final-combat.jsonl](final-combat.jsonl) |
| Every think from 721,857: HP, SP, healing count, danger, goals, keys, attack candidates | [final-decisions.jsonl.gz](final-decisions.jsonl.gz) |
| Positions, HP and SP by tick; gear at death | [final-frames.jsonl.gz](final-frames.jsonl.gz), [terminal-frame.json](terminal-frame.json) |
| The death map, with true monster positions (`&`) | [death-map.txt.gz](death-map.txt.gz), [borg-death-log.txt.gz](borg-death-log.txt.gz) |
| Every key the Borg sent | [recorded-actions.txt.gz](recorded-actions.txt.gz) |
| Settings and parameters in force | [borg.txt](borg.txt), [params-core.json](params-core.json), [settings-resolved.json](settings-resolved.json) |
| The exit save | [death.save.gz](death.save.gz) |
