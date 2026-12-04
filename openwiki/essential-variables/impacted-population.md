---
type: Essential Variable
title: Impacted population
description: Population (GPW v4) in LIS-flooded cells, per run.
mmgis_group: Assess / Impacted population
keepup_window_days: 31
tags: [essential-variable, impacted-population]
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
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: 2016_hurricane_matthew-impacted_population
  kind: stac
  role: event
  collection: 2016_hurricane_matthew-impacted_population
  first: '2016-09-05'
  last: '2016-10-19'
  lag_days: 3698
  bbox: [-77.7, 36.41, -75.19, 39.91]
  variable: impacted_population
  source_concept: 2016_hurricane_matthew
- id: 6001ebc1-cf1d-4c29-8df6-04099f63aa16-impacted_population
  kind: stac
  role: workflow-output
  collection: 6001ebc1-cf1d-4c29-8df6-04099f63aa16-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: 6001ebc1-cf1d-4c29-8df6-04099f63aa16
- id: bennett_w_huffman_jpl_nasa_gov-impacted_population
  kind: stac
  role: workflow-output
  collection: bennett_w_huffman_jpl_nasa_gov-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: bennett_w_huffman_jpl_nasa_gov
- id: c96d55b6-2340-41c2-aeb8-b35cd18ee273-impacted_population
  kind: stac
  role: workflow-output
  collection: c96d55b6-2340-41c2-aeb8-b35cd18ee273-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: c96d55b6-2340-41c2-aeb8-b35cd18ee273
- id: daily_flood_prediction-impacted_population
  kind: stac
  role: keep-up
  collection: daily_flood_prediction-impacted_population
  first: '2025-09-16'
  last: '2026-11-03'
  lag_days: 31
  bbox: [-77.7, 36.41, -75.19, 39.91]
  variable: impacted_population
  max_lag_days: 7
  source_concept: daily_flood_prediction
- id: daily_flood_prediction_20250826-impacted_population
  kind: stac
  role: workflow-output
  collection: daily_flood_prediction_20250826-impacted_population
  first: '2025-08-26'
  last: '2025-09-01'
  lag_days: 459
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: impacted_population
  source_concept: daily_flood_prediction_20250826
- id: flood_prediction_2026-10-06-impacted_population
  kind: stac
  role: workflow-output
  collection: flood_prediction_2026-10-06-impacted_population
  first: '2026-10-01'
  last: '2026-10-07'
  lag_days: 58
  bbox: [-77.7, 36.4, -75.19, 39.91]
  variable: impacted_population
  source_concept: flood_prediction_2026-10-06
- id: none-impacted_population
  kind: stac
  role: workflow-output
  collection: none-impacted_population
  first: '2016-10-12'
  last: '2025-09-21'
  lag_days: 439
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: none
- id: sarah_emergency-coastal_gov-impacted_population
  kind: stac
  role: workflow-output
  collection: sarah_emergency-coastal_gov-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: impacted_population
  source_concept: sarah_emergency-coastal_gov
- id: sujen_shah_jpl_nasa_gov-impacted_population
  kind: stac
  role: workflow-output
  collection: sujen_shah_jpl_nasa_gov-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.6, 36.4, -74.5, 43.0]
  variable: impacted_population
  source_concept: sujen_shah_jpl_nasa_gov
- id: tallen_odu_edu-impacted_population
  kind: stac
  role: workflow-output
  collection: tallen_odu_edu-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: tallen_odu_edu
- id: vuong_t_ly_nasa_gov-impacted_population
  kind: stac
  role: workflow-output
  collection: vuong_t_ly_nasa_gov-impacted_population
  first: '2020-01-01'
  last: '2020-01-01'
  lag_days: 2529
  bbox: [-80.59, 36.41, -74.51, 42.99]
  variable: impacted_population
  source_concept: vuong_t_ly_nasa_gov
sources:
- {title: Sources of the maintainer notes, resource: 'evidence:SR-2026-11-05-01'}
---

# Impacted population

Population (GPW v4) in LIS-flooded cells, per run, and the GeoServer impact overlays.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 12 layers: 1 event, 1 keep-up, 10 workflow-output.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `2016_hurricane_matthew-impacted_population`<br>2016_hurricane_matthew-impacted_population | stac | event | 2016-09-05 → 2016-10-19 | 3698 | pgSTAC (COG `asset` + `zarr`) — no title |
| `6001ebc1-cf1d-4c29-8df6-04099f63aa16-impacted_population`<br>6001ebc1-cf1d-4c29-8df6-04099f63aa16-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `bennett_w_huffman_jpl_nasa_gov-impacted_population`<br>bennett_w_huffman_jpl_nasa_gov-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `c96d55b6-2340-41c2-aeb8-b35cd18ee273-impacted_population`<br>c96d55b6-2340-41c2-aeb8-b35cd18ee273-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction-impacted_population`<br>daily_flood_prediction-impacted_population | stac | keep-up | 2025-09-16 → 2026-11-03 | 31 | pgSTAC (COG `asset` + `zarr`) — no title |
| `daily_flood_prediction_20250826-impacted_population`<br>daily_flood_prediction_20250826-impacted_population | stac | workflow-output | 2025-08-26 → 2025-09-01 | 459 | pgSTAC (COG `asset` + `zarr`) — no title |
| `flood_prediction_2026-10-06-impacted_population`<br>flood_prediction_2026-10-06-impacted_population | stac | workflow-output | 2026-10-01 → 2026-10-07 | 58 | pgSTAC (COG `asset` + `zarr`) — no title |
| `none-impacted_population`<br>none-impacted_population | stac | workflow-output | 2016-10-12 → 2025-09-21 | 439 | pgSTAC (COG `asset` + `zarr`) — no title |
| `sarah_emergency-coastal_gov-impacted_population`<br>sarah_emergency-coastal_gov-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `sujen_shah_jpl_nasa_gov-impacted_population`<br>sujen_shah_jpl_nasa_gov-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `tallen_odu_edu-impacted_population`<br>tallen_odu_edu-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
| `vuong_t_ly_nasa_gov-impacted_population`<br>vuong_t_ly_nasa_gov-impacted_population | stac | workflow-output | 2020-01-01 → 2020-01-01 | 2529 | pgSTAC (COG `asset` + `zarr`) — no title |
<!-- /ev:generated -->

## Notes

* LIS flooded fraction × GPW v4. The MMGIS site carries two `impacted_population` nodes, one a 0-1 fraction and one a head count. These collections are **counts**.
* The GeoServer `wms_impacted_*` overlays are the county/tract aggregation (GeoPackage → GeoServer); see [GeoPackage publish](../pipelines/geopackage-publish.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
