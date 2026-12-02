# Zoo deaths: reborn-p8-release-post1707-full, run 46960055294

The natural deaths of borg-zoo run [46960055294](https://github.com/diegoami/borg-zoo/actions/runs/46960055294), imported by `scripts/import_zoo_deaths.py` (borg-zoo#176). 2 of 2 deaths have a dossier. Every dossier was replayed in the zoo with full logs, and its key stream matched the cell's. A repeat is a death the cemetery already had.

| Dossier | Profile | Seed | Character | Cause | Turn | Level | Depth (max) | Import |
| --- | --- | --- | --- | --- | ---: | ---: | --- | --- |
| [D-201117215d0d](../../deaths/D-201117215d0d98e38a41177f7e954c55cbf255a5a19f2313dcb6776030239412/README.md) | reborn-p8-release-gate-pilot-shipped | 799968561 | Elf Druid | poison | 79140 | 6 | 1 (2) | exported |
| [D-29538d34d963](../../deaths/D-29538d34d9634d0de40c857d77420252ecdb7cd7573dd954a3995bfabdb15f08/README.md) | reborn-p8-release-gate-pilot-shipped | 1194051723 | Elf Paladin | a giant white mouse | 59234 | 5 | 1 (2) | exported |

Each dossier's REPLAY.md has the build, watch and rerun commands. A replay and its original are one life, not two samples.

## Report and observations

[Death report with each death's last 50 recorded screens](https://claude.ai/artifact/VR9HQsWSSkFtgt8XZJTfQs) (private to the owner until shared). Both deaths were replayed from birth with a recorder build of `ea2e855d` made with rustc 1.100.1, the compiler CI used, and the key streams match the zoo cells. A first attempt on rustc 1.99.1 diverged mid-game and was discarded ([borg-zoo#942](https://github.com/diegoami/borg-zoo/issues/942)).

Selection: the two Track P deaths of the 900-start release block (#756). Main's 11 deaths in the same block are not included.

- **Paladin 1194051723** (CL5, DL1, turn 59,234, giant white mouse): giant white mice bred from 4 (turn 50,000) to 260 (58,000) to 444 (death); the Paladin ended with no cure potions and no Phase Door, the last read at turn 59,232.
- **Druid 799968561** (CL6, DL1, turn 79,140, poison): fought white worm masses and a small kobold, read Phase Door at 79,133, and was paralysed by a floating eye at 79,139; 3 Phase Door and 2 Neutralize Poison were still in the pack.
- Both Borgs logged flight-Recall refusals (23 and 29 in the final 1,200 game turns).
