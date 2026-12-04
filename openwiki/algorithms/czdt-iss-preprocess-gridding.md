---
type: DPS Algorithm
title: czdt-iss-preprocess-gridding
description: Standalone gridding algorithm (version localized-pipeline) using the gridding runner script.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/sample-algo-configs/czdt-iss-preprocess-gridding.yml
tags: [algorithm, gridding]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: runs, target: /pipelines/gridding-preprocessing.md }
  - { predicate: accepts, target: /parameters/variable-subselection.md }
---

# czdt-iss-preprocess-gridding

Required: `input_s3`, `collection_id`, `s3_bucket`, `role_arn`, `cmss_logger_host`, `mmgis_host`, `titiler_token_secret_name`, `gridding_config_url`.
Note the Python still downloads `zarr_config_url` from S3 unconditionally (`AWSUtils.parse_s3_path(args.zarr_config_url)`) although this config does not declare it — omitting it raises `ValueError` → exit 6. Supply `zarr_config_url` anyway.
Runner validates `grid_resolution` XOR (`grid_size_lon` AND `grid_size_lat`) before Python.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
