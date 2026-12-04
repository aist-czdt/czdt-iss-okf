---
type: DPS Algorithm
title: czdt-iss-preprocess-lis
description: LIS preprocessing algorithm; reads _job.json and runs preprocess_lis_pipeline.py.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/sample-algo-configs/czdt-iss-preprocess-lis.yml
tags: [algorithm, lis]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: runs, target: /pipelines/lis-preprocessing.md }
---

# czdt-iss-preprocess-lis

Required: `input_s3`, `collection_id`, `s3_bucket`, `role_arn`, `cmss_logger_host`, `mmgis_host`, `titiler_token_secret_name`, `zarr_config_url`. Supports coordinate overrides and `concept_id`, `upsert`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
