---
type: Essential Variable
title: Sea surface temperature
description: Skin/foundation SST from MUR L4 (gap-free) in pgSTAC, and MODIS-Aqua L3 pictures on GIBS.
mmgis_group: Nowcast / Sea Surface Temperature
keepup_window_days: 31
tags: [essential-variable, sea-surface-temperature]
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
- id: C1996881146-POCLOUD-analysed_sst
  kind: stac
  role: archive
  label: Daily MUR SST, Interim near-real-time (nrt) product
  collection: C1996881146-POCLOUD-analysed_sst
  stac_title: Daily MUR SST, Interim near-real-time (nrt) product
  first: '2025-05-02'
  last: '2025-08-25'
  lag_days: 466
  bbox: [-180.0, -89.99, 180.01, 89.99]
  variable: analysed_sst
  source_concept: C1996881146-POCLOUD
- id: C1996881146-POCLOUD-sst_anomaly
  kind: stac
  role: archive
  label: Daily MUR SST, Interim near-real-time (nrt) product
  collection: C1996881146-POCLOUD-sst_anomaly
  stac_title: Daily MUR SST, Interim near-real-time (nrt) product
  first: '2025-05-02'
  last: '2025-08-25'
  lag_days: 466
  bbox: [-180.0, -89.99, 180.01, 89.99]
  variable: sst_anomaly
  source_concept: C1996881146-POCLOUD
- id: C2036880657-POCLOUD-analysed_sst
  kind: stac
  role: keep-up
  label: Daily 0.25-degree MUR SST, Final product
  collection: C2036880657-POCLOUD-analysed_sst
  stac_title: Daily 0.25-degree MUR SST, Final product
  first: '2018-09-01'
  last: '2026-12-02'
  lag_days: 2
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: analysed_sst
  max_lag_days: 7
  source_concept: C2036880657-POCLOUD
- id: C2036880657-POCLOUD-sst_anomaly
  kind: stac
  role: keep-up
  label: Daily 0.25-degree MUR SST, Final product
  collection: C2036880657-POCLOUD-sst_anomaly
  stac_title: Daily 0.25-degree MUR SST, Final product
  first: '2018-09-01'
  last: '2026-12-02'
  lag_days: 2
  bbox: [-180.0, -90.0, 180.0, 90.0]
  variable: sst_anomaly
  max_lag_days: 7
  source_concept: C2036880657-POCLOUD
- id: gibs_MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily
  kind: gibs
  role: picture
  label: Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 4 km, MODIS, Aqua)
  picture: GIBS WMTS MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily
  values:
    short_name: MODIS_AQUA_L3_SST_MID-IR_DAILY_4KM_NIGHTTIME_V2019.0
    concept_id: C2036881975-POCLOUD
    variable: sst4
    route: localized
    grid: 4 km regular lat/lon, global
- id: gibs_MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily
  kind: gibs
  role: picture
  label: Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 9 km, MODIS, Aqua)
  picture: GIBS WMTS MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily
  values:
    short_name: MODIS_AQUA_L3_SST_MID-IR_DAILY_9KM_NIGHTTIME_V2019.0
    concept_id: C2036877856-POCLOUD
    variable: sst4
    route: localized
    grid: 9 km regular lat/lon, global
- id: gibs_MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily
  kind: gibs
  role: picture
  label: Sea Surface Temperature (L3, Night, Daily, Thermal, 4 km, MODIS, Aqua)
  picture: GIBS WMTS MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily
  values:
    short_name: MODIS_AQUA_L3_SST_THERMAL_DAILY_4KM_NIGHTTIME_V2019.0
    concept_id: C2036882003-POCLOUD
    variable: sst
    route: localized
    grid: 4 km regular lat/lon, global
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Sea surface temperature

Skin/foundation SST from MUR L4 (gap-free), ACSPO L3S and Geo-polar blends, and MODIS-Aqua L3 pictures on GIBS.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 7 layers: 2 archive, 2 keep-up, 3 picture.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C1996881146-POCLOUD-analysed_sst`<br>Daily MUR SST, Interim near-real-time (nrt) product | stac | archive | 2025-05-02 → 2025-08-25 | 466 | pgSTAC (COG `asset` + `zarr`) |
| `C1996881146-POCLOUD-sst_anomaly`<br>Daily MUR SST, Interim near-real-time (nrt) product | stac | archive | 2025-05-02 → 2025-08-25 | 466 | pgSTAC (COG `asset` + `zarr`) |
| `C2036880657-POCLOUD-analysed_sst`<br>Daily 0.25-degree MUR SST, Final product | stac | keep-up | 2018-09-01 → 2026-12-02 | 2 | pgSTAC (COG `asset` + `zarr`) |
| `C2036880657-POCLOUD-sst_anomaly`<br>Daily 0.25-degree MUR SST, Final product | stac | keep-up | 2018-09-01 → 2026-12-02 | 2 | pgSTAC (COG `asset` + `zarr`) |
| `gibs_MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily`<br>Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 4 km, MODIS, Aqua) | gibs | picture | static |  | `C2036881975-POCLOUD` `sst4` → localized |
| `gibs_MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily`<br>Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 9 km, MODIS, Aqua) | gibs | picture | static |  | `C2036877856-POCLOUD` `sst4` → localized |
| `gibs_MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily`<br>Sea Surface Temperature (L3, Night, Daily, Thermal, 4 km, MODIS, Aqua) | gibs | picture | static |  | `C2036882003-POCLOUD` `sst` → localized |
<!-- /ev:generated -->

## Notes

* **MUR Final (`C2036880657-POCLOUD-*`) is corrupt on scattered days**, every day since 2026-07-02 among them: the COGs hold Kelvin modulo 256 (0..51, land 0) from Zarrs that held 271..307 K, produced by an image built from unpinned conda-forge packages. Upstream added `.maap/localized-pipeline/verify_cog_roundtrip.py` to the build (3e88ee6); see [COG values wrapped to 8 bits](../failures/cog-values-wrapped-8bit.md). Fix = rebuild, then re-ingest the affected days with `upsert=true`. (czdt-iss-ingest-job@3e88ee6)
* pgSTAC MUR is stored in **K** (subtract 273.15 for °C). The anomaly is a K difference, so it needs no offset.
* **MUR NRT 1 km (`C1996881146-POCLOUD-*`) is an archive in pgSTAC** (2025-05-02 → 2025-08-25). At the source, the product lags 1-2 days.
* GIBS MODIS SST pictures → values from the MODIS-Aqua L3 SST V2019.0 collections in the table (regular 4/9 km grids, localized route). Apply the product's quality flag before publishing a number. **Variable names `sst`/`sst4` are not yet verified against a granule.**

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
