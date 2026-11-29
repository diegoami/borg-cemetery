# Human Necromancer carries a Lantern of Brightness

PBorg on Track P revision `1ae411b1f0ba2b908fb85e9e8790100eb405d1c4` picked up a Lantern of Brightness (7500 turns) <+1> at DL7 on turn 2,508,336. At the CL26 town pause on turn 3,303,615, the Borg map still shows the lantern in inventory slot `t` and equipment slot `f` empty. The two diagnostic frame observations show one lantern at full fuel after pickup and again at the pause. The recorder reports its base kind and its weight as 5 lb. [borg-reborn-rs #1540](https://github.com/diegoami/borg-reborn-rs/issues/1540)

The [messages](lantern-messages.jsonl) show the initial pickup and two subsequent examples of the Borg disposing of plain lanterns. The retained lantern’s ego gives only +1 light. The source issue tracks whether the Necromancer’s Unlight ability should exclude light-only gear from the spare-gear and Home retention rules. The recording does not identify the exact keep branch.

The [map](borg-map.txt.gz) identifies the equipment and pack slots. The [character-slot save](character-slot.save.gz) was copied after the pause. Its internal turn and behavior on reload were not tested. The settings, build receipt, bounded messages, and frame observations accompany it. The full recording remains on the originating machine.
