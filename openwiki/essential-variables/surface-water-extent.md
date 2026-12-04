---
type: Essential Variable
title: Surface water extent and flood depth
description: 'Observed inundation: OPERA DSWx (HLS, Sentinel-1) and VIIRS 3D flood depth.'
mmgis_group: Nowcast / Flooding
keepup_window_days: 31
tags: [essential-variable, surface-water-extent]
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
- {predicate: values_onboarded_by, target: /playbooks/onboard-gibs-values.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: C2617126679-POCLOUD-WTR
  kind: stac
  role: keep-up
  collection: C2617126679-POCLOUD-WTR
  first: '2020-06-11'
  last: '2026-12-01'
  lag_days: 3
  bbox: [-77.38, 34.62, -75.39, 39.52]
  variable: WTR
  max_lag_days: 7
  source_concept: C2617126679-POCLOUD
- id: C2949811996-POCLOUD-WTR
  kind: stac
  role: keep-up
  collection: C2949811996-POCLOUD-WTR
  first: '2026-11-17'
  last: '2026-12-02'
  lag_days: 2
  bbox: [-82.55, 22.8, -66.7, 45.35]
  variable: WTR
  max_lag_days: 7
  source_concept: C2949811996-POCLOUD
- id: gibs_OPERA_L3_Dynamic_Surface_Water_Extent_HLS
  kind: gibs
  role: picture
  label: Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-HLS)
  picture: GIBS WMTS OPERA_L3_Dynamic_Surface_Water_Extent-HLS
  values:
    short_name: OPERA_L3_DSWX-HLS_V1
    concept_id: C2617126679-POCLOUD
    variable: WTR (band 1, classes)
    route: localized
    grid: 30 m UTM MGRS tiles, GeoTIFF/COG
    note: 'Onboarded: pgSTAC collection C2617126679-POCLOUD-WTR. GeoTIFF granules go through the localized pipeline''s cog2zarr
      step (czdt-iss-ingest-job README, main, 2026-12).'
- id: gibs_OPERA_L3_Dynamic_Surface_Water_Extent_Sentinel_1
  kind: gibs
  role: picture
  label: Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-S1)
  picture: GIBS WMTS OPERA_L3_Dynamic_Surface_Water_Extent-Sentinel-1
  values:
    short_name: OPERA_L3_DSWX-S1_V1
    concept_id: C2949811996-POCLOUD
    variable: WTR (band 1, classes)
    route: localized
    grid: 30 m UTM MGRS tiles, GeoTIFF/COG
    note: 'Onboarded: pgSTAC collection C2949811996-POCLOUD-WTR. Same route as DSWx-HLS.'
- id: re_VIIRS_3Dflood
  kind: tiles
  role: picture
  label: Flood water depth (VIIRS 3D flood, experimental, ~1 km display)
  picture: GIBS WMTS VIIRS-3Dflood
  values:
    short_name: null
    concept_id: null
    variable: flood depth
    route: no-route
    grid: ~1 km display tiles (SSEC RealEarth)
    gap: no public float product in CMR; values come only from RealEarth's probe. Ask SSEC/NOAA for the source granules before
      planning an ingest.
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Surface water extent and flood depth

Observed inundation: OPERA DSWx (HLS, Sentinel-1) and VIIRS 3D flood depth.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 5 layers: 2 keep-up, 3 picture.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C2617126679-POCLOUD-WTR`<br>C2617126679-POCLOUD-WTR | stac | keep-up | 2020-06-11 → 2026-12-01 | 3 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C2949811996-POCLOUD-WTR`<br>C2949811996-POCLOUD-WTR | stac | keep-up | 2026-11-17 → 2026-12-02 | 2 | pgSTAC (COG `asset` + `zarr`) — no title |
| `gibs_OPERA_L3_Dynamic_Surface_Water_Extent_HLS`<br>Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-HLS) | gibs | picture | static |  | `C2617126679-POCLOUD` `WTR (band 1, classes)` → localized |
| `gibs_OPERA_L3_Dynamic_Surface_Water_Extent_Sentinel_1`<br>Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-S1) | gibs | picture | static |  | `C2949811996-POCLOUD` `WTR (band 1, classes)` → localized |
| `re_VIIRS_3Dflood`<br>Flood water depth (VIIRS 3D flood, experimental, ~1 km display) | tiles | picture | static |  | none (no-route) |
<!-- /ev:generated -->

## Notes

* DSWx is **categorical** (water classes). GIBS publishes an exact rgb→class LUT, so the class can be read from the pixel colour without a float source.
* DSWx granules are 30 m UTM COGs on MGRS tiles. The localized pipeline now converts GeoTIFF granules with `cog2zarr`, and both DSWx products are in pgSTAC as `*-WTR` collections (catalog check 2026-12-04). Large volume; subset to the AOI.
* VIIRS 3D flood depth is RealEarth tiles. The probe's units are assumed to be decimetres. Experimental.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
