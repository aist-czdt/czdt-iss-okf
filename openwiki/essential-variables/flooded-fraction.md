---
type: Essential Variable
title: Flooded fraction and surface water elevation (LIS)
description: 'LIS flood forecasts: flooded fraction and surface water elevation, operational daily runs and what-if runs.'
mmgis_group: Forecast / Flooding
keepup_window_days: 31
tags: [essential-variable, flooded-fraction]
generated: {by: czdt-okf-author/ev_scaffold.py, at: '2026-12-04T00:00:00Z'}
status: draft
stale_after: '2027-01-03T00:00:00Z'
relations:
- {predicate: ingested_by, target: /pipelines/localized-pipeline.md}
- {predicate: published_by, target: /pipelines/catalog-job.md}
- {predicate: stored_as, target: /formats/zarr.md}
- {predicate: stored_as, target: /formats/cog.md}
- {predicate: served_by, target: /services/mmgis-stac-api.md}
- {predicate: rolled_up_by, target: /pipelines/stac-concat.md}
- {predicate: dataset_family, target: /datasets/lis.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: 2016_hurricane_matthew_forecast-FloodedFrac_tavg
  kind: stac
  role: event
  collection: 2016_hurricane_matthew_forecast-FloodedFrac_tavg
  first: '2016-09-17'
  last: '2016-10-20'
  lag_days: 3697
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: 2016_hurricane_matthew_forecast
- id: daily_flood_prediction-FloodedFrac_tavg
  kind: stac
  role: keep-up
  collection: daily_flood_prediction-FloodedFrac_tavg
  first: '2016-09-01'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  max_lag_days: 7
  source_concept: daily_flood_prediction
- id: daily_flood_prediction-SurfElev_tavg
  kind: stac
  role: keep-up
  label: LIS land surface model output
  collection: daily_flood_prediction-SurfElev_tavg
  stac_title: LIS land surface model output
  first: '2026-08-25'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SurfElev_tavg
  max_lag_days: 7
  source_concept: daily_flood_prediction
- id: daily_flood_prediction_20250825-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: daily_flood_prediction_20250825-FloodedFrac_tavg
  first: '2025-08-25'
  last: '2025-08-31'
  lag_days: 460
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: daily_flood_prediction_20250825
- id: daily_flood_prediction_20250826-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: daily_flood_prediction_20250826-FloodedFrac_tavg
  first: '2025-08-26'
  last: '2025-09-01'
  lag_days: 459
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: daily_flood_prediction_20250826
- id: daily_flood_prediction_forecast-FloodedFrac_tavg
  kind: stac
  role: keep-up
  collection: daily_flood_prediction_forecast-FloodedFrac_tavg
  first: '2016-09-05'
  last: '2026-12-05'
  lag_days: -1
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  max_lag_days: 7
  source_concept: daily_flood_prediction_forecast
- id: flood_prediction_2026-10-06-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: flood_prediction_2026-10-06-FloodedFrac_tavg
  stac_title: LIS land surface model output
  first: '2026-10-01'
  last: '2026-10-02'
  lag_days: 63
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: FloodedFrac_tavg
  source_concept: flood_prediction_2026-10-06
- id: flood_prediction_2026-10-06-SurfElev_tavg
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: flood_prediction_2026-10-06-SurfElev_tavg
  stac_title: LIS land surface model output
  first: '2026-10-01'
  last: '2026-10-01'
  lag_days: 64
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SurfElev_tavg
  source_concept: flood_prediction_2026-10-06
- id: flood_prediction_2026-10-06_forecast-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: flood_prediction_2026-10-06_forecast-FloodedFrac_tavg
  first: '2026-10-01'
  last: '2026-10-07'
  lag_days: 58
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: flood_prediction_2026-10-06_forecast
- id: joshua_d_rodriguez_jpl_nasa_gov-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: joshua_d_rodriguez_jpl_nasa_gov-FloodedFrac_tavg
  first: '2016-09-15'
  last: '2016-09-21'
  lag_days: 3726
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: joshua_d_rodriguez_jpl_nasa_gov
- id: lis_FloodedFrac_tavg
  kind: stac
  role: reference
  collection: lis_FloodedFrac_tavg
  first: '1970-01-01'
  bbox: [-180.0, -90.0, 180.0, 90.0]
- id: none-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: none-FloodedFrac_tavg
  first: '2016-09-15'
  last: '2025-09-21'
  lag_days: 439
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: none
- id: paul_grogan_asu_edu-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: paul_grogan_asu_edu-FloodedFrac_tavg
  first: '2026-01-14'
  last: '2026-01-20'
  lag_days: 318
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: paul_grogan_asu_edu
- id: sarah_emergency-coastal_gov-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: sarah_emergency-coastal_gov-FloodedFrac_tavg
  first: '2016-09-15'
  last: '2016-09-21'
  lag_days: 3726
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: sarah_emergency-coastal_gov
- id: sujen_shah_jpl_nasa_gov-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: sujen_shah_jpl_nasa_gov-FloodedFrac_tavg
  first: '2016-09-15'
  last: '2016-09-21'
  lag_days: 3726
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: sujen_shah_jpl_nasa_gov
- id: tallen_odu_edu-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: tallen_odu_edu-FloodedFrac_tavg
  first: '2026-01-08'
  last: '2026-02-16'
  lag_days: 291
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: tallen_odu_edu
- id: vuong_t_ly_nasa_gov-FloodedFrac_tavg
  kind: stac
  role: workflow-output
  collection: vuong_t_ly_nasa_gov-FloodedFrac_tavg
  first: '2016-09-15'
  last: '2026-01-20'
  lag_days: 318
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: FloodedFrac_tavg
  source_concept: vuong_t_ly_nasa_gov
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Flooded fraction and surface water elevation (LIS)

LIS flood forecasts: flooded fraction and surface water elevation, operational daily runs and what-if runs.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 17 layers: 1 event, 3 keep-up, 1 reference, 12 workflow-output.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `2016_hurricane_matthew_forecast-FloodedFrac_tavg`<br>2016_hurricane_matthew_forecast-FloodedFrac_tavg | stac | event | 2016-09-17 → 2016-10-20 | 3697 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction-FloodedFrac_tavg`<br>daily_flood_prediction-FloodedFrac_tavg | stac | keep-up | 2016-09-01 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction-SurfElev_tavg`<br>LIS land surface model output | stac | keep-up | 2026-08-25 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) |
| `daily_flood_prediction_20250825-FloodedFrac_tavg`<br>daily_flood_prediction_20250825-FloodedFrac_tavg | stac | workflow-output | 2025-08-25 → 2025-08-31 | 460 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction_20250826-FloodedFrac_tavg`<br>daily_flood_prediction_20250826-FloodedFrac_tavg | stac | workflow-output | 2025-08-26 → 2025-09-01 | 459 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction_forecast-FloodedFrac_tavg`<br>daily_flood_prediction_forecast-FloodedFrac_tavg | stac | keep-up | 2016-09-05 → 2026-12-05 | -1 | pgSTAC (COG `asset` + `zarr`) — no title |
| `flood_prediction_2026-10-06-FloodedFrac_tavg`<br>LIS land surface model output | stac | workflow-output | 2026-10-01 → 2026-10-02 | 63 | pgSTAC (COG `asset` + `zarr`) |
| `flood_prediction_2026-10-06-SurfElev_tavg`<br>LIS land surface model output | stac | workflow-output | 2026-10-01 → 2026-10-01 | 64 | pgSTAC (COG `asset` + `zarr`) |
| `flood_prediction_2026-10-06_forecast-FloodedFrac_tavg`<br>flood_prediction_2026-10-06_forecast-FloodedFrac_tavg | stac | workflow-output | 2026-10-01 → 2026-10-07 | 58 | pgSTAC (COG `asset` + `zarr`) — no title |
| `joshua_d_rodriguez_jpl_nasa_gov-FloodedFrac_tavg`<br>joshua_d_rodriguez_jpl_nasa_gov-FloodedFrac_tavg | stac | workflow-output | 2016-09-15 → 2016-09-21 | 3726 | pgSTAC (COG `asset` + `zarr`) — no title |
| `lis_FloodedFrac_tavg`<br>lis_FloodedFrac_tavg | stac | reference | 1970-01-01 → ? |  | pgSTAC (COG `asset` + `zarr`) — no title |
| `none-FloodedFrac_tavg`<br>none-FloodedFrac_tavg | stac | workflow-output | 2016-09-15 → 2025-09-21 | 439 | pgSTAC (COG `asset` + `zarr`) — no title |
| `paul_grogan_asu_edu-FloodedFrac_tavg`<br>paul_grogan_asu_edu-FloodedFrac_tavg | stac | workflow-output | 2026-01-14 → 2026-01-20 | 318 | pgSTAC (COG `asset` + `zarr`) — no title |
| `sarah_emergency-coastal_gov-FloodedFrac_tavg`<br>sarah_emergency-coastal_gov-FloodedFrac_tavg | stac | workflow-output | 2016-09-15 → 2016-09-21 | 3726 | pgSTAC (COG `asset` + `zarr`) — no title |
| `sujen_shah_jpl_nasa_gov-FloodedFrac_tavg`<br>sujen_shah_jpl_nasa_gov-FloodedFrac_tavg | stac | workflow-output | 2016-09-15 → 2016-09-21 | 3726 | pgSTAC (COG `asset` + `zarr`) — no title |
| `tallen_odu_edu-FloodedFrac_tavg`<br>tallen_odu_edu-FloodedFrac_tavg | stac | workflow-output | 2026-01-08 → 2026-02-16 | 291 | pgSTAC (COG `asset` + `zarr`) — no title |
| `vuong_t_ly_nasa_gov-FloodedFrac_tavg`<br>vuong_t_ly_nasa_gov-FloodedFrac_tavg | stac | workflow-output | 2016-09-15 → 2026-01-20 | 318 | pgSTAC (COG `asset` + `zarr`) — no title |
<!-- /ev:generated -->

## Notes

* Run families: `daily_flood_prediction_forecast-*` holds the 5-day forecasts and `daily_flood_prediction-*` the nowcast. `flood_prediction_YYYY-MM-DD-*` and `daily_flood_prediction_YYYYMMDD-*` are single runs, and owner-prefixed ids are what-if runs ([workflow outputs](./workflow-outputs.md)).
* `FloodedFrac_tavg` covers [-77.7, 36.4, -75.2, 39.9], a smaller box than the other LIS variables. `lis_FloodedFrac_tavg` is a legacy underscore id with a 1970/global collection extent; its items sit in the Chesapeake box. (live pgSTAC check 2026-11-05)
* Permanent water should be masked upstream, before impact assessment. A "calm day" mask can still carry antecedent flooding (Idalia before Ophelia). A percentile mask (pixels flooded ~95% of the time) was offered on 2026-11-05. (CZDT status meeting 2026-11-05)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
