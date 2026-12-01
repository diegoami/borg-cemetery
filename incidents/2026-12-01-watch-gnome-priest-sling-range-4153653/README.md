# Gnome Priest skips a sling shot at maximum range

On dungeon level 20, PBorg paced between two squares while trying to recover mana. The character was `Borg261201214307`, a level 26 Gnome Priest at 200/200 HP. From (83,45) and (83,46), the nearest Old Forest Tree was at (73,46), ten squares away. The Priest had a Sling of Accuracy (×2) (+19,+10) and 24 rounded pebbles in the quiver. The attack trace gave launching a missile zero utility at both 6 and 7 mana. At 7 mana, Orb of Draining won and emptied the pool. This happened eight times between turns 4,150,403 and 4,153,653. [Source bug #1697](https://github.com/diegoami/borg-reborn-rs/issues/1697)

The engine allows a ×2 sling to shoot ten squares. The PBorg path evaluator stops before checking the last step. The recorded trees sometimes cast confusion from this distance and regenerated between Orbs. The owner paused PBorg at turn 4,153,840 and later resumed play. The game was alive at the end of the recording. [Incident discussion #204](https://github.com/diegoami/borg-cemetery/issues/204)

## Provenance and evidence

- Source revision `81a3deee43c672adb282c1910620fae5b224e8dc`, PBorg, X11, recorder v0.3.1. The native executable SHA-256 is in [recording.json](recording.json).
- Original recording `20261201-214856-Borg261201214307.FP0MYR` and diagnostics `20261201-214856.8S2aSr` remain on the recording machine. [Frames](frames-excerpts.jsonl), [decisions](trace-excerpts.jsonl), and [messages](messages-excerpts.jsonl) are verbatim selected lines from those streams. The frame excerpt includes the initial character identity, inventory at frame 506913, the decision and immediate aftermath, the pause and the session exit. Frame cell deltas require the original contiguous stream for screen reconstruction.
- [Settings](settings/) contains the recorded configuration and effective settings. [SHA256SUMS](SHA256SUMS) covers the packet.
- [Exit save](exit-world-fingerprint.save) is the recorder's forked native save at turn **4,467,383**, frame **551335**. Its FNV-1a fingerprint `9fa0c450b846e241` matches the exit frame. This save is from after the encounter. An encounter-time save or map was unavailable, and no replay has been verified.
