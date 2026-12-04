---
type: Pipeline
title: Generic (DPS-chained) pipeline
description: Legacy orchestrator that submits one DPS job per step and waits on each; also the original GeoPackage→GeoServer path.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/pipeline_generic.py
tags: [pipeline, legacy]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: deprecated
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-product-ingest.md }
  - { predicate: submits, target: /algorithms/czdt-iss-ingest.md }
  - { predicate: submits, target: /algorithms/transformer-dps-algorithms.md }
  - { predicate: superseded_by, target: /pipelines/localized-pipeline.md }
  - { predicate: calls, target: /pipelines/geopackage-publish.md }
  - { predicate: has_failure_mode, target: /failures/failed-dps-status-not-detected.md }
  - { predicate: has_risk, target: /risks/hardcoded-endpoints.md }
---

# Generic (DPS-chained) pipeline

## Flow

```
daac:      submit czdt-iss-ingest(stage) → CZDT_NETCDF_TO_ZARR → [CZDT_ZARR_CONCAT] → CZDT_ZARR_TO_COG(xN) → catalog in-process
s3_netcdf: CZDT_NETCDF_TO_ZARR → [CZDT_ZARR_CONCAT] → CZDT_ZARR_TO_COG → catalog
s3_zarr:   CZDT_ZARR_TO_COG → catalog
s3_gpkg:   GeoServer publish (hard-coded host)
```

Algorithm versions pinned in code: stage `czdt-iss-ingest:main`, `CZDT_NETCDF_TO_ZARR:master`, `CZDT_ZARR_CONCAT:master`, `CZDT_ZARR_TO_COG:create-stac`.

## Behaviours worth knowing

* Polling: `wait_for_completion` backs off (expo, ≤64 s, up to 48 h) only while status ∈ {deleted, accepted, running}. **Any other status (incl. `failed`) is treated as done** — see [failure](../failures/failed-dps-status-not-detected.md).
* Concat writes a manifest to `s3://maap-ops-workspace/<username>/zarr_concat_manifests/<job>.json`, `duration=P5D`.
* Zarr→COG uses fixed dims `time/lat/lon` (no override flags here).
* Cataloging is synchronous (same logic later extracted into [catalog job](./catalog-job.md)).
* `JobFailedException` / exit code 5 described in PIPELINE_UPDATES.md are **not in the code** ([drift](../risks/documentation-drift.md)).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
