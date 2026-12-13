# Track P deaths in the P8 release repeat (Zoo #756)

**Report:** [Track P Deaths in Zoo 756](https://claude.ai/artifact/UqUcjwJr4ojbAhvHfGJ8J5)
has findings and each death's last 50 recorded screens.

## Source

- borg-zoo run [46866994157](https://github.com/diegoami/borg-zoo/actions/runs/46866994157),
  experiment `reborn-p8-release-post1701-full`, suite `classes-1800-full`
  (900 starts per build), [diegoami/borg-zoo#756](https://github.com/diegoami/borg-zoo/issues/756).
- Selection: **the Track P arm only**. Specimen `4.2.6-reborn-rust-trackp-3916bf7f`
  (Parametrized-Borg `3916bf7f2160f04ef361008bfd6b5f4c1d5fad6a`), profile
  `reborn-p8-release-gate-pilot-shipped`. Main's 11 deaths in the same run are
  not part of this case.
- Both bundles are `reproduced`. A recorder build of `3916bf7f` replayed each
  death from birth, and its keys hash to the cell's `play_sha256`.
- Run page: [runs/zoo-reborn-p8-release-post1701-full-46866994157](../zoo-reborn-p8-release-post1701-full-46866994157/README.md).

## Dossiers

| Seed | Character | Killer | CL | DL (max) | Turn | Game turns on the last level | Dossier |
|---|---|---|---:|---|---:|---:|---|
| 1917135904 | Half-Orc Paladin | poison (white worm masses) | 9 | 1 (2) | 87,390 | 21,815 | [D-6ff729a8…](../../deaths/D-6ff729a84910d788f9a06cf5e5faf15d61a18923f4756b67652cd86bda77a29f/) |
| 1954553879 | Gnome Druid | a brown mold | 6 | 1 (2) | 73,912 | 15,290 | [D-2fc301a6…](../../deaths/D-2fc301a6c76b2ad79ab2e3ec715325651a2bd0ca0c21bcc86ed34a7375c8410f/) |

Main played both starts to the 100,000-turn cap alive.

## Observations

These come from each bundle's `messages.log` and the recorder's final frame.
They are leads, not measurements.

- **Both Borgs were stuck on one DL1 level.** Each took a down staircase to DL2.
  It logged `# Needing to get back on correct depth` and took the connected up
  staircase back to a fresh DL1 level. Neither Borg left that level again. It
  logged `# heading up (bored and unable to dive: N clevel)` because `prepared()`
  refused DL2 (Paladin CL9, Druid CL8). It never found an up staircase: `# Bored
  but unable to flow to up stairs` appears 2,052 times for the Paladin and 199
  times for the Druid. The Druid stood on a down staircase 10 times and never
  took it.
- **Paladin:** white worm masses bred on the level from turn 65,945. The Paladin
  used its last Cure Light Wounds potion at turn 77,334. It then logged
  `# Returning to town: low on healing potions (0/2 carried)`, but had no route
  up and only 6 gold. At CL9 (turn 86,684) it headed for the down staircase at
  cost 22 but never got through the worms. It died of poison. The recorder's kit
  includes an unidentified Potion of Neutralize Poison (*Viscous Pink Potion*,
  picked up at turn 39,127) that the Borg never drank.
- **Druid:** after `# Boosting bravery (3) from 30 to 30000!` at turn 73,350, it
  stepped next to an immobile brown mold. It stayed on that grid for about 500
  game turns and melee'd with a 1d4 Dagger under `Not fixing Confusion next to
  an immobile confuser: attacking first (#867)`. It drank all 6 Cure Light
  Wounds potions and refused Recall (#758). It died confused, with 6 Phase Door
  scrolls and a Word of Recall still in its pack, while the mold had 37 HP left.

## Playing them

A play pack (X11 build of `3916bf7f`, 4 saves per death) is in
`~/borg-play/p8-trackp-756` on the machine that made it:
`./play.sh paladin-1917135904 --to 87090` replays the exact game to that turn.
If you load a save and press Ctrl-Z, a new Borg takes over and plays a different
game.
