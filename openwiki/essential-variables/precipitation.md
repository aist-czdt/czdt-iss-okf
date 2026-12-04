---
type: Essential Variable
title: Precipitation
description: MERRA-2 hourly precipitation (total, bias-corrected, convective) and LIS total precipitation.
mmgis_group: Nowcast / Precipitation
keepup_window_days: 31
tags: [essential-variable, precipitation]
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
- id: 2016_hurricane_matthew-PRECCON
  kind: stac
  role: event
  collection: 2016_hurricane_matthew-PRECCON
  first: '2016-09-16'
  last: '2016-10-16'
  lag_days: 3701
  bbox: [-180.31, -90.25, 179.69, 90.25]
  variable: PRECCON
  source_concept: 2016_hurricane_matthew
- id: 2016_hurricane_matthew-PRECTOT
  kind: stac
  role: event
  collection: 2016_hurricane_matthew-PRECTOT
  first: '2016-09-16'
  last: '2016-10-16'
  lag_days: 3701
  bbox: [-180.31, -90.25, 179.69, 90.25]
  variable: PRECTOT
  source_concept: 2016_hurricane_matthew
- id: 2016_hurricane_matthew-PRECTOTCORR
  kind: stac
  role: event
  collection: 2016_hurricane_matthew-PRECTOTCORR
  first: '2016-09-16'
  last: '2016-10-16'
  lag_days: 3701
  bbox: [-180.31, -90.25, 179.69, 90.25]
  variable: PRECTOTCORR
  source_concept: 2016_hurricane_matthew
- id: 2016_hurricane_matthew-TotalPrecip_tavg
  kind: stac
  role: event
  label: LIS land surface model output
  collection: 2016_hurricane_matthew-TotalPrecip_tavg
  stac_title: LIS land surface model output
  first: '2016-09-01'
  last: '2016-10-15'
  lag_days: 3702
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: TotalPrecip_tavg
  source_concept: 2016_hurricane_matthew
- id: C1276812838-GES_DISC-PRECCON
  kind: stac
  role: keep-up
  collection: C1276812838-GES_DISC-PRECCON
  first: '2016-08-02'
  last: '2026-11-01'
  lag_days: 33
  bbox: [-180.0, -90.0, 179.69, 90.0]
  variable: PRECCON
  max_lag_days: 60
  source_concept: C1276812838-GES_DISC
- id: C1276812838-GES_DISC-PRECTOT
  kind: stac
  role: keep-up
  collection: C1276812838-GES_DISC-PRECTOT
  first: '2016-08-02'
  last: '2026-11-01'
  lag_days: 33
  bbox: [-180.0, -90.0, 179.69, 90.0]
  variable: PRECTOT
  max_lag_days: 60
  source_concept: C1276812838-GES_DISC
- id: C1276812838-GES_DISC-PRECTOTCORR
  kind: stac
  role: keep-up
  collection: C1276812838-GES_DISC-PRECTOTCORR
  first: '2016-08-01'
  last: '2026-11-01'
  lag_days: 33
  bbox: [-180.0, -90.0, 179.69, 90.0]
  variable: PRECTOTCORR
  max_lag_days: 60
  source_concept: C1276812838-GES_DISC
- id: daily_flood_prediction-TotalPrecip_tavg
  kind: stac
  role: keep-up
  label: LIS land surface model output
  collection: daily_flood_prediction-TotalPrecip_tavg
  stac_title: LIS land surface model output
  first: '2016-09-01'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: TotalPrecip_tavg
  max_lag_days: 7
  source_concept: daily_flood_prediction
- id: flood_prediction_2026-10-06-TotalPrecip_tavg
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: flood_prediction_2026-10-06-TotalPrecip_tavg
  stac_title: LIS land surface model output
  first: '2026-10-01'
  last: '2026-10-02'
  lag_days: 63
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: TotalPrecip_tavg
  source_concept: flood_prediction_2026-10-06
