# Blackguard carries two Curing device stacks and no Cure Critical Wounds

The CL27 Dwarf Blackguard `Borg261129211603` on Track P revision `5269df446c0643206d57a7032a24359b0699efdd` stopped at 250 feet on turn 3,442,968. The Borg map and the frame's gear observation show three Rods of Curing and three Staves of Curing with ten charges. They occupy two pack slots. No Potion of Cure Critical Wounds (CCW) appears in the pack. [borg-reborn-rs #1556](https://github.com/diegoami/borg-reborn-rs/issues/1556)

The [messages](curing-messages.jsonl) show a staff successfully clearing stun at turn 2,973,668, the most recent recorded CCW purchase and uses, and the last town departure at turn 3,419,042. That departure reports four free slots and zero of the three CCW wanted for DL21. The excerpt does not show a contemporaneous CCW offer or a device stack blocking a purchase.

The [map](borg-map.txt.gz), [gear observation](gear-observation.json), settings, and [copied character-slot save](character-slot.save.gz) are included. The save's internal turn and behavior on reload have not been verified. The complete X11 recording remains on the originating machine.
