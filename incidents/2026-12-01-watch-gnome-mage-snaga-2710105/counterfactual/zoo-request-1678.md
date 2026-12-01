# borg-zoo request draft: the hopeless-fight branch (borg-reborn-rs#1678)

Draft for the owner to file in borg-zoo. Nothing has been filed.

## Question

In ordinary play, does the hopeless-fight branch save lives without costing too much progress? The branch reads Word of Recall early in fights it judges unwinnable, then survives the wait. Each early trip costs time and depth.

## Arms

- **Control:** borg-reborn-rs main with the shipped settings.
- **Hopeless:** the same commit with the branch on. As prototyped:
  - **Verdict:** the horde verdict with a capped, net-of-incoming cure budget and pooled attack kinds.
  - **Escapes:** teleport when threatened; else Recall first, then a reachable staircase. The last-resort Recall overrides the #758 forecast.
  - **Recall wait:** teleport only when threatened; Phase Door when surrounded (3+ adjacent, or no free adjacent square); cures past 30% HP lost; two CCW reserved.
  - **Mana:** a reserve for Teleport Self.
  - **Status rules:** the branch stands aside while the Borg is poisoned, cut, confused, blind or hallucinating.

  It needs implementing as named parameters, default off, before a zoo run. The prototype is scratch code: `hopeless-1678-final-core.patch` in the Cemetery case.

## Measures

- Deaths per game and their causes. Separately: deaths in fights the branch judged hopeless, and deaths after a hopeless Recall.
- How often the verdict fires per 1,000 game turns, by class and depth.
- False alarms: fires on fights the control arm won. This needs paired starts.
- The cost of each early trip: game turns spent in town and recalling back, and max depth and character level at fixed game turns.
- How often stairs-first was used, and how often the last-resort Recall overrode #758.

## Evidence so far

Constructed scenarios only, in the Cemetery case [incidents/2026-12-01-watch-gnome-mage-snaga-2710105](../ANALYSIS.md), §5–§11. These are many runs of one encounter with a fresh Borg each time, not independent lives.
