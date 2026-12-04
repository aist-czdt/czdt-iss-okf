---
type: Essential Variable
title: Sea surface height
description: SWOT KaRIn L2 low-rate sea surface height and its anomaly.
mmgis_group: Nowcast / Sea Surface Height
keepup_window_days: 31
tags: [essential-variable, sea-surface-height]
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
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: C3233942278-POCLOUD-ssh_karin
  kind: stac
  role: keep-up
  collection: C3233942278-POCLOUD-ssh_karin
  first: '2023-03-28'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: ssh_karin
  max_lag_days: 7
  source_concept: C3233942278-POCLOUD
- id: C3233942278-POCLOUD-ssh_karin_2
  kind: stac
  role: keep-up
  collection: C3233942278-POCLOUD-ssh_karin_2
  first: '2023-03-28'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: ssh_karin_2
  max_lag_days: 7
  source_concept: C3233942278-POCLOUD
- id: C3233942278-POCLOUD-ssha_karin
  kind: stac
  role: keep-up
  collection: C3233942278-POCLOUD-ssha_karin
  first: '2023-03-28'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: ssha_karin
  max_lag_days: 7
  source_concept: C3233942278-POCLOUD
- id: C3233942278-POCLOUD-ssha_karin_2
  kind: stac
  role: keep-up
  collection: C3233942278-POCLOUD-ssha_karin_2
  first: '2023-03-28'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: ssha_karin_2
  max_lag_days: 7
  source_concept: C3233942278-POCLOUD
---

# Sea surface height

SWOT KaRIn L2 low-rate sea surface height and its anomaly.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 4 layers: 4 keep-up.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C3233942278-POCLOUD-ssh_karin`<br>C3233942278-POCLOUD-ssh_karin | stac | keep-up | 2023-03-28 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C3233942278-POCLOUD-ssh_karin_2`<br>C3233942278-POCLOUD-ssh_karin_2 | stac | keep-up | 2023-03-28 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C3233942278-POCLOUD-ssha_karin`<br>C3233942278-POCLOUD-ssha_karin | stac | keep-up | 2023-03-28 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C3233942278-POCLOUD-ssha_karin_2`<br>C3233942278-POCLOUD-ssha_karin_2 | stac | keep-up | 2023-03-28 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) — no title |
<!-- /ev:generated -->

## Notes

* SWOT L2 KaRIn is a swath product: it is onboarded by the gridding route (`swot_cfg.yaml`). The collection bbox is global, but the items cover the East Coast box [-82.51, 22.82, -66.73, 45.31]. (live pgSTAC check 2026-11-05; /datasets/pace-swot-gridding.md)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
