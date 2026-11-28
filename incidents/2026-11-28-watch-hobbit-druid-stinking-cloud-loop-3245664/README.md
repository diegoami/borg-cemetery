# Hobbit Druid repeatedly casts Stinking Cloud at the same gallant

The level 24 Hobbit Druid `Borg261128174030` on P-Borg build `4101f6ecdfab65e5bba26cd28de83ccafb9a1d3a` made 3,490 recorded attack selections against the same gallant on DL7. The Borg repeatedly cast Stinking Cloud and rested for mana. At turn 3,245,664 the Druid was at (x159, y31) and the gallant at (x175, y23) still had 28/28 HP. This is a nonfatal case supporting [borg-reborn-rs #1425](https://github.com/diegoami/borg-reborn-rs/issues/1425).

The map and native save match at the final turn. The map documents active ESP and unknown ground between the two positions. An obstructed projectile route is a hypothesis. The captured evidence does not identify the ball's impact square. A 500-turn continuation from the exact-turn save with fresh Borg memory moved onward. Saved engine RNG was retained. The full live session was not replayed.

The [evidence archive](borg-druid-stinking-cloud-loop.tar.gz) includes the native save, map, exact P-Borg settings, combat and decision excerpts, the final player and monster observation, and the fresh-memory comparison. It includes all 3,490 target-selection messages and representative adjacent decisions. The [archive checksum](SHA256SUMS) and the manifest inside the archive cover the retained files.
