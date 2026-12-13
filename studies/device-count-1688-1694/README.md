# Device requirements count devices: switch trials (Parametrized-Borg#1688, #1694)

Counterfactual replays for two Parametrized-Borg Track P switches. Each arm loads a
private copy of a save retained here and plays 90,000 game turns with the save's
engine RNG (`keep-load-rng`). The arms differ only in one setting. They are
alternative continuations of the same lives, **not independent samples**, and
claim no improvement (Parametrized-Borg RULES 14): borg-zoo measures that.

| PR | Switch | Build (`diegoami/Parametrized-Borg`, clean tree) |
|---|---|---|
| [#1692](https://github.com/diegoami/Parametrized-Borg/pull/1692) (#1688) | `town_device_detect_devices`: the detection device row asks for one charged device, not 5 charges | `3e39f0458e916c93eb6d0f8e0ff52f45e2f26ea6` ([1692/BUILD_ID](1692/BUILD_ID)) |
| [#1695](https://github.com/diegoami/Parametrized-Borg/pull/1695) (#1694) | `town_device_rows_devices`: the attack, escape and control rows do the same | `4ecca494598ab5e3b0085ced9e31f6c9600542a7` ([1695/BUILD_ID](1695/BUILD_ID)) |

Both builds include the review fix of #1692: a device row takes what the engine's
charge split gives a part of a stack, and a rod counts only when ready now.

## Inputs

| Save | Source | SHA-256 |
|---|---|---|
| `mage.save` | [Gnome Mage, turn 2,706,814](../../incidents/2026-12-01-watch-gnome-mage-snaga-2710105/) (`Borg261201093957-predeath.save`) | `0c1f661d6780644d299fcb38ac8dc859a4098cfdb84f2d32a8efe3263392ce1a` |
| `priest.save` | [Half-Elf Priest, turn 532,580](../../incidents/2026-12-01-watch-half-elf-priest-weight-cleanup-532580/) (`Borg261201003013.save`) | `71a09c353ed6f0803e3561179f5638c92fd789919157fd174bdce97c9892fd23` |

From a Parametrized-Borg worktree at the build, after
`BORG_IMPL=rust harness/build.sh`, with the save copied into `$SAVES`:

```sh
SAVE_ROOT=$SAVES PBORG_SET="$(cat <arm>/pborg_set.txt)" \
  harness/run.sh <out> 1 4 1 2796814 exact,keep-load-rng,save=mage.save   # Mage
SAVE_ROOT=$SAVES PBORG_SET="$(cat <arm>/pborg_set.txt)" \
  harness/run.sh <out> 1 1 3 622580 exact,keep-load-rng,save=priest.save  # Priest
```

The default core (borg-rs) plays, with the build's shipped `harness/pborg.yaml`
and the arm's override. Each arm keeps `pborg_set.txt`, the run's `config.txt`
(settings, save and profile hashes), `summary.json`, `keys.log.gz`,
`messages.log.gz` and `device-events.txt` (the wand, staff and rod sales,
drops, purchases and recharges). [arms.json](arms.json) lists each arm's key
stream hash and last game turn.

Arms: `mage` and `priest` at the shipped settings; `mageold` is the Mage with
the three #1681 switches off (`junk_shed_unvalued`, `junk_shed_group`,
`junk_spare_books` = 0), the heavier load the #1688 case was found at. `-0` is
the switch off, `-1` on.

## Results

No arm died.

| Arms | Keys | What differs |
|---|---|---|
| 1692 `mage-0` / `mage-1` | identical | A Recharging backfire destroys one Staff of Detect Evil at turn 2,721,231 in both, before any visit could shed it |
| 1692 `mageold-0` / `mageold-1` | differ | Off: both staves are kept until the dungeon drops the whole stack (4 charges) at turn 2,721,193. On: the town sells one staff at turn 2,716,650 and keeps the other (lost later to a Recharging backfire at 2,730,866) |
| 1692 `priest-0` / `priest-1` | identical | No detection device carried |
| 1695 `mage-0` / `mage-1` | differ | Last visit only. Off: the town sells the Wand of Lightning Bolts (6 charges, turn 2,796,151) and keeps Magic Missile (7). On: the arrival sells the Wand of Magic Missile (turn 2,796,178) and keeps Lightning Bolts |
| 1695 `mageold-0` / `mageold-1` | identical | |
| 1695 `priest-0` / `priest-1` | identical | |

Consistency: 1695 `mage-0` and `mageold-0` play the same keys as 1692 `mage-1`
and `mageold-1` (same switches, the later build).

Not exercised: no arm carried two copies of the same attack, escape or control
device, or a device stack whose charges are fewer than its copies; those cases
are covered by the unit tests named in the PRs.