- id: none-TotalPrecip_tavg
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: none-TotalPrecip_tavg
  stac_title: LIS land surface model output
  first: '2025-09-15'
  last: '2025-09-16'
  lag_days: 444
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: TotalPrecip_tavg
  source_concept: none
- id: what_now-TotalPrecip_tavg
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: what_now-TotalPrecip_tavg
  stac_title: LIS land surface model output
  first: '2025-09-03'
  last: '2025-09-09'
  lag_days: 451
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: TotalPrecip_tavg
  source_concept: what_now
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Precipitation

MERRA-2 hourly precipitation (total, bias-corrected, convective) and LIS total precipitation.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 11 layers: 4 event, 4 keep-up, 3 workflow-output.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `2016_hurricane_matthew-PRECCON`<br>2016_hurricane_matthew-PRECCON | stac | event | 2016-09-16 → 2016-10-16 | 3701 | pgSTAC (COG `asset` + `zarr`) — no title |
| `2016_hurricane_matthew-PRECTOT`<br>2016_hurricane_matthew-PRECTOT | stac | event | 2016-09-16 → 2016-10-16 | 3701 | pgSTAC (COG `asset` + `zarr`) — no title |
| `2016_hurricane_matthew-PRECTOTCORR`<br>2016_hurricane_matthew-PRECTOTCORR | stac | event | 2016-09-16 → 2016-10-16 | 3701 | pgSTAC (COG `asset` + `zarr`) — no title |
| `2016_hurricane_matthew-TotalPrecip_tavg`<br>LIS land surface model output | stac | event | 2016-09-01 → 2016-10-15 | 3702 | pgSTAC (COG `asset` + `zarr`) |
| `C1276812838-GES_DISC-PRECCON`<br>C1276812838-GES_DISC-PRECCON | stac | keep-up | 2016-08-02 → 2026-11-01 | 33 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C1276812838-GES_DISC-PRECTOT`<br>C1276812838-GES_DISC-PRECTOT | stac | keep-up | 2016-08-02 → 2026-11-01 | 33 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C1276812838-GES_DISC-PRECTOTCORR`<br>C1276812838-GES_DISC-PRECTOTCORR | stac | keep-up | 2016-08-01 → 2026-11-01 | 33 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction-TotalPrecip_tavg`<br>LIS land surface model output | stac | keep-up | 2016-09-01 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) |
| `flood_prediction_2026-10-06-TotalPrecip_tavg`<br>LIS land surface model output | stac | workflow-output | 2026-10-01 → 2026-10-02 | 63 | pgSTAC (COG `asset` + `zarr`) |
| `none-TotalPrecip_tavg`<br>LIS land surface model output | stac | workflow-output | 2025-09-15 → 2025-09-16 | 444 | pgSTAC (COG `asset` + `zarr`) |
| `what_now-TotalPrecip_tavg`<br>LIS land surface model output | stac | workflow-output | 2025-09-03 → 2025-09-09 | 451 | pgSTAC (COG `asset` + `zarr`) |
<!-- /ev:generated -->

## Notes

* MERRA-2 (`C1276812838-GES_DISC-*`) is **reanalysis**, served in kg m⁻² s⁻¹ (multiply the daily mean of the hourly fields by 86400 for mm/day). It is published 3-5 weeks behind real time, so the scaffold allows it 60 days before calling it stale. A fixed "last 31 days" window can therefore hold no MERRA-2 at all: verify it with `--window 60`, or define its window back from its newest day.
* **LIS precipitation is regional.** `*-TotalPrecip_tavg` covers the LIS domain [-80.6, 36.4, -74.5, 43.0], not the globe. Say so whenever a number is quoted (CZDT meeting 2026-09-15). (live pgSTAC check 2026-11-05)
* IMERG Late (`GPM_3IMERGDL`, ~14 h lag) is not in pgSTAC.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
