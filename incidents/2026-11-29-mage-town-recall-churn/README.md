# Mage drops and replaces Recall while unloading in town

Owner recording `Borg261129020709`, CL13 Mage, returning from DL5. Angband Reborn Track P `f5db1d1681671a6e6f253c737930009602a3c36d`, default borg-rs core. The recording's resolved settings show `town_shop_overloaded = 2`, `town_departure_free_weight = 60` (6 lb), `town_recall_reserve = 2`, and `town_recall_curve_scale_percent = 400`.

| Game turn | Source | Observation |
| --- | --- | --- |
| 1,603,697 | Native frame | On DL5 with 97.8 lb of carried gear and supplies. |
| 1,603,750 | Native messages | “You feel yourself yanked upwards!” |
| 1,603,757–1,603,864 | Native messages | In town, 37 single-item drops marked `borg ignore surplus`. |
| 1,603,869 | Native frame and messages | 81.4 lb. “# Town loadout: no safe way to reach the carry allowance on arrival”. |
| 1,605,324 | Native messages | Bought 8 Word of Recall scrolls for 1,000 gold. |
| 1,605,644 | Native messages | Bought 1 Word of Recall scroll for 125 gold. |
| 1,605,654 and 1,606,474 | Native frames and messages | 73.7 lb. The departure report logged 6.3 lb of headroom, with 6.0 lb requested. |

The first drop was a Word of Recall scroll from a stack of 10. The town decision trace at turn 1,603,757 records the inscription and drop keys in town at zero danger. The dropped items were 8 Word of Recall scrolls, 10 Cure Light Wounds potions, 6 Cure Serious Wounds potions, 5 Cure Critical Wounds potions, 6 Phase Door scrolls, and 2 Remove Hunger scrolls. All 37 drops occurred after Recall landed and before general shopping.

The full native capture is retained on the recording host under `20261129-020710-Borg261129020709.U3eUHB/native/`. The decision trace and effective settings are in diagnostics run `20261129-020710.2iVvkh`. The timeline comes from the original recording. No pre-arrival save is attached and no replay was run.
