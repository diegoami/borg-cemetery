# Overall assessment: a tengu at turn 427206 (homunculus paralysis)

Human Warrior, CL11, DL5 (max 5), seed 212818316, borg-reborn-rs `9f319641` (Track P), zoo run
[46690175195](https://github.com/diegoami/borg-zoo/actions/runs/46690175195), profile
`reborn-trackp-9f319641-save-ship`. Sources: the run's `messages.log`, `keys.log` and `state.log`
(hashes as in record.json), the core trace and the engine at `574b618c`.

**Verdict (revised 2026-12-02 after reproduction): the homunculus came from a Minor-demons monster pit,
and the game announced it on arrival with "Omens of death haunt this place". borg-core records that
feeling but never uses it, so the Borg explored the level, opened the pit and died.** The owner's first
verdict, "I do not see mistakes here, A freaky homunculus on lvl 5?" (chat, 2026-12-02), was given on the first version's
wrong quote of the level feeling; owner review of the revision is pending.

## Reproduction and generation log

A diagnostic rerun of `9f319641` (local gcc 13.3, so a different binary hash) played the same game:
`keys.log`, `messages.log` and `state.log` hash identically to the zoo's. A stderr-only engine patch
([generation-diag.patch](generation-diag.patch), no RNG use, streams still identical) logged every room
and monster the generator placed. The fatal level ([generation-diag-426371.log](generation-diag-426371.log)):

- generated at turn 426371 while the Borg was powerdiving from DL4; arrival messages "You enter a maze
  of down staircases. Omens of death haunt this place.";
- one `monster pit`, pit type **Minor demons**, monsters drawn at `depth + 10` = 15
  (`src/gen-room.c`, `build_pit`): **30 tengu, 20 lemure, 9 homunculus** at x 49-57, y 4-6;
- every other monster on the level is depth 8 or less (three got the ordinary 1-in-25 out-of-depth
  roll, to level 8).

The "quiet, peaceful place" quoted in the first version of this assessment belongs to the previous DL5 level (turn 424530).

## The ignored feeling

`borg-core/src/borg_messages.rs` matches the danger feeling and `borg_update.rs:1841` stores it in
`think_dungeon.feeling_danger`; nothing reads it. The 4.2 C Borg is the same (`borg-update.c:1682` only
assigns `borg_feeling_danger`). The Borg stayed about 84 player turns, flowed toward dark squares,
opened a door at 426914 and met the pit's lemures, then the tengu and the homunculi.

## Timeline

| Game turn | HP | Fact |
| --- | --- | --- |
| 426371 | 136 | Powerdives to DL5: "You enter a maze of down staircases. Omens of death haunt this place." |
| 426914 | 136 | Opens a door at the Minor-demons pit while flowing to dark squares. |
| 426924 | 136 | Melee with a lemure (depth 8, group). |
| 427062-427104 | 100-111 | A tengu (depth 10, speed +20, BLINK, TELE_TO) blinks around it. "Something commands you to return" repeatedly. The Borg meleed ("fight is not lost: no Phase Door"), quaffed one CLW at 90 HP and decided to leave the level. It carried 65 Phase Door, 44 CLW and no Teleport. |
| 427111, 427121 | 107 | Throws its last Flask of oil, then aims a Wand of Confuse Monster at the unseen tengu (belief 30%). **This is the last Borg decision** (think 26739). |
| 427126-427129 | 107 | Teleported to a monster three times in a row; lands beside a homunculus (depth 15) it had never tracked. |
| 427130 | 106 | "The homunculus hits you. You are paralysed!" |
| 427130-427206 | 106 to -1 | Paralysed to the end. Every remaining key is a space dismissing `-more-`. Tengu, homunculus and lemure blows; repeated teleport-to. "You die." |

## Why the replay seems to skip frames

The Borg acts only when the player can act. Under paralysis the only keys are `-more-`
dismissals, and each covers several monster moves (the tengu gets two per player turn), so one
frame can show 106 to 74 HP.

## Mechanism (engine 574b618c)

- Homunculus: `blow:HIT:PARALYZE:1d2`, depth 15, rarity 3 (`lib/gamedata/monster.txt`).
- Paralysis duration `3 + randint1(rlev)`, up to 18 turns here (`src/mon-blows.c:1023`).
- `PARALYZED` is `NONSTACKING`; only `FREE_ACT` prevents it (`lib/gamedata/player_timed.txt`).
  Potions cannot be quaffed while paralysed.

## What could have been different

Once the tengu were awake, little: Phase Door does not escape a speed +20 teleport-to caster and a CL11
Warrior has no Free Action. The avoidable step was earlier: taking the up staircase it arrived on (or
not exploring) after "Omens of death". Proposed, not filed: use the danger feeling to leave such a
level when weak for the depth, measured in the zoo before adoption.
