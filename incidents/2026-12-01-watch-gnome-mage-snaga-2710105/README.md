# Gnome Mage surrounded and killed by a snaga on DL12

Watched PBorg game `Borg261201093957`. The Mage died at CL18, DL12 (deepest DL12), turn 2710105, with 1,731 gold and 11 Cure Critical Wounds. See the [death map](Borg261201093957-death.map) and the recorder's final frames.

- Track P: `e1ce74903424b381a5d49f08bb1416b036204fb7`.
- Angband: `c14fa18b0c94c29904ce834f243a5d2af1152935`.
- Recorder: v0.3.1, commit `88c9324b9958b7b08fad161841fb1a7fc0c2a3f4`. The executable SHA-256 is in [recording.json](recording.json).
- Birth seed: `495748224`. Applying Unix `Rand_init` to the recorded startup timestamp and PID, then advancing the initialized WELL generator, matched all 32 RNG words and the index in the first recorded frame at turn 1. [Seed receipt](seed-verification.json)

## Recorded sequence

| Turn | Observed action |
| --- | --- |
| 2618069 | Bought a Staff of Teleportation with eight charges for 2,800 gold. It was repeatedly used and recharged on the trip. |
| 2709229 | Used the staff's last charge. The engine reported zero charges remaining. |
| 2709314–2710032 | Read 15 Phase Door scrolls, exhausting the stack. During that stretch, used Cure Light Wounds at turn 2709907. |
| 2710045 | At 47/71 HP with danger 2000, reported `teleports: 0 < 1` and read Word of Recall to restock. |
| 2710057–2710095 | With Recall pending, `borg_attack` acted at 48, 40, 21, and 8 HP. At 8 HP and 0 SP, the trace reported 12 monsters and zero safe grids. The Mage fired the Wand of Magic Missile at a snaga with 43 HP. |
| 2710105 | The snaga killed the Mage before Recall fired. The final frame still shows 11 Cure Critical Wounds. |

The trace establishes the decisions and their sequence. It leaves open when an earlier retreat was feasible, why final-turn healing was skipped, and whether an alternative would have survived.

Other inventory evidence from the same run is in the message excerpts. Town discarded 27 and 18 Phase Door scrolls on separate visits. The Mage used 12 Detect Evil charges between turns 2631139 and 2631563. He read one Identify Rune in the recorded run and died carrying 21. The town spare-gear rule discarded a Cap of Intelligence and the artifact rapier Forasgil. These observations provide context for the inventory review.

## Checkpoint and verification

The [native save](Borg261201093957-predeath.save) is an unmodified living checkpoint from turn 2706814. The death map is the later endpoint at 2710105. The original build loaded a private copy with `-keep-load-rng` and reached turn 2710106 alive at 71 HP. Reloading starts with fresh Borg memory, and this continuation did not reproduce the original death. The original recording establishes the fatal sequence.

For a bounded reload, copy the four original profile files in `settings/` into a private user directory, make a private copy of the save, and launch the original build in headless mode with private user, save and archive directories. Use `-mborgh -- -seed 1 -race 4 -class 1 -load <private-copy> -keep-load-rng -exact-turns -turns 2710106 -summary <output>`. The load retains the save's engine RNG. [Reload receipt](checkpoint-reload-summary.json)

The compressed excerpts retain the original message, decision, and recorder-frame lines. Verify all files with `sha256sum -c SHA256SUMS`.
