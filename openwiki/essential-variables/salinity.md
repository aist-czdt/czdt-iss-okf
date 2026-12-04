---
type: Essential Variable
title: Salinity
description: VIMS CBEFS modelled estuary salinity in pgSTAC, and SMAP sea surface salinity (JPL CAP, RSS) pictures on GIBS.
mmgis_group: Nowcast / Salinity
keepup_window_days: 31
tags: [essential-variable, salinity]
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
- {predicate: values_onboarded_by, target: /playbooks/onboard-gibs-values.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: chesroms_ECB_HR_avg-bottom-forecast-salt
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-salt'
  collection: chesroms_ECB_HR_avg-bottom-forecast-salt
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-forecast-salt'
  first: '2025-05-02'
  last: '2025-10-01'
  lag_days: 429
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: salt
  source_concept: chesroms_ECB_HR_avg-bottom-forecast
- id: chesroms_ECB_HR_avg-bottom-nowcast-salt
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-salt'
  collection: chesroms_ECB_HR_avg-bottom-nowcast-salt
  stac_title: 'VIMS CBEFS : ECB_HR_avg-bottom-nowcast-salt'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: salt
  source_concept: chesroms_ECB_HR_avg-bottom-nowcast
- id: chesroms_ECB_HR_avg-surface-forecast-salt
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-salt'
  collection: chesroms_ECB_HR_avg-surface-forecast-salt
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-forecast-salt'
  first: '2025-05-02'
  last: '2025-08-28'
  lag_days: 463
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: salt
  source_concept: chesroms_ECB_HR_avg-surface-forecast
- id: chesroms_ECB_HR_avg-surface-nowcast-salt
  kind: stac
  role: archive
  label: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-salt'
  collection: chesroms_ECB_HR_avg-surface-nowcast-salt
  stac_title: 'VIMS CBEFS : ECB_HR_avg-surface-nowcast-salt'
  first: '2025-05-01'
  last: '2025-08-27'
  lag_days: 464
  bbox: [-77.37, 36.55, -75.03, 39.61]
  variable: salt
  source_concept: chesroms_ECB_HR_avg-surface-nowcast
- id: gibs_SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean
  kind: gibs
  role: picture
  label: Sea Surface Salinity (L3, CAP, 8-Day Running Mean, Radiometer, SMAP)
  picture: GIBS WMTS SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean
  values:
    short_name: SMAP_JPL_L3_SSS_CAP_8DAY-RUNNINGMEAN_V5
    concept_id: C2208422957-POCLOUD
    variable: smap_sss
    route: localized
    grid: 0.25° regular lat/lon, global
    note: GIBS's CAP layers are JPL CAP, a different algorithm from the RSS product. Confirm which one is wanted before onboarding.
- id: gibs_SMAP_L3_Sea_Surface_Salinity_CAP_Monthly
  kind: gibs
  role: picture
  label: Sea Surface Salinity (L3, CAP, Monthly, Radiometer, SMAP)
  picture: GIBS WMTS SMAP_L3_Sea_Surface_Salinity_CAP_Monthly
  values:
    short_name: SMAP_JPL_L3_SSS_CAP_MONTHLY_V5
    concept_id: C2208423975-POCLOUD
    variable: smap_sss
    route: localized
    grid: 0.25° regular lat/lon, global
- id: gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean
  kind: gibs
  role: picture
  label: SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean
  picture: GIBS WMTS SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean
  values:
    short_name: SMAP_RSS_L3_SSS_SMI_8DAY-RUNNINGMEAN_V6
    concept_id: C2832227567-POCLOUD
    variable: sss_smap
    route: localized
    grid: 0.25° regular lat/lon, global
- id: gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly
  kind: gibs
  role: picture
  label: Sea Surface Salinity (L3, REMSS, Monthly, Radiometer, SMAP)
  picture: GIBS WMTS SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly
  values:
    short_name: SMAP_RSS_L3_SSS_SMI_MONTHLY_V6
    concept_id: C2832226365-POCLOUD
    variable: sss_smap
    route: localized
    grid: 0.25° regular lat/lon, global
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Salinity

Sea surface salinity from SMAP (JPL CAP, RSS) and VIMS CBEFS modelled estuary salinity.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 8 layers: 4 archive, 4 picture.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `chesroms_ECB_HR_avg-bottom-forecast-salt`<br>VIMS CBEFS : ECB_HR_avg-bottom-forecast-salt | stac | archive | 2025-05-02 → 2025-10-01 | 429 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-bottom-nowcast-salt`<br>VIMS CBEFS : ECB_HR_avg-bottom-nowcast-salt | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-forecast-salt`<br>VIMS CBEFS : ECB_HR_avg-surface-forecast-salt | stac | archive | 2025-05-02 → 2025-08-28 | 463 | pgSTAC (COG `asset` + `zarr`) |
| `chesroms_ECB_HR_avg-surface-nowcast-salt`<br>VIMS CBEFS : ECB_HR_avg-surface-nowcast-salt | stac | archive | 2025-05-01 → 2025-08-27 | 464 | pgSTAC (COG `asset` + `zarr`) |
| `gibs_SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean`<br>Sea Surface Salinity (L3, CAP, 8-Day Running Mean, Radiometer, SMAP) | gibs | picture | static |  | `C2208422957-POCLOUD` `smap_sss` → localized |
| `gibs_SMAP_L3_Sea_Surface_Salinity_CAP_Monthly`<br>Sea Surface Salinity (L3, CAP, Monthly, Radiometer, SMAP) | gibs | picture | static |  | `C2208423975-POCLOUD` `smap_sss` → localized |
| `gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean`<br>SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean | gibs | picture | static |  | `C2832227567-POCLOUD` `sss_smap` → localized |
| `gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly`<br>Sea Surface Salinity (L3, REMSS, Monthly, Radiometer, SMAP) | gibs | picture | static |  | `C2832226365-POCLOUD` `sss_smap` → localized |
<!-- /ev:generated -->

## Notes

* **SMAP is nodata inside Chesapeake Bay.** L-band retrievals fail within ~40 km of the coast. Measured coverage over the Chesapeake shelf was 61% for the 8-day product and 37% for the monthly. For salinity inside the Bay use the CBEFS `-salt` collections (436 m model).
* The 8-day running mean shares ~7/8 of its input with the previous day, so day-to-day changes are not independent samples.
* **CAP ≠ RSS.** GIBS's "CAP" layers are JPL CAP V5; RSS V6 is a different algorithm. Confirm which one a number should come from before onboarding. (CMR lookup 2026-11-05)
* **CBEFS salt in pgSTAC stops in 2025**: nowcast on 2025-08-27, bottom forecast on 2025-10-01. The MMGIS site tree lists `chesroms_ECB_HR_avg-{salt,oxygen,temp}` nodes that are not in this pgSTAC. Ask the ISS team where current CBEFS lands before treating it as keep-up. (live pgSTAC check 2026-11-05)
* Latency: RSS 8-day is about 2 weeks; monthly is months.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
