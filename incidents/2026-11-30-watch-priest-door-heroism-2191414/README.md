# Priest recasts Heroism at a doorway, retreats, and repeats

The level 16 Half-Elf Priest `Borg261130012454` on Track P `057165e92f7b11ac57747a70f6dc464e21cb4f45` stalled at 250 feet. In the final stretch, from turn 2,188,000 onward, the decision trace shows five approaches to the same square, 45 attempts to cast Heroism, and five one-square retreats. The Priest remained at full HP. The torch went out during the final rest and the owner paused the Borg at turn 2,191,414. [borg-reborn-rs #883](https://github.com/diegoami/borg-reborn-rs/issues/883)

On the exposed square, estimated danger was 136, of which 100 was regional fear. With no adjacent enemy, the Phase Door rule tried its fallback, which calls `cornered_boost`. Heroism costs two spell points. The Priest spell cures fear and heals 10 HP, but grants the timed Heroism buff only from character level 20. At level 16, the timed-effect check does not stop the fallback from trying it again. Below the reserve, the Borg retreated to a square with zero estimated danger and rested. The next route took it back toward the same danger. The trace does not identify which threat contributed each component of regional fear. [Phase Door fallback](https://github.com/diegoami/borg-reborn-rs/blob/057165e92/borg-core/src/borg_escape.rs#L1379-L1387) · [Priest prayer](https://github.com/diegoami/borg-reborn-rs/blob/057165e92/engine/angband/lib/gamedata/class.txt#L767-L777)

The [evidence archive](priest-door-heroism-evidence.tar.gz) includes the original native save and Borg map, both verified at turn 2,191,414, the recorded settings, and bounded live decisions and messages. The full recording remains on the originating machine. The [archive checksum](SHA256SUMS) and inner manifest cover the retained bytes.

## Bounded reload

From the pinned binary's game directory, set the evidence path to the extracted archive and run:

```sh
evidence=/absolute/path/to/extracted/evidence
run=$(mktemp -d)
mkdir "$run"/{user,save,archive,panic,scores,diag}
cp "$evidence/settings/"* "$run/user/"
cp "$evidence/checkpoint.save" "$run/save/Priest"
BORG_CORE=borg-rs BORG_RUN_DIR="$run/diag" TZ=UTC LC_ALL=C.UTF-8 \
  flock /tmp/angband-validation.lock ./angband -mborgh -uPriest \
  -duser="$run/user" -dsave="$run/save" -darchive="$run/archive" \
  -dpanic="$run/panic" -dscores="$run/scores" -- \
  -seed 1 -race 1 -class 3 -load "$run/save/Priest" -keep-load-rng \
  -exact-turns -turns 2191914 -msglog "$run/messages.log" -summary "$run/summary.json"
```

The reload preserved the save's engine RNG and began with fresh Borg memory. The Priest equipped a fresh torch and reached turn 2,191,914 alive at DL5. There were zero Heroism attempts in the new decision trace. The startup message history contains earlier live casts with a turn prefix of zero.
