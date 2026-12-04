# Assessment: Gnome Ranger 1756050355, wild cat, turn 1,728 (head 608b670a)

**Same game as an earlier dossier.** The key stream of this death hashes to
`d7787aad535e76cb01792675d93b69f51e45565a90e8301cff8765e26310d41b`, the same as the
`6bac5b6f` death of the same seed, [D-cc1647c9…](../D-cc1647c9af35aca97f952e11c818e23bbfddf7a351c167bb4e64615f87b1e109/)
(borg-cemetery [PR 214](https://github.com/diegoami/borg-cemetery/pull/214),
`runs/2026-12-03-6bac-deaths/`; the relative link works once that PR is merged).
The two dossiers differ in the build that played them, which is why their encounter
families, and so their IDs, differ. They are one life, not two samples. The zoo cell
[`classes-1800-full`, run 47284000769](https://github.com/diegoami/borg-zoo/actions/runs/47284000769)
played the same 1,117 keys on the head. `borg_combat_heal.rs` is unchanged between the two
commits, and the diff of `borg_caution.rs` and `borg_fast_fragile.rs` has no healing line.

**The heal chain, confirmed on the head** by an instrumented replay whose keys still match
(stderr prints only; 608b670a): at HP 1/13 (turn 1,718) the #926 rule lifted the ban
(`banned=false`); #1194 `quaff_for_reply` saw a modelled reply of 18, and a Cure Light Wounds
restores to `min(1 + 20, 13)` = 13, so `covers_reply` was false and no potion was drunk. The
refusal also set `legacy_wound_potions` to false, which turned off the potion in `borg_heal`'s
"Healing Level 1"; the heal-band roll (20, band 6 skips below 1) did not skip. 3 Cure Light
Wounds were carried and none drunk. Leads, not measurements (RULES 14).

Case: [runs/2026-12-04-608b-ranger-deaths](../../runs/2026-12-04-608b-ranger-deaths/README.md).
Report: [https://claude.ai/artifact/8Dq7nexzAE3DtmNUFFKLjK](https://claude.ai/artifact/8Dq7nexzAE3DtmNUFFKLjK).

**One-change replays (local, one fresh Borg, leads):** a forced potion at HP 1 (key 1114) and walking to the stairs at first sight, 2 steps with `<` at turn 1,700 (key 1069), both leave the Borg alive at turn 100,000, CL6. Ranger slack 0 to 3 and `fast_fragile_policy` 0 replay the death key for key. Filed: [Parametrized-Borg#1745](https://github.com/diegoami/Parametrized-Borg/issues/1745). Details: the case README.
