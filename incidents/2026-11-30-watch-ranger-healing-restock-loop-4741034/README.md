# Ranger drinks a reserve potion to make space and returns to town

The CL26 Elf Ranger `Borg261130030010` on Track P `dbd3e9ebc1bd6d75ac7a449313e4da74686e602f` repeatedly restocked to two healing potions, descended to DL1, drank one at full HP, and returned to town. The live recording logged 27 return triggers at one of two healing potions from turn 4,700,000 through the pause. In the final complete cycle, PBorg bought a CLW on turn 4,739,609, drank it via `borg_drop_hole` at 4,740,536 while at 196/196 HP and zero danger, and took the stairs up on 4,740,556. [Source issue #1593](https://github.com/diegoami/borg-reborn-rs/issues/1593)

The [evidence archive](ranger-healing-restock-evidence.tar.gz) contains the native save and Borg map, both verified at turn 4,741,034, the exact settings, the live excerpts, and the bounded reload. The [checksum](SHA256SUMS) and inner manifest cover the retained files. The original recording remains on the recording machine.

## Reproduce from a copied save

Use the executable built from the pinned revision and run this from its game directory after extracting the evidence archive.

```sh
evidence=/absolute/path/to/extracted/evidence
run=$(mktemp -d)
mkdir "$run"/{user,save,archive,panic,scores,diag}
cp "$evidence/settings/"* "$run/user/"
cp "$evidence/checkpoint.save" "$run/save/Ranger"
BORG_CORE=borg-rs BORG_RUN_DIR="$run/diag" TZ=UTC LC_ALL=C.UTF-8 \
  flock /tmp/angband-validation.lock ./angband -mborgh -uRanger \
  -duser="$run/user" -dsave="$run/save" -darchive="$run/archive" \
  -dpanic="$run/panic" -dscores="$run/scores" -- \
  -seed 1 -race 2 -class 7 -load "$run/save/Ranger" -keep-load-rng \
  -exact-turns -turns 4744034 -msglog "$run/messages.log" -summary "$run/summary.json"
```

The reload began with fresh Borg memory and retained the saved engine RNG. The seed argument is for the harness. At 4,743,727 on DL1, `borg_drop_hole` drank one of two healing potions at full HP and zero danger. The Borg started returning ten ticks later and reached town at 4,743,747. He was alive in town at the end of the bounded check.
