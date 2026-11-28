# Dunadan Blackguard carries redundant digging tools

The watched Dunadan Blackguard `Borg261128234019` used P-Borg build `ddd0af6d70c0b624122776fe4c29863764dff1a4`. At turn 1,820,952 on DL16, he carried two plain 6 lb Shovels, (+1,+5) and (+3,+5). He had dropped an exact duplicate of the (+1,+5) shovel at 1,815,888. At turn 2,294,640 on DL6, the CL26 Blackguard carried three shovels. The earlier acquisition messages identify the two newer ones as a Shovel of Digging and a Shovel of Earthquakes.

The requested behavior is to carry one usable digger, chosen by effective digging ability. This observation supports [borg-reborn-rs #1464](https://github.com/diegoami/borg-reborn-rs/issues/1464).

The [evidence archive](borg-blackguard-spare-diggers.tar.gz) contains a save from the same run, its captured turn, the exact P-Borg settings, the two recorder inventory observations, and the shovel log excerpts. The save and frame observation turns are identified separately. This case includes no matching Borg map or replay. The [archive checksum](SHA256SUMS) and internal manifest cover the retained files.

## Three diggers still carried on the later trip

At turn 3,435,921 the level 28 Blackguard still carried three 6 lb shovels, occupying three slots and weighing 18 lb. They were the Shovel of Digging (+4,+1) <+4>, the Shovel of Earthquakes (+10,+9) <+2,+3>, and a second Shovel of Digging (+7,+5) <+1>. He picked up the third at 2,681,694 and discarded two weaker plain shovels shortly afterwards. The scanned log shows no later disposal of any of these three. That supports testing whether cleanup converges on one tool when several nonidentical diggers are already carried.

The [later evidence archive](borg-blackguard-three-diggers.tar.gz) includes the frame observation, related shovel events, and the latest same-run save with its own turn recorded separately.
