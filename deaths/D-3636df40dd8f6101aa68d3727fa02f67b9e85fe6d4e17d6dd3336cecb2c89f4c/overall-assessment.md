# Assessment: Half-Orc Ranger 413321922, wild cat, turn 7,695 (head 608b670a)

**A new death with the same blocking rule** as Gnome Ranger 1756050355 (dossier
[D-e63d7c8a…](../D-e63d7c8a76551c38bbf20a2f3a6617d9467a9b694fb2e163d29973b0e63dc5f8/); its
`6bac5b6f` predecessor is in borg-cemetery [PR 214](https://github.com/diegoami/borg-cemetery/pull/214)).
Zoo cell `classes-1800-medium`, run
[47283993610](https://github.com/diegoami/borg-zoo/actions/runs/47283993610).

**From birth.** Turns 0 to 541: shopping (3 torches, 3 Cure Light Wounds, 3 rations, 46 arrows).
Turns 541 to 7,667: 887 stair transits (444 descents) between the town and DL1 under "C exploration:
nothing reachable left within the leash (#1098)" and "Stair scum"; 8 shots, 1 melee swing (a giant
white mouse, turn 2,423), 4 kills, still CL1; a 4th Cure Light Wounds bought at turn 5,855. Turn 7,667:
the 444th DL1 arrival; a floor item one step away pulled it off the staircase; two unseen wild cats
clawed it (HP 15 to 10, turn 7,676). At HP 10/15 a Phase Door was refused by the #1066 landing
sampler ("100 never-seen landing grids of 100, at most 75"). It shot one cat, claws at 7,681 and 7,686
took it to 1 HP, and it died at turn 7,695 on the up staircase it had just stepped onto.

**The heal chain** (instrumented replay, keys match): HP 1/15, #926 ban lifted (`banned=false`),
#1194 modelled reply 18, a Cure Light Wounds restores to `min(1 + 20, 15)` = 15, `covers_reply`
false, no potion; `legacy_wound_potions` false, so "Healing Level 1" did not drink either; band
roll 13 did not skip. 4 Cure Light Wounds were carried, 4 Phase Door, none used. Melee played no part
in the death: the one swing was 5,272 turns earlier.

**Counterfactual (one local fresh replay, not a sample):** with `explore_mixed_not_in_stair_scum`
at 0 (#1732, shipped on, "not measured") the same start diverges at key 136 and is alive at turn
100,000, CL6, maximum depth 2.

Case: [runs/2026-12-04-608b-ranger-deaths](../../runs/2026-12-04-608b-ranger-deaths/README.md).
Report: [https://claude.ai/artifact/8Dq7nexzAE3DtmNUFFKLjK](https://claude.ai/artifact/8Dq7nexzAE3DtmNUFFKLjK).

**One-change replays (local, one fresh Borg, leads):** a forced potion at HP 1 (key 3671) leaves the Borg alive at turn 100,000, CL5; walking to the stairs at first sight (one step, two claws, HP 10 to 6, `<` at turn 7,688; key 3658) leaves it alive, CL6. Ranger slack 0 to 3 and `fast_fragile_policy` 0 replay the death key for key. Filed: [Parametrized-Borg#1745](https://github.com/diegoami/Parametrized-Borg/issues/1745). Details: the case README.
