---
type: Essential Variable
title: Phytoplankton and particulate carbon
description: PACE OCI phytoplankton carbon and particulate organic carbon; VIMS CBEFS modelled phytoplankton.
mmgis_group: Nowcast / Phytoplankton
keepup_window_days: 31
tags: [essential-variable, phytoplankton-carbon]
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
- {predicate: dataset_family, target: /datasets/pace-swot-gridding.md}
- {predicate: dataset_family, target: /datasets/cbefs-chesroms.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: C3620139643-OB_CLOUD-carbon_phyto
  kind: stac
  role: archive
  collection: C3620139643-OB_CLOUD-carbon_phyto
  first: '2025-07-02'
  last: '2026-03-25'
  lag_days: 254
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: carbon_phyto
  source_concept: C3620139643-OB_CLOUD
- id: C3620139643-OB_CLOUD-poc
  kind: stac
  role: archive
  collection: C3620139643-OB_CLOUD-poc
  first: '2025-07-02'
  last: '2026-03-25'
  lag_days: 254
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: poc
  source_concept: C3620139643-OB_CLOUD
- id: C4124887054-OB_CLOUD-carbon_phyto
  kind: stac
  role: keep-up
  collection: C4124887054-OB_CLOUD-carbon_phyto
  first: '2026-04-01'
  last: '2026-12-03'
  lag_days: 1
  bbox: [-80.59, 36.41, -74.5, 43.01]
  variable: carbon_phyto
  max_lag_days: 7
  source_concept: C4124887054-OB_CLOUD
- id: C4124887054-OB_CLOUD-poc
  kind: stac
  role: keep-up
  collection: C4124887054-OB_CLOUD-poc
  first: '2026-04-01'
  last: '2026-12-03'
  lag_days: 1
  bbox: [-80.59, 36.41, -74.5, 43.01]
  variable: poc
  max_lag_days: 7
  source_concept: C4124887054-OB_CLOUD
- id: chesroms_ECB_HR_avg-bottom-forecast-phytoplankton
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-phytoplankton'
  collection: chesroms_ECB_HR_avg-bottom-forecast-phytoplankton
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-phytoplankton'
  first: '2025-05-02'
  last: '2025-10-01'
  lag_days: 429
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: phytoplankton
  source_concept: chesroms_ECB_HR_avg-bottom-forecast
- id: chesroms_ECB_HR_avg-bottom-nowcast-phytoplankton
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-phytoplankton'
  collection: chesroms_ECB_HR_avg-bottom-nowcast-phytoplankton
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-phytoplankton'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: phytoplankton
  source_concept: chesroms_ECB_HR_avg-bottom-nowcast
- id: chesroms_ECB_HR_avg-surface-forecast-phytoplankton
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-phytoplankton'
  collection: chesroms_ECB_HR_avg-surface-forecast-phytoplankton
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-phytoplankton'
  first: '2025-05-02'
  last: '2025-08-28'
  lag_days: 463
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: phytoplankton
  source_concept: chesroms_ECB_HR_avg-surface-forecast
- id: chesroms_ECB_HR_avg-surface-nowcast-phytoplankton
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-phytoplankton'
  collection: chesroms_ECB_HR_avg-surface-nowcast-phytoplankton
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-phytoplankton'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: phytoplankton
  source_concept: chesroms_ECB_HR_avg-surface-nowcast
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Phytoplankton and particulate carbon

PACE OCI phytoplankton carbon and particulate organic carbon; VIMS CBEFS modelled phytoplankton.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 8 layers: 6 archive, 2 keep-up.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C3620139643-OB_CLOUD-carbon_phyto`<br>C3620139643-OB_CLOUD-carbon_phyto | stac | archive | 2025-07-02 → 2026-03-25 | 254 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C3620139643-OB_CLOUD-poc`<br>C3620139643-OB_CLOUD-poc | stac | archive | 2025-07-02 → 2026-03-25 | 254 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C4124887054-OB_CLOUD-carbon_phyto`<br>C4124887054-OB_CLOUD-carbon_phyto | stac | keep-up | 2026-04-01 → 2026-12-03 | 1 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C4124887054-OB_CLOUD-poc`<br>C4124887054-OB_CLOUD-poc | stac | keep-up | 2026-04-01 → 2026-12-03 | 1 | pgSTAC (COG `asset` + `zarr`) — no title |
| `chesroms_ECB_HR_avg-bottom-forecast-phytoplankton`<br>VIMS CBEFS : ECB_HR_avg-bottom-forecast-phytoplankton | stac | archive | 2025-05-02 → 2025-10-01 | 429 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-bottom-nowcast-phytoplankton`<br>VIMS CBEFS : ECB_HR_avg-bottom-nowcast-phytoplankton | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-forecast-phytoplankton`<br>VIMS CBEFS : ECB_HR_avg-surface-forecast-phytoplankton | stac | archive | 2025-05-02 → 2025-08-28 | 463 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-nowcast-phytoplankton`<br>VIMS CBEFS : ECB_HR_avg-surface-nowcast-phytoplankton | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
<!-- /ev:generated -->

## Notes

* CBEFS has **no phytoplankton forecast**, yet SDAP `listDatasets` still returns the four `chesroms_*-phytoplankton` collections.
* PACE POC and phytoplankton carbon follow the same archive/NRT split as chlorophyll: science ends 2026-03-25 and NRT starts 2026-04-01. Units are mg m⁻³.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
