---
type: Essential Variable
title: Chlorophyll-a
description: 'Chlorophyll-a concentration: PACE OCI in pgSTAC, and MODIS-Aqua/Terra and PACE OCI pictures on GIBS.'
mmgis_group: Nowcast / Chlorophyll
keepup_window_days: 31
tags: [essential-variable, chlorophyll]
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
- {predicate: values_onboarded_by, target: /playbooks/onboard-gibs-values.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: C3620139643-OB_CLOUD-chlor_a
  kind: stac
  role: archive
  collection: C3620139643-OB_CLOUD-chlor_a
  first: '2025-07-02'
  last: '2026-03-25'
  lag_days: 254
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: chlor_a
  source_concept: C3620139643-OB_CLOUD
- id: C4124887054-OB_CLOUD-chlor_a
  kind: stac
  role: keep-up
  collection: C4124887054-OB_CLOUD-chlor_a
  first: '2026-04-01'
  last: '2026-12-03'
  lag_days: 1
  bbox: [-80.59, 36.41, -74.5, 43.01]
  variable: chlor_a
  max_lag_days: 7
  source_concept: C4124887054-OB_CLOUD
- id: gibs_MODIS_Aqua_L2_Chlorophyll_A
  kind: gibs
  role: picture
  label: Chlorophyll A (L2, MODIS, Aqua)
  picture: GIBS WMTS MODIS_Aqua_L2_Chlorophyll_A
  values:
    short_name: MODISA_L3m_CHL (science) / MODISA_L3m_CHL_NRT
    concept_id: C3380709133-OB_CLOUD
    nrt_concept_id: C3380709124-OB_CLOUD
    variable: chlor_a
    route: localized
    grid: 4 km / 9 km mapped L3m
    note: GIBS draws the L2 swaths; the L3m mapped product is the regular-grid equivalent. Ingesting the L2 itself would need
      the gridding route.
- id: gibs_MODIS_Terra_L2_Chlorophyll_A
  kind: gibs
  role: picture
  label: Chlorophyll A (L2, MODIS, Terra)
  picture: GIBS WMTS MODIS_Terra_L2_Chlorophyll_A
  values:
    short_name: MODIST_L3m_CHL
    concept_id: C3384237428-OB_CLOUD
    variable: chlor_a
    route: localized
    grid: 4 km / 9 km mapped L3m
    note: Terra's own L3m.
- id: gibs_OCI_PACE_Chlorophyll_a
  kind: gibs
  role: picture
  label: Chlorophyll a (OCI, PACE)
  picture: GIBS WMTS OCI_PACE_Chlorophyll_a
  values:
    short_name: PACE_OCI_L3M_CHL (BGC suite)
    concept_id: C4184125847-OB_CLOUD
    nrt_concept_id: C4184125829-OB_CLOUD
    variable: chlor_a
    route: localized
    grid: 4 km / 0.1° mapped L3m
    note: pgSTAC already holds PACE L2 NRT chlor_a over the Chesapeake box (C4124887054-OB_CLOUD-chlor_a, gridding route).
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Chlorophyll-a

Chlorophyll-a concentration from PACE OCI, MODIS-Aqua/Terra and NOAA VIIRS/OLCI DINEOF gap-filled grids.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 5 layers: 1 archive, 1 keep-up, 3 picture.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C3620139643-OB_CLOUD-chlor_a`<br>C3620139643-OB_CLOUD-chlor_a | stac | archive | 2025-07-02 → 2026-03-25 | 254 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C4124887054-OB_CLOUD-chlor_a`<br>C4124887054-OB_CLOUD-chlor_a | stac | keep-up | 2026-04-01 → 2026-12-03 | 1 | pgSTAC (COG `asset` + `zarr`) — no title |
| `gibs_MODIS_Aqua_L2_Chlorophyll_A`<br>Chlorophyll A (L2, MODIS, Aqua) | gibs | picture | static |  | `C3380709133-OB_CLOUD` `chlor_a` → localized |
| `gibs_MODIS_Terra_L2_Chlorophyll_A`<br>Chlorophyll A (L2, MODIS, Terra) | gibs | picture | static |  | `C3384237428-OB_CLOUD` `chlor_a` → localized |
| `gibs_OCI_PACE_Chlorophyll_a`<br>Chlorophyll a (OCI, PACE) | gibs | picture | static |  | `C4184125847-OB_CLOUD` `chlor_a` → localized |
<!-- /ev:generated -->

## Notes

* PACE OCI chlor_a comes in two pgSTAC collections. The science archive `C3620139643-OB_CLOUD-*` ends 2026-03-25. The NRT `C4124887054-OB_CLOUD-*` starts 2026-04-01. Both are mg m⁻³, checked on items from 2026-10-23.
* `C3620139643-OB_CLOUD-*` has a **global collection bbox, but its items cover only the Chesapeake box** [-80.59, 36.41, -74.5, 43.01]. (live pgSTAC check 2026-11-05)
* GIBS MODIS layers draw **L2 swaths**. The value source listed is the L3m mapped product, a different product level on a 4/9 km grid.
* Cloudy coastal boxes: the 2026-09-22 daily frame over the Chesapeake was 0% valid for both MODIS and PACE. Use the 8-day composite. MODIS is the only sensor with a recent 8-day composite: PACE NRT has none, and PACE science lags ~8 weeks.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
