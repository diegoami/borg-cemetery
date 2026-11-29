# High-Elf Paladin alternates Narthanc and a War Hammer on staircases

PBorg on Track P revision `213ba7a853645e39dd9ab9a0cf0a6a9480b5559a` repeatedly wielded the Dagger 'Narthanc' (1d4) (+9,+12) [+10] and a War Hammer (3d3) (+2,+5) <+1> while playing the level 11 High-Elf Paladin `Borg261129160817`. The X11 recording shows 976 successful alternating wield actions between turns 1,379,942 and 1,390,262, interspersed with a few other actions and changes of floor. The final 31 decisions were all swaps at DL1 on a down staircase, at full HP and zero estimated danger. A keypress paused PBorg at turn 1,390,272. See [borg-reborn-rs #1505](https://github.com/diegoami/borg-reborn-rs/issues/1505).

The commands in both directions are attributed to `borg_wear_stuff`. The trace does not distinguish its ranked gear path from the legacy equipment trial or expose their scores. The engine's attunement message changed with each swap. Both weapons still showed `{??}`.

The [evidence archive](narthanc-war-hammer-evidence-213ba7a8.tar.gz) includes the live decisions and messages for the incident, effective settings, the native save and map, and the bounded reload output. The native save loads at turn **1,389,945**. The later map is from turn **1,390,272**. The complete live recording remains on the originating machine. The [outer checksum](SHA256SUMS) covers the archive and the inner manifest covers its files.

## Bounded reload

Extract the archive, verify the inner checksums, and run this from the pinned binary's game directory.

```sh
evidence=/absolute/path/to/extracted/evidence
run=$(mktemp -d)
mkdir "$run"/{user,save,archive,panic,scores,diag}
cp "$evidence/settings/"* "$run/user/"
cp "$evidence/checkpoint.save" "$run/save/Paladin"
BORG_CORE=borg-rs BORG_RUN_DIR="$run/diag" TZ=UTC LC_ALL=C.UTF-8 \
  flock /tmp/angband-validation.lock ./angband -mborgh -uPaladin \
  -duser="$run/user" -dsave="$run/save" -darchive="$run/archive" \
  -dpanic="$run/panic" -dscores="$run/scores" -- \
  -seed 1 -race 9 -class 5 -load "$run/save/Paladin" -keep-load-rng \
  -exact-turns -turns 1390572 -msglog "$run/messages.log" -summary "$run/summary.json"
```

The reload starts with fresh Borg memory and retains the save's engine RNG. Seed 1 is the harness argument. The decision trace records two post-load swaps, to the War Hammer at 1,389,957 and back to Narthanc at 1,389,967. The live 31-swap streak did not persist on reload. The character reached turn 1,390,572 alive at DL1. Turn-zero messages printed during startup came from the loaded message history.
