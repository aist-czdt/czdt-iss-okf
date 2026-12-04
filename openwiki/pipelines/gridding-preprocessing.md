---
type: Pipeline
title: Gridding preprocessing pipeline
description: Resamples one or more swath scenes (PACE, SWOT) to a fixed lat/lon grid with optional variable subselection, then runs the localized pipeline.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/preprocess_gridding_pipeline.py
tags: [pipeline, preprocessor, gridding, pace, swot]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-preprocess-gridding.md }
  - { predicate: handles, target: /datasets/pace-swot-gridding.md }
  - { predicate: runs_step, target: /steps/stage.md }
  - { predicate: uses, target: /parameters/variable-subselection.md }
  - { predicate: then_runs, target: /pipelines/localized-pipeline.md }
---

# Gridding preprocessing pipeline

## Flow

1. If `granule_id` given: stage from DAAC; `args.input_url` = local file.
2. Download `zarr_config_url` from S3 → `output/`.
3. `gridding_preprocessor.main(args)` — the whole argparse namespace is passed through. Key args: `--config` (comma list → list), `--output-extent "minlon minlat maxlon maxlat"`, `--grid-resolution` XOR `--grid-size X Y`, `--format netcdf|zarr`, `--zarr-version 2|3`, `--combine sum|mean|median|min|max`, `--pattern`, `--variable-subselections`.
4. If subselections are given, `variables` is **rewritten** to the derived names (`<var>_<dim>_<value>` or `<var>_<dim>_i_<index>`).
5. Localized pipeline on `output/<local_download_path>.nc`.

## Gotchas

* `--output-extent` help text says comma-separated; the parser splits on **spaces**. The Bash runner converts commas to spaces, so pass commas via `_job.json`, spaces on the CLI.
* Expected output filename is coupled to `local_download_path` (`--output` is set from it by the runner). Changing `local_download_path` without understanding this breaks step 5.
* Sample algo YAML still describes `input_s3` as "raw LIS NetCDF" (copy-paste drift).
* PR #20 (2026-08) needed ~15 debug commits to get conda/maap-py right on DPS — see [maap-py uninstalled](../failures/maap-py-uninstalled.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
