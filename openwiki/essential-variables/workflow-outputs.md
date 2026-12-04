---
type: Layer Set
title: Workflow outputs
description: Collections written by on-demand and what-if runs (per-user ids, dated flood_prediction runs, none-/what_now-
  runs). Listed under their EV too; this is the cross-cut view.
tags: [essential-variable, workflow-output, what-if]
generated: {by: czdt-okf-author/ev_scaffold.py, at: '2026-12-04T00:00:00Z'}
status: draft
stale_after: '2027-01-03T00:00:00Z'
relations:
- {predicate: includes, target: /essential-variables/flooded-fraction.md}
- {predicate: includes, target: /essential-variables/impacted-population.md}
- {predicate: includes, target: /essential-variables/precipitation.md}
- {predicate: includes, target: /essential-variables/soil-moisture.md}
---

# Workflow outputs

A run's collection id is `<owner or run>-<variable>`. Its parameters are not recorded in the STAC collection today (no back-association from layer to input deck), so an agent cannot reconstruct how a run was made from the catalog alone.

<!-- ev:generated -->
28 run collections.

| collection | EV | window |
|---|---|---|
| `flood_prediction_2026-10-06-TotalPrecip_tavg` | [Precipitation](./precipitation.md) | 2026-10-01 → 2026-10-02 |
| `none-TotalPrecip_tavg` | [Precipitation](./precipitation.md) | 2025-09-15 → 2025-09-16 |
| `what_now-TotalPrecip_tavg` | [Precipitation](./precipitation.md) | 2025-09-03 → 2025-09-09 |
| `flood_prediction_2026-10-06-SoilMoist_tavg_0` | [Soil moisture](./soil-moisture.md) | 2026-10-01 → 2026-10-02 |
| `none-SoilMoist_tavg_0` | [Soil moisture](./soil-moisture.md) | 2025-09-15 → 2025-09-16 |
| `what_now-SoilMoist_tavg_0` | [Soil moisture](./soil-moisture.md) | 2025-09-03 → 2025-09-09 |
| `daily_flood_prediction_20250825-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2025-08-25 → 2025-08-31 |
| `daily_flood_prediction_20250826-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2025-08-26 → 2025-09-01 |
| `flood_prediction_2026-10-06-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2026-10-01 → 2026-10-02 |
| `flood_prediction_2026-10-06-SurfElev_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2026-10-01 → 2026-10-01 |
| `flood_prediction_2026-10-06_forecast-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2026-10-01 → 2026-10-07 |
| `joshua_d_rodriguez_jpl_nasa_gov-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2016-09-15 → 2016-09-21 |
| `none-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2016-09-15 → 2025-09-21 |
| `paul_grogan_asu_edu-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2026-01-14 → 2026-01-20 |
| `sarah_emergency-coastal_gov-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2016-09-15 → 2016-09-21 |
| `sujen_shah_jpl_nasa_gov-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2016-09-15 → 2016-09-21 |
| `tallen_odu_edu-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2026-01-08 → 2026-02-16 |
| `vuong_t_ly_nasa_gov-FloodedFrac_tavg` | [Flooded fraction and surface water elevation (LIS)](./flooded-fraction.md) | 2016-09-15 → 2026-01-20 |
| `6001ebc1-cf1d-4c29-8df6-04099f63aa16-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `bennett_w_huffman_jpl_nasa_gov-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `c96d55b6-2340-41c2-aeb8-b35cd18ee273-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `daily_flood_prediction_20250826-impacted_population` | [Impacted population](./impacted-population.md) | 2025-08-26 → 2025-09-01 |
| `flood_prediction_2026-10-06-impacted_population` | [Impacted population](./impacted-population.md) | 2026-10-01 → 2026-10-07 |
| `none-impacted_population` | [Impacted population](./impacted-population.md) | 2016-10-12 → 2025-09-21 |
| `sarah_emergency-coastal_gov-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `sujen_shah_jpl_nasa_gov-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `tallen_odu_edu-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
| `vuong_t_ly_nasa_gov-impacted_population` | [Impacted population](./impacted-population.md) | 2020-01-01 → 2020-01-01 |
<!-- /ev:generated -->

## Notes

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
