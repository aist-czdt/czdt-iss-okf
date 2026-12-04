---
type: Essential Variable
title: Water temperature (CBEFS)
description: VIMS CBEFS modelled surface and bottom water temperature in Chesapeake Bay.
mmgis_group: Nowcast / Water temperature
keepup_window_days: 31
tags: [essential-variable, water-temperature]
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
- {predicate: dataset_family, target: /datasets/cbefs-chesroms.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: chesroms_ECB_HR_avg-bottom-forecast-temp
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-temp'
  collection: chesroms_ECB_HR_avg-bottom-forecast-temp
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-temp'
  first: '2025-05-02'
  last: '2025-10-01'
  lag_days: 429
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: temp
  source_concept: chesroms_ECB_HR_avg-bottom-forecast
- id: chesroms_ECB_HR_avg-bottom-nowcast-temp
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-temp'
  collection: chesroms_ECB_HR_avg-bottom-nowcast-temp
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-temp'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: temp
  source_concept: chesroms_ECB_HR_avg-bottom-nowcast
- id: chesroms_ECB_HR_avg-surface-forecast-temp
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-temp'
  collection: chesroms_ECB_HR_avg-surface-forecast-temp
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-temp'
  first: '2025-05-02'
  last: '2025-08-28'
  lag_days: 463
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: temp
  source_concept: chesroms_ECB_HR_avg-surface-forecast
- id: chesroms_ECB_HR_avg-surface-nowcast-temp
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-temp'
  collection: chesroms_ECB_HR_avg-surface-nowcast-temp
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-temp'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: temp
  source_concept: chesroms_ECB_HR_avg-surface-nowcast
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Water temperature (CBEFS)

VIMS CBEFS modelled surface and bottom water temperature in Chesapeake Bay.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 4 layers: 4 archive.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `chesroms_ECB_HR_avg-bottom-forecast-temp`<br>VIMS CBEFS : ECB_HR_avg-bottom-forecast-temp | stac | archive | 2025-05-02 → 2025-10-01 | 429 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-bottom-nowcast-temp`<br>VIMS CBEFS : ECB_HR_avg-bottom-nowcast-temp | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-forecast-temp`<br>VIMS CBEFS : ECB_HR_avg-surface-forecast-temp | stac | archive | 2025-05-02 → 2025-08-28 | 463 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-nowcast-temp`<br>VIMS CBEFS : ECB_HR_avg-surface-nowcast-temp | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
<!-- /ev:generated -->

## Notes

* CBEFS domain: Chesapeake Bay only, [-77.37, 36.55, -75.03, 39.61]. ROMS output is regridded to 0.005°. Sigma layer s0 is the surface and s19 the bottom; `_1` is the nowcast and `_2` the forecast. (/datasets/cbefs-chesroms.md)
* **pgSTAC stops in 2025** (see [salinity](./salinity.md)). STAC titles now read `VIMS CBEFS : …` (catalog clean-up). (live pgSTAC check 2026-11-05)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
