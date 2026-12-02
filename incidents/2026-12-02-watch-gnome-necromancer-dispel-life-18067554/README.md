# Gnome Necromancer repeats Dispel Life and mana recovery on DL1

Watched PBorg session `Borg261202124628` on Track P `3916bf7f2160f04ef361008bfd6b5f4c1d5fad6a`, X11 with recorder v0.3.1. The source issue is [borg-reborn-rs #1706](https://github.com/diegoami/borg-reborn-rs/issues/1706). The LOS scoring path was introduced in [#1515](https://github.com/diegoami/borg-reborn-rs/issues/1515) and was enabled in this run.

The level 30 Necromancer stayed at (93,56) on DL1 with 243/243 HP. The final 100 PBorg decisions before the manual pause were 80 Dispel Life casts and 20 recovery rests. Their first and last decision turns were 18,052,304 and 18,067,541. In 209 sampled state frames ending with the pause at turn 18,067,554, a small kobold at (74,55) always had 8 HP. At turn 18,067,541 the spell won with raw utility 12 and adjusted utility 21. The next frame shows the mana decrease from 123 to 103 and the kobold at 8 HP. The reason for the mismatch between PBorg's score and the engine outcome remains open.

## Evidence

- [Trace](trace-excerpts.jsonl), [messages](messages-excerpts.jsonl), and [frames](frames-excerpts.jsonl) are verbatim selected lines from the original streams. Full recording `20261202-124629-Borg261202124628.UNoVP4` and diagnostics `20261202-124629.uQkZr7` were retained on the recording machine. Screen deltas require the original contiguous stream.
- [Settings](settings/) contains the recorded configuration, resolved settings, and the effective Dispel Life scoring flag. [Recording identity](recording.json) gives the executable checksum.
- The [native save](paused-world-fingerprint.save) is the recorder's forked save on exit, at the same game turn as the pause. The [fingerprint check](save-verification.json) matches it to the original exit frame. No Borg map was available and no reload or replay was verified. The save preserves engine state, while reloading starts with fresh Borg memory.
- [SHA256SUMS](SHA256SUMS) covers the packet.
