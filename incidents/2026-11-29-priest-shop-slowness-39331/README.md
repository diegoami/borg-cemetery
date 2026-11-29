# Priest loops on Ignore at the Alchemy Shop entrance

Human Priest `Borg261129052830`, CL2, town, deepest DL1. Track P `8fb22590dc006b8a9af429ca60d7cfab4dec909f`, default borg-rs core, X11 recorder executable SHA-256 `729b8fed7b1cd377741db5ead6a915fa68c9712a076e31dcbd03f4796e834938`.

At turn 39,321 the Borg sold one unidentified Chartreuse Potion, identifying the flavour as Slowness. Five remained. At turn 39,331 the Borg stood on the Alchemy Shop entrance and repeatedly sent `k f a` to ignore the individual stack. The log alternates between Slowness and Slowness `{ignore}`. The trace contains 1,167 consecutive copies of those keys at that same game turn. Angband's individual Ignore menu toggles the flag. Its automatic drop routine skips shop squares, so the stack remains carried.

## Evidence

- [Native save](priest.save) and [Borg map dump](priest.map), both at turn 39,331. The map includes the Borg's map, perceived equipment, pack, Home, and skills. It is a readable snapshot of part of the Borg's memory. Reloading the native save creates fresh Borg runtime state.
- [Original decisions](trace-core.jsonl), [native messages](messages.jsonl), and [resolved settings](settings-resolved.json).
- The original startup profile is included as `pborg.yaml`, `borg.txt`, `scary_monsters.txt`, and `errands_plan.txt`. Recorder run `20261129-052832-Borg261129052830.rkkUXE` and diagnostics run `20261129-052831.MpN9ie` remain on the recording host.

## Reproduce from the save

Use a Track P headless-capable Angband binary at the pinned revision and copy this case into a private profile. From the binary's game directory so it finds `lib/`, run the following with `case_dir` set to the absolute path to this case.

```bash
profile=$(mktemp -d)
mkdir "$profile"/{user,save,archive,panic,scores}
cp "$case_dir"/{pborg.yaml,borg.txt,scary_monsters.txt,errands_plan.txt} "$profile/user/"
cp "$case_dir/priest.save" "$profile/save/PriestCheck"
BORG_CORE=borg-rs flock /tmp/angband-validation.lock ./angband -mborgh -uPriestCheck \
  -duser="$profile/user" -dsave="$profile/save" -darchive="$profile/archive" \
  -dpanic="$profile/panic" -dscores="$profile/scores" \
  -- -seed 1 -race 0 -class 3 -load "$profile/save/PriestCheck" -keep-load-rng \
  -keys 30 -summary "$profile/summary.json" -msglog "$profile/messages.log"
```

The 30-key bound returned at turn 39,331 with alternating ignore messages. `-keep-load-rng` preserves the save's RNG state. See the [summary](checkpoint-repro-summary.json) and [messages](checkpoint-repro-messages.log).

## Original birth seed

The original engine seed was **3084506508**. It was recovered from the startup clock input and process ID using the engine's Unix seeding formula. Advancing the engine RNG from that seed matched all 32 state words and the index in the first recorded frame. A fresh deterministic headless Human Priest using the same seed and startup profile was alive on DL1 at CL4 at turn 39,332 and did not exhibit the loop. The X11 recording's birth inputs and subsequent decisions are part of the original run. The attached checkpoint reproduces the defect without those inputs. [Seed-only test summary](seed-only-summary.json)
