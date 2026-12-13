# How to watch, replay and test this case

Choose the operation below. Watching screenshots, verifying a recording and starting another Borg from a save have different requirements.

## Case-local commands

```bash
./build.sh
./watch.sh
./watch.sh --verify-only
./play.sh --label "My alternative" --note "What I tried"
```

Builds and recording work share this checkout's ignored `.cache/borg-cemetery/` entry, keyed by program/version. An existing older user cache is reused through that entry, preserving its recording paths. A successful version prints "Using cached …" and skips compilation on later calls. Set `BORG_CEMETERY_CACHE` or pass `--cache /path` to choose another location. The first saved-position build needs Git, Rust/Cargo, CMake, a C compiler, Make and X11 development headers. It builds the pinned optional recorder integration separately from the original recorder-off version. Human control needs an X11 display such as WSLg; Ctrl-X saves and exits (acknowledge Return/Escape if prompted). When you exit, the process retains your recording, attempts replay verification, and adds an Alternative human play entry. Verification failures remain labelled; activating the Borg makes the entry mixed human/Borg play. These are repository changes for you to commit/push; unrelated changes are not staged automatically.

## Replay with angband-recorder

**No complete angband-recorder recording is retained for this case.** An engine save or screenshot GIF does not contain the recorder input streams, so neither can be passed to the recorder as a full recording.

For a future case that includes a recorder-enabled recording bundle and its exact recorded executable, the commands are:

```bash
angband-recorder view /path/to/recording 1
angband-recorder replay --verify /path/to/recording /tmp/new-verified-replay
```

The first displays an actual recorded frame; the second reexecutes and verifies the recording. These commands require a compatible bundle and the exact executable at the location recorded by the recorder. They are format instructions, not a claim that this case already contains such a bundle.

[Recorder installation and supported format](https://github.com/diegoami/angband-recorder#readme).

## Build the original version

Install Git, Rust/Cargo, a C compiler, Make, CMake and the X11 development headers. Run from the cemetery checkout; use new output directories.

```bash
git clone https://github.com/diegoami/Parametrized-Borg.git /tmp/cemetery-D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-60d0a7a7
git -C /tmp/cemetery-D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-60d0a7a7 checkout 60d0a7a7857a235fb0d44c5dad194cc3acc73194
BORG_IMPL=rust bash /tmp/cemetery-D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-60d0a7a7/harness/build.sh
```

## Rerun the birth seed

This starts a new process from the original birth. It does not verify a missing recorder bundle.

```bash
BORG_CEMETERY_DIR="$PWD" BORG_IMPL=rust BORG_DEATH_RECORDS_DIR=/tmp/D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-diagnostic-deaths \
  bash /tmp/cemetery-D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-60d0a7a7/harness/run.sh /tmp/D0000-qae6bafb9ce344912c2680de61ed6903a2a799fe1f998f95421884424538d479f-seed-rerun 1073 10 7 95857 menu
```
