# Human Druid killed by a giant clear centipede at 250 feet

The watched Human Druid `Borg261129185859` died at character level 16, dungeon level 5, on game turn **722,170**. The recorder's exit frame and the Borg death log name a **giant clear centipede** as the killer and give the same turn. The terminal frame records −3/108 HP and a maximum depth of 350 feet. The game ran the borg-rs core from Track P revision `1ae411b1f0ba2b908fb85e9e8790100eb405d1c4`. [Terminal frame](terminal-frame.json) · [Death log](borg-death-log.txt.gz)

| Turn | Recorded decision or event |
| ---: | --- |
| 721,957–722,027 | With a stegocentipede adjacent, the Borg used its last two Cure Serious Wounds and last two Cure Critical Wounds potions. Another stegocentipede entered view during this stretch. |
| 722,047–722,057 | The combat threshold allowed considering Phase Door at 70 and 61 HP. The emergency landing samples rejected it, counting 93 and 95 of 100 sampled grids as unsafe. The Borg also rejected Recall on estimated contact damage during its delay. It attacked in melee. |
| 722,067–722,117 | The Borg used Phase Door at 44 HP and again at 47 HP. The first jump bought a brief rest. A stegocentipede was nearby again before the second jump. |
| 722,157 | At 36 HP with a killer brown beetle adjacent, the Phase Door fight check used danger 32 after removing regional fear. It withheld the scroll and attacked with the trident. The attack missed and two bites reduced HP to 15. |
| 722,167–722,170 | The Borg read Phase Door at 15 HP after the landing sample counted 22 unsafe grids out of 100. A stegocentipede stung the Druid after the jump. Two unseen attacks followed, and the engine attributed the fatal hit to a giant clear centipede. |

The death inventory contained 15 Phase Door scrolls, nine Word of Recall scrolls, and one Cure Light Wounds potion. The final decisions raise a question about whether using danger without regional fear made the Borg overconfident at turn 722,157. The logs do not establish that an earlier teleport or a different action would have survived. [Combat excerpt](final-combat.jsonl) · [Decision excerpt](final-decisions.jsonl.gz)

The retained files include the recorder's exit save, the death-time Borg map, a frame excerpt starting at a full frame, original action stream, and the recording's settings and parameter snapshot. The exit save matches the character-slot save byte for byte. The save was not reopened and the full recording was not replay-verified. The full native streams and matching executable remain on the originating machine. This watched death is outside the seeded population registry. [Manifest](MANIFEST.json)

The X11 run used startup RNG seed **4004229632** (`0xeeabb200`). The original clock and process ID give that seed under Angband’s Unix initialization formula. Advancing the seeded generator by 27,983 draws matches all 32 RNG state words and the RNG index in the first recorded frame at turn 1. Exact replay also depends on the recorded inputs. [Seed evidence](birth-seed.json)
