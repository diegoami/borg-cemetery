# Overall assessment: a tengu at turn 427206 (homunculus paralysis)

Human Warrior, CL11, DL5 (max 5), seed 212818316, borg-reborn-rs `9f319641` (Track P), zoo run
[46690175195](https://github.com/diegoami/borg-zoo/actions/runs/46690175195), profile
`reborn-trackp-9f319641-save-ship`. Sources: the run's `messages.log`, `keys.log` and `state.log`
(hashes as in record.json), the core trace and the engine at `574b618c`.

**Verdict: bad luck from an out-of-depth monster. No Borg defect established.** (Owner, chat,
2026-12-02: "I do not see mistakes here, A freaky homunculus on lvl 5?")

## Timeline

| Game turn | HP | Fact |
| --- | --- | --- |
| 424530 | 136 | Arrives on DL5: "This seems a quiet, peaceful place." |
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

Nothing the Borg can reasonably be expected to do at CL11. Phase Door does not escape a speed
+20 teleport-to caster, the level feeling gave no warning, and Free Action is not available to a
CL11 Warrior. The two ranged actions at an unseen tengu were weak but immaterial. No issue opened.
