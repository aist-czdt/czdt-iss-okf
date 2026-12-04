---
type: DPS Algorithm
title: czdt-iss-catalog-job
description: Catalog job algorithm; code submits version v0.1.9 while the sample config says v0.1.2. 10 GB disk.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/.maap/sample-algo-configs/czdt-iss-catalog-job.yml
tags: [algorithm, catalog]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: runs, target: /pipelines/catalog-job.md }
  - { predicate: submitted_by, target: /pipelines/localized-pipeline.md }
  - { predicate: has_risk, target: /risks/documentation-drift.md }
---

# czdt-iss-catalog-job

Inputs: `parent_job_id`, `mmgis_host`, `titiler_token_secret_name`, `cmss_logger_host`, `collection_id` (required); `maap_host=api.maap-project.org`, `max_wait_time=172800`, `max_backoff=64`, `upsert=false`.
Version actually used in production is whatever `localized_pipeline.submit_catalog_job` hard-codes (`v0.1.9` at `0aae10b`, bumped in PRs #18 v0.1.8→v0.1.9). Changing catalog behaviour requires a new algorithm registration **and** a code change to the pipeline.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
