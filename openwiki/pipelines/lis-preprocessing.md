---
type: Pipeline
title: LIS preprocessing pipeline
description: Downloads a raw LIS NetCDF from S3, restructures coordinates/variables with the LIS preprocessor, then runs the localized pipeline in a subprocess.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/preprocess_lis_pipeline.py
tags: [pipeline, preprocessor, lis]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-preprocess-lis.md }
  - { predicate: handles, target: /datasets/lis.md }
  - { predicate: uses, target: /libraries/czdt-iss-transformers.md }
  - { predicate: then_runs, target: /pipelines/localized-pipeline.md }
---

# LIS preprocessing pipeline

1. `s3 download input_s3 → input/<file>` (role-assumed S3 client).
2. `czdt_iss_transformers.preprocessors.lis.lis_preprocessor.preprocess_lis_data(in, output/<base>_preprocessed.nc)`.
3. `python localized_pipeline.py --input-netcdf output/<base>_preprocessed.nc <forwarded args>`.

Only reachable through its own algorithm `czdt-iss-preprocess-lis`; the localized runner's filename routing does **not** route LIS (see [routing rules](../parameters/routing-rules.md)).
Arguments forwarded to the child: s3_bucket, role_arn, zarr_config_url, maap_host, mmgis_host, titiler_token_secret_name, cmss_logger_host, job_queue (+ optional collection_id, variables, s3_prefix, local_download_path, unknown args).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
