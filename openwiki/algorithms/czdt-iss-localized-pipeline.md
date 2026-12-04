---
type: DPS Algorithm
title: czdt-iss-localized-pipeline
description: Registered MAAP algorithm for the localized pipeline; sample config version localized-pipeline-v0.0.12, 50 GB disk.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/sample-algo-configs/czdt-iss-localized-pipeline.yml
tags: [algorithm, current]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: runs, target: /pipelines/localized-pipeline.md }
  - { predicate: runs, target: /pipelines/gridding-preprocessing.md }
  - { predicate: runs, target: /pipelines/cbefs-preprocessing.md }
  - { predicate: built_by, target: /libraries/czdt-iss-transformers.md }
  - { predicate: accepts, target: /parameters/job-parameters.md }
  - { predicate: governed_by, target: /parameters/routing-rules.md }
---

# czdt-iss-localized-pipeline

* build: `.maap/localized-pipeline/build.sh` — clones `czdt-iss-transformers@master` (shallow), `conda env update -n ingest`, `pip install -e .`, then re-installs `maap-py<5` and `jq`.
* run: `.maap/localized-pipeline/run-localized-pipeline.sh` — reads `_job.json.params`, falls back to `input/*` if no `input_netcdf`, routes script by `zarr_config_url`.
* Required: `s3_bucket`, `role_arn`, `cmss_logger_host`, `mmgis_host`, `titiler_token_secret_name`, `zarr_config_url`. Exactly one of `granule_id` / `input_s3` / `input_netcdf`.
* Declared-but-unused input: `transformers_path` (removed from Python).
* **Unpinned dependency**: transformers `master` at build time ⇒ the same algorithm version can behave differently between builds. Record `git log -1` from the build log in every run record.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
