---
type: Pipeline
title: Localized pipeline
description: Runs stage/netcdf2zarr/concat/zarr2cog in-process using czdt-iss-transformers, then submits a separate catalog DPS job.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/localized_pipeline.py
tags: [pipeline, current]
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/localized_pipeline.py }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/localized-pipeline/run-localized-pipeline.sh }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
stale_after: 2026-12-14T00:00:00Z
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-localized-pipeline.md }
  - { predicate: runs_step, target: /steps/stage.md }
  - { predicate: runs_step, target: /steps/netcdf2zarr.md }
  - { predicate: runs_step, target: /steps/concat.md }
  - { predicate: runs_step, target: /steps/zarr2cog.md }
  - { predicate: runs_step, target: /steps/catalog.md }
  - { predicate: triggers, target: /pipelines/catalog-job.md }
  - { predicate: routes_to, target: /pipelines/gridding-preprocessing.md }
  - { predicate: routes_to, target: /pipelines/cbefs-preprocessing.md }
  - { predicate: calls, target: /pipelines/geopackage-publish.md }
  - { predicate: governed_by, target: /parameters/routing-rules.md }
  - { predicate: has_failure_mode, target: /failures/enable-concat-ignored.md }
  - { predicate: has_failure_mode, target: /failures/s3-folder-steps-none.md }
---

# Localized pipeline

## Flow

```
_job.json ─jq→ run-localized-pipeline.sh ─(route by zarr_config_url)→ localized_pipeline.py
   input_type = netcdf | daac | s3_netcdf | s3_zarr | s3_gpkg | s3_folder
   daac:       stage → netcdf2zarr → [concat] → zarr2cog → submit catalog job
   netcdf/s3:  netcdf2zarr → [concat] → zarr2cog → submit catalog job
   s3_zarr:    zarr2cog → submit catalog job
   s3_gpkg:    download → GeoServer publish → CMSS product notification
```

Default steps (`--steps all`) from `get_enabled_steps()`:

| input_type | steps |
|---|---|
| daac | stage, netcdf2zarr, zarr2cog, catalog |
| netcdf / s3_netcdf | netcdf2zarr, zarr2cog, catalog |
| s3_zarr | zarr2cog, catalog |
| s3_gpkg | catalog |
| s3_folder | **None → crash** ([failure](../failures/s3-folder-steps-none.md)) |

## Important behaviours

* **Routing happens in Bash, not Python.** The runner switches script by `zarr_config_url` suffix — see [routing rules](../parameters/routing-rules.md).
* **Staging and transforming share one job on purpose.** Staging alone has no value and would cost an extra S3 round trip (team meeting, 2026-11-06, evidence record ER-2026-11-06-01, claim 9).
* **Cataloging is asynchronous.** `submit_catalog_job()` submits `czdt-iss-catalog-job` **version `v0.1.9` on `maap-dps-czdt-worker-8gb` (hard-coded)** with `parent_job_id` = own job id. If submission fails the pipeline still exits 0 with only a warning — the product is produced but never cataloged.
* Job tag of the catalog job = parent `_job.json.tag` or `CMR_subscriber_ingest_<concept_id>` (so CMR subscriber runs group together).
* `--concept-id` overrides `--collection-id` for zarr2cog + catalog.
* Coordinate names `--time-coord/--lat-coord/--lon-coord` default `time/lat/lon`; wrong names are the most common zarr2cog failure for new datasets.
* `--variables` is split on **commas** here (PIPELINE_UPDATES.md shows space-separated — that applies to the generic pipeline).
* Outputs are written to `./output/` (`<base>.zarr`, `*.tif`, `catalog.json`) and harvested by DPS.
* Exit codes: 6 ValueError, 7 RuntimeError, 8 NotImplementedError, 1 other — see [exit codes](../parameters/exit-codes.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer. Check it again after 2026-12-14.
<!-- /review:generated -->
