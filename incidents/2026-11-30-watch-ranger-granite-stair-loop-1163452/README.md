# Elf Ranger repeats a futile granite dig during stair flight

The CL19 Elf Ranger `Borg261130030010` played the borg-rs core of Track P `dbd3e9ebc1bd6d75ac7a449313e4da74686e602f`. At DL7 he routed toward downstairs. The first step from (y=7, x=48) targeted a remembered kobold at (6,49). The direction command `+9` caused Angband to try tunneling into the granite actually on that square. Every one of the **577** decisions between turns 1,163,452 and 1,169,870 matched a zero-chance digging message.

At turn 1,169,881 the Borg forgot that kobold. The next movement reported a wall and the route changed. The Ranger took the downstairs at 1,169,994 and reached DL8. [Source bug #1587](https://github.com/diegoami/borg-reborn-rs/issues/1587)

The [message excerpt](loop-messages.jsonl.gz) and [decision excerpt](loop-decisions.jsonl.gz) are raw recording lines over the incident. The [checksums](SHA256SUMS) cover the retained files. The original recording remains on the recording machine. No state from before the loop was reloaded to verify reproduction.
