---
type: Pipeline
title: CBEFS preprocessing pipeline
description: Regrids Chesapeake Bay Environmental Forecast System output to WGS84, splits it into surface/bottom × nowcast/forecast files, and runs the localized pipeline four times with fixed collection ids.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/preprocess_cbefs_pipeline.py
tags: [pipeline, preprocessor, cbefs]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-preprocess-cbefs.md }
  - { predicate: handles, target: /datasets/cbefs-chesroms.md }
  - { predicate: then_runs, target: /pipelines/localized-pipeline.md }
  - { predicate: has_failure_mode, target: /failures/cbefs-missing-slice.md }
---

# CBEFS preprocessing pipeline

1. Download `zarr_config_url` from S3 to `output/` and point `args.zarr_config_url` at the local copy.
2. `cbefs_preprocessor.main(url=input_s3, resolution=0.005, variables=[...])` → several `output/*.nc`.
3. Run the localized pipeline once per slice, **overwriting `collection_id`**:

| file suffix | collection id |
|---|---|
| `s0_1.nc` | `chesroms_ECB_HR_avg-surface-nowcast` |
| `s0_2.nc` | `chesroms_ECB_HR_avg-surface-forecast` |
| `s19_1.nc` | `chesroms_ECB_HR_avg-bottom-nowcast` |
| `s19_2.nc` | `chesroms_ECB_HR_avg-bottom-forecast` |

The user-supplied `collection_id` is ignored. Each child submits its own [catalog job](./catalog-job.md) — so one CBEFS run yields 4 catalog jobs, all pointing at the *same* parent job id and therefore the same `catalog.json` (the last one written wins). Agents verifying a CBEFS run must check all four collections.

In production this runs via the localized algorithm when `zarr_config_url` ends with `cbefs_cfg.yaml`. The standalone runner `run-cbefs-preprocessing.sh` forwards `$@` instead of reading `_job.json`, so the standalone algorithm is likely non-functional under DPS positional inputs (plausible, not reproduced).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
