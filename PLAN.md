# Milestones

## Open integration work

- [Fight/Recall evidence PR #88](https://github.com/diegoami/borg-cemetery/pull/88)
  is a draft with merge conflicts. Preserve the published review pin and
  original evidence when preparing a refreshed integration. The PR calls for
  owner-directed review before merge. Population measurement is tracked in
  [Zoo #511](https://github.com/diegoami/borg-zoo/issues/511).
- [Suite 2 PR #82](https://github.com/diegoami/borg-cemetery/pull/82) is stacked
  on the conflicted draft [#68](https://github.com/diegoami/borg-cemetery/pull/68).
  The nine-class yield run completed without harness failures. Its observed
  yields suggested that Warrior, Paladin and Rogue would exceed the 12-shard
  cap before reaching 111 usable starts each. The
  [Zoo #184 hold](https://github.com/diegoami/borg-zoo/issues/184#issuecomment-7141217072)
  calls for the shard and search cap changes and an owner-selected mechanism
  before resuming the harvest.

- Zoo imports of 2026-12-02/04 await merge: [#212](https://github.com/diegoami/borg-cemetery/pull/212)
  (32 new death dossiers from nine `compare` runs) and
  [#215](https://github.com/diegoami/borg-cemetery/pull/215) (57 survivor saves
  from four runs). Both were green and clean on 2026-12-05. Merge #212 first,
  then run `python3 scripts/save_catalog.py build --check` on #215 against
  the new `main`. [#209](https://github.com/diegoami/borg-cemetery/pull/209)
  (the Gnome Necromancer Dispel Life loop) has failing `test` checks that have
  not been investigated.

## Owner acceptance (2026-11-20)

M1 and M2 are **accepted at their frozen review pins**. The owner explicitly
accepted the proposal to leave `reviewed` unchanged. See the
[acceptance record](docs/reviews/ACCEPTANCE-20261120.md) for exact identities,
review findings, receipts and retained limitations. Tags `m1` and `m2` identify
the accepted M1 publication and M2 Cemetery head respectively. Acceptance does
not select another milestone or approve later main work. Pending-acceptance
wording in the dated historical directions below describes its earlier state.

## Owner-directed caster bank (2026-11-16)

The owner requested continued scenario work, prioritizing low-level casters,
different equipment combinations, and extraction from deaths/near deaths.
`synthetic/low-level-casters/` adds a provenance-checked incident candidate index
and a bounded four-class birth matrix. This instruction authorizes that scoped
bank work without changing the frozen M2 Warrior review packet or accepting M1/M2.
Caster equipment application remains reborn #382; unsupported records are
explicitly untested. No P2/P3 population experiment or acceptance tag is implied.

| Milestone | Scope | State |
| --- | --- | --- |
| M1. Recorded runs, replay and human alternatives | Pinned seeded CI; human-readable death and scenario reports; recordings and saved-position trials; case-local launchers; alternative human-play attachment; shared version caches; statistics by build | **Accepted 2026-11-20**, publication `7d5d1422`, tag `m1`; `reviewed` unchanged |
| M2 / synthetic P1. Small generated-depth suite | One class, depths 5/10/15, one seed, birth kit plus one observed level tier; deterministic manifests, bounded execution, independent outcome/failure fields, candidate danger screens and reports; pinned cemetery CI | **Accepted 2026-11-20**, Cemetery `ec332c62`, tag `m2`; `reviewed` unchanged |

The owner instructed continued implementation with review at the milestone.
This selects the bounded synthetic P1 work under #5 and reborn #371. It does
not accept M1, move its review pin, or authorize expansion into synthetic P2/P3.
The existing synthetic-start PRs are integration checkpoints, not a task-level
review stop. The milestone packet will pin both repositories and the real suite.

### M2 / synthetic P1 exit

- Human Warrior, depths 5/10/15, seed 101; birth kit and one level tier derived
  from a real observed run. Record observation provenance and sampling limits;
  do not call a single observed kit a population average.
- A strict declarative build contract applied by reborn without an input save;
  unsupported native item/state features fail visibly rather than disappearing.
- Stable scenario identity independent of the executable under test; explicit
  harness capability, profile/build-catalog digests and exact runtime pins.
- Bounded suite runner and human/machine reports with complete denominators,
  death/survival/stopped separated from failure/mismatch/timeout. Low HP is only
  a candidate screen; qualified null-move coverage/count is unavailable in P1.
- Fake-adapter regression cases, a real six-cell pinned suite and a read-only
  game-execution CI workflow. Synthetic outcomes never enter natural registries.
- Freeze for owner-run milestone review with exact pins, evidence and limitations.
  Qualified null-move diagnostics and wider catalogs belong to P2; paired
  two-build impact comparison belongs to P3.

The owner requested the first milestone review on 2026-11-15 and will choose
or run its reviewer. M2 is separately selected above. Automated causal discovery,
tuning proposals, exact uninterrupted Borg-memory continuation and wider
recorder-version qualification remain future work, not M1 completion claims.

[Milestone M1](https://github.com/diegoami/borg-cemetery/milestone/1) ·
[Review PR #1: main → reviewed](https://github.com/diegoami/borg-cemetery/pull/1).

## M1 boundary

- Baseline: `44d97669ebdf7390b384656c61365b0ca30f3266`, the last commit before
  this implementation session's collection/replay work.
- Implementation head: `cd562eabc40267a15be3eb7d2036d65e6f0c4a5a`.
- [Review packet and evidence](docs/reviews/M1/README.md).
- [Independent reviewer prompt](docs/reviews/M1/PROMPT.md).

`reviewed` is bootstrapped at the pre-M1 baseline so `main` → `reviewed` shows
the milestone's diff. That bootstrap is **not** a claim that the imported
historical data or baseline passed a review. The historical publication head is
`7d5d1422d4429db932c5f3d3b6279a837ec9123b`; its additions after the implementation
head were documentation-only. PR #1 now follows later `main`, including code and
data outside M1. Its current diff must not be described as documentation-only
preparation or accepted in full on the strength of the frozen M1 review.
The [2026-11-20 response](docs/reviews/M1/REVIEW-RESPONSE-20261120.md) records the
review findings and dated integration checks. The owner accepted the scoped
historical publication on 2026-11-20, leaving `reviewed` unchanged. M2 has
a [separate review response](docs/reviews/M2/REVIEW-RESPONSE-20261120.md).

The owner's 2026-11-20 scoped acceptance supersedes the earlier expectation of
acceptance by merging this live PR. Tags record the frozen milestones; neither
review PR is merged into `reviewed`, because their diffs include broader history.
The branch boundary remains at the pre-M1 baseline until separately instructed.

## Owner-requested redesign proposal

The [controlled-experiment design](docs/cemetery-redesign.md) proposes replacing
routine permanent Git report collection with fixed seed cohorts, exact
build/configuration identities, database-backed attempts, bounded external
evidence and on-demand analysis/reconstruction. Near-deaths require independent
engine evidence; findings feed scenario trials and cohort validation.

The broader database/service redesign remains planning, not an implementation
commitment. Only the bounded synthetic P1 subset selected above is authorized. M1 remains unaccepted; its implementation pin and
existing evidence are unchanged. The proposal includes delivery slices and
acceptance criteria for a later owner decision.


## Owner-selected execution/storage direction (2026-11-16)

[Cemetery #32](https://github.com/diegoami/borg-cemetery/issues/32) records a
Cemetery-first database/artifact design followed by an alternate saved-scenario
executor: local CLI or optional Cemetery CI retains runs and intermediate
checkpoints, while Zoo ingests pinned result snapshots, aggregates them and
owns report presentation. Zoo-executed pinned Cemetery inputs remain supported.
Both modes share one scenario/save/run identity and storage contract.

Joint architecture coordination remains in
[Zoo #114](https://github.com/diegoami/borg-zoo/issues/114); both executor modes
feed [Zoo #144](https://github.com/diegoami/borg-zoo/issues/144).
[Cemetery #31](https://github.com/diegoami/borg-cemetery/issues/31) supplies
living 100k checkpoint/continuation requirements. The
[updated design](docs/cemetery-redesign.md) records the ownership and sequence.
This selects the architecture direction and planning task; the database and
alternate executor are not implemented. M1/M2 acceptance and review pins are
unchanged; no new implementation milestone has started.

## Owner-requested large caster bank (2026-11-16)

The owner clarified that the saved-encounter bank needs hundreds of cases.
Prepare a larger bank from distinct observed encounter starts, preserving parent
life families, all natural deaths and equipment/resource coverage. Cemetery
owns canonical inputs/evidence; Zoo owns orchestration and comparison reports.
Keep bounded fast shards and a small smoke subset. A full-bank run has its own
measured duration; hundreds of correlated encounters are not hundreds of
independent lives. This follow-up is stacked on the frozen PR #35 implementation
`0e156d804519a937c32e9a70f6b847f384cd9351`; it does not move that review pin,
merge main or accept a milestone/population experiment.

## Owner-requested balanced999 incident bank (2026-11-16)

The owner explicitly requests around1,000 death/near-death scenarios run through
Zoo, corrected to equal class weighting:999 starts,111 each for all nine
classes. Do not retain the earlier proposed caster weighting. Mine actual
fatal encounters and observed damage-to-critical-HP/recovery episodes; preserve
all attempts/deaths, no duplicate-save padding or invented independent lives.
Low-HP recovery is an observed screen, not qualified counterfactual lethality.
Prepare with compact read-only telemetry on source a8355137 (same game/engine
as6d1bca10, mixed-class parity checked), execute saved starts on accepted6d1bca10.
A bounded parallel Zoo harvest supplies the frozen bank, followed by Zoo's
mixed-class smoke and the explicitly requested full999 execution. Baseline
builds are reused across execution shards. No policy/main/milestone promotion
is implied by this owner-directed corpus/execution increment.


## Integrated architecture proposal

The [shared scenario architecture](docs/cemetery-redesign.md),
[scenario contract](docs/architecture/scenario-contract.md) and
[Firebase backend proposal](docs/architecture/firebase-backend.md) from PR #2
are retained as design documents. The [six-finding response](docs/architecture/review-response.md)
and [review prompt](docs/architecture/review-prompt.md) remain available.
Integration preserves the newer Cemetery-storage/Zoo-reporting ownership above;
it does not deploy Firebase, select a new implementation milestone or accept
M1/M2. The historical review pins remain available in their original commits.
