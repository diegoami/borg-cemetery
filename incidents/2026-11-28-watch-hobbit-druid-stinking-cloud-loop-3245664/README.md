# Hobbit Druid repeatedly casts Stinking Cloud at the same gallant

The level 24 Hobbit Druid `Borg261128174030` on P-Borg build `4101f6ecdfab65e5bba26cd28de83ccafb9a1d3a` made 3,490 recorded attack selections against the same gallant on DL7. The Borg repeatedly cast Stinking Cloud and rested for mana. At turn 3,245,664 the Druid was at (x159, y31) and the gallant at (x175, y23) still had 28/28 HP. This is a nonfatal case supporting [borg-reborn-rs #1425](https://github.com/diegoami/borg-reborn-rs/issues/1425).

The map and native save match at the final turn. The map documents active ESP and unknown ground between the two positions. An obstructed projectile route is a hypothesis. The captured evidence does not identify the ball's impact square. A 500-turn continuation from the exact-turn save with fresh Borg memory moved onward. Saved engine RNG was retained. The full live session was not replayed.

The [evidence archive](borg-druid-stinking-cloud-loop.tar.gz) includes the native save, map, exact P-Borg settings, combat and decision excerpts, the final player and monster observation, and the fresh-memory comparison. It includes all 3,490 target-selection messages and representative adjacent decisions. The [archive checksum](SHA256SUMS) and the manifest inside the archive cover the retained files.

## Recurrence at turn 3,511,372

The same Druid later repeated Stinking Cloud against a soldier on DL7. The log records 2,772 attack selections against (x55, y46) from turn 3,277,838 through 3,511,361. When stopped at 3,511,372, the Druid was at (x54, y27), and the soldier still had 26/26 HP. The Borg map again confirms active ESP. The stopped shots were at engine distance 19, compared with distance 20 at the gallant checkpoint. Both fall within the nominal range of 20. The actual trajectory remains unverified.

The [second evidence archive](borg-druid-stinking-cloud-recurrence-3511372.tar.gz) preserves the matching save and map, exact settings, 2,772 target-selection messages with trace excerpts, and the last player and target observations. This is a later episode in the same recording.
