# Paladin spends 3,467 digging attempts on a vault wall

The CL26 High-Elf Paladin `Borg261130121455` was at 900 feet on Track P `52182c2cbcfe7cdb7284f619dc96a6e96012f1fa`. He finished digging one wall at turn 3,802,260. From 3,802,276, the route labeled `vault excavation` sent 35 eastward tunnel commands (`T6`). The engine reported 3,467 unsuccessful attempts on granite before the owner paused at 3,831,176. The character had a Shovel (+2,+4). The log's tunnel message means the engine allowed a nonzero chance per dig. It is distinct from the zero-chance stair-flight case in the same [source issue #1587](https://github.com/diegoami/borg-reborn-rs/issues/1587).

The [evidence archive](paladin-vault-granite-evidence.tar.gz) includes the original native save and Borg map, both verified at turn 3,831,176, the recorded settings, bounded live message and decision streams, and the reload outputs. The [outer checksum](SHA256SUMS) and the inner manifest cover the preserved files. The original recording remains on the originating machine.

The startup seed was **2892871988** (`0xac6db934`). Angband's Unix seed formula uses the recorded clock and PID. Advancing that seed through 25,320 draws reproduces all 32 RNG state words and the RNG index in the first frame. The archive includes those inputs and the matched state in `startup-seed.json`. The full recording was not replayed.

## Bounded reload

Extract the evidence archive and run this from the pinned executable's game directory.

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
  -exact-turns -turns 3832176 -msglog "$run/messages.log" -summary "$run/summary.json"
```

The reload starts with fresh Borg memory and preserves the engine RNG in the save. The seed argument satisfies the harness. The Paladin resumed the eastward tunnel at 3,831,201 and issued it again at 3,832,035. He remained alive at DL18 at the end of the bounded run.
