---
type: Essential Variable
title: Soil moisture
description: LIS modelled soil moisture in pgSTAC, and SMAP L3/L4 soil moisture pictures on GIBS.
mmgis_group: Nowcast / Soil moisture
keepup_window_days: 31
tags: [essential-variable, soil-moisture]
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
- {predicate: values_onboarded_by, target: /playbooks/onboard-gibs-values.md}
- {predicate: values_ingested_by, target: /pipelines/ease2-preprocessing.md}
- {predicate: dataset_family, target: /datasets/smap-nisar-ease2.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: 2016_hurricane_matthew-SoilMoist_tavg_0
  kind: stac
  role: event
  label: LIS land surface model output
  collection: 2016_hurricane_matthew-SoilMoist_tavg_0
  stac_title: LIS land surface model output
  first: '2016-09-01'
  last: '2016-10-15'
  lag_days: 3702
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SoilMoist_tavg_0
  source_concept: 2016_hurricane_matthew
- id: daily_flood_prediction-SoilMoist_tavg_0
  kind: stac
  role: keep-up
  label: LIS land surface model output
  collection: daily_flood_prediction-SoilMoist_tavg_0
  stac_title: LIS land surface model output
  first: '2016-09-01'
  last: '2026-11-30'
  lag_days: 4
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SoilMoist_tavg_0
  max_lag_days: 7
  source_concept: daily_flood_prediction
- id: flood_prediction_2026-10-06-SoilMoist_tavg_0
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: flood_prediction_2026-10-06-SoilMoist_tavg_0
  stac_title: LIS land surface model output
  first: '2026-10-01'
  last: '2026-10-02'
  lag_days: 63
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SoilMoist_tavg_0
  source_concept: flood_prediction_2026-10-06
- id: gibs_SMAP_L3_Passive_Enhanced_Day_Soil_Moisture
  kind: gibs
  role: picture
  label: Soil Moisture (L3, Enhanced, 6 AM pass, 9 km, SMAP radiometer)
  picture: GIBS WMTS SMAP_L3_Passive_Enhanced_Day_Soil_Moisture
  values:
    short_name: SPL3SMP_E v006
    concept_id: C2938664763-NSIDC_CPRD
    variable: Soil_Moisture_Retrieval_Data_AM/soil_moisture
    route: ease2
    grid: 9 km EASE-2 global (M09 1624x3856), HDF5, daily, AM/PM groups
    gap: EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md).
- id: gibs_SMAP_L4_Analyzed_Root_Zone_Soil_Moisture
  kind: gibs
  role: picture
  label: Root Zone Soil Moisture (L4, 0-100 cm, 9 km, SMAP/GMAO analysis)
  picture: GIBS WMTS SMAP_L4_Analyzed_Root_Zone_Soil_Moisture
  values:
    short_name: SPL4SMGP v008
    concept_id: C3480440870-NSIDC_CPRD
    variable: Geophysical_Data/sm_rootzone
    route: ease2
    grid: 9 km EASE-2 global (M09 1624x3856), HDF5, 3-hourly
    gap: EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md).
- id: gibs_SMAP_L4_Analyzed_Surface_Soil_Moisture
  kind: gibs
  role: picture
  label: Surface Soil Moisture (L4, 0-5 cm, 9 km, SMAP/GMAO analysis)
  picture: GIBS WMTS SMAP_L4_Analyzed_Surface_Soil_Moisture
  values:
    short_name: SPL4SMGP v008
    concept_id: C3480440870-NSIDC_CPRD
    variable: Geophysical_Data/sm_surface
    route: ease2
    grid: 9 km EASE-2 global (M09 1624x3856), HDF5, 3-hourly
    gap: EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md).
- id: none-SoilMoist_tavg_0
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: none-SoilMoist_tavg_0
  stac_title: LIS land surface model output
  first: '2025-09-15'
  last: '2025-09-16'
  lag_days: 444
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SoilMoist_tavg_0
  source_concept: none
- id: what_now-SoilMoist_tavg_0
  kind: stac
  role: workflow-output
  label: LIS land surface model output
  collection: what_now-SoilMoist_tavg_0
  stac_title: LIS land surface model output
  first: '2025-09-03'
  last: '2025-09-09'
  lag_days: 451
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: SoilMoist_tavg_0
  source_concept: what_now
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Soil moisture

SMAP L2/L3/L4, SMAP/Sentinel-1 and NISAR soil moisture, and LIS modelled soil moisture.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 8 layers: 1 event, 1 keep-up, 3 picture, 3 workflow-output.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `2016_hurricane_matthew-SoilMoist_tavg_0`<br>LIS land surface model output | stac | event | 2016-09-01 → 2016-10-15 | 3702 | pgSTAC (COG `asset` + `zarr`) |
| `daily_flood_prediction-SoilMoist_tavg_0`<br>LIS land surface model output | stac | keep-up | 2016-09-01 → 2026-11-30 | 4 | pgSTAC (COG `asset` + `zarr`) |
| `flood_prediction_2026-10-06-SoilMoist_tavg_0`<br>LIS land surface model output | stac | workflow-output | 2026-10-01 → 2026-10-02 | 63 | pgSTAC (COG `asset` + `zarr`) |
| `gibs_SMAP_L3_Passive_Enhanced_Day_Soil_Moisture`<br>Soil Moisture (L3, Enhanced, 6 AM pass, 9 km, SMAP radiometer) | gibs | picture | static |  | `C2938664763-NSIDC_CPRD` `Soil_Moisture_Retrieval_Data_AM/soil_moisture` → ease2 |
| `gibs_SMAP_L4_Analyzed_Root_Zone_Soil_Moisture`<br>Root Zone Soil Moisture (L4, 0-100 cm, 9 km, SMAP/GMAO analysis) | gibs | picture | static |  | `C3480440870-NSIDC_CPRD` `Geophysical_Data/sm_rootzone` → ease2 |
| `gibs_SMAP_L4_Analyzed_Surface_Soil_Moisture`<br>Surface Soil Moisture (L4, 0-5 cm, 9 km, SMAP/GMAO analysis) | gibs | picture | static |  | `C3480440870-NSIDC_CPRD` `Geophysical_Data/sm_surface` → ease2 |
| `none-SoilMoist_tavg_0`<br>LIS land surface model output | stac | workflow-output | 2025-09-15 → 2025-09-16 | 444 | pgSTAC (COG `asset` + `zarr`) |
| `what_now-SoilMoist_tavg_0`<br>LIS land surface model output | stac | workflow-output | 2025-09-03 → 2025-09-09 | 451 | pgSTAC (COG `asset` + `zarr`) |
<!-- /ev:generated -->

## Notes

* The GIBS SMAP pictures have no pgSTAC copy, so SDAP and `zarr_series` cannot see their values.
* **EASE-2 route: proposed, not deployed.** SMAP L2/L3/L4, SMAP/Sentinel-1 and NISAR are HDF5 on EASE-2 grids, which netcdf2zarr cannot read directly because it expects 1-D lat/lon. The [EASE-2 preprocessor](../pipelines/ease2-preprocessing.md) converts them to CF lat/lon NetCDF; its maths and readers have been prototyped. Until `czdt-iss-preprocess-ease2` is registered on DPS, an agent escalates to developers at step 1 of the playbook instead of submitting anything.
* SMAP L2/L3 "9 km" is a posting; the radiometer resolves ~36 km. SMAP/Sentinel-1 is the only 1 km SMAP product. NISAR L3 is provisional/beta.
* LIS `SoilMoist_tavg_0` is the model's top layer over the LIS domain.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
