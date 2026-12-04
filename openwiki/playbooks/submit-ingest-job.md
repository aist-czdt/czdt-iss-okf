---
type: Playbook
title: Submit an ingest job
description: Validate parameters, submit to MAAP DPS, and create a run record linking parent and catalog jobs.
tags: [playbook, submission]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executed_by, target: /agents/job-runner.md }
  - { predicate: gated_by, target: /computations/validate-job-params.md }
  - { predicate: follows, target: /playbooks/choose-pipeline.md }
  - { predicate: precedes, target: /playbooks/triage-failed-job.md }
  - { predicate: uses_skill, target: /references/skills/submit-dps-job.md }
---

# Submit an ingest job

1. Receive the plan from [choose pipeline](./choose-pipeline.md).
2. Run [validate-job-params](../computations/validate-job-params.md). `valid=false` ⇒ return errors to the config author; do not submit. Warnings ⇒ attach to run record.
3. **Human gate** if any: target collection does not exist in the STAC API; `upsert=true`; new `zarr_config_url`.
4. Dedup: query DPS for a job with same `algo_id`+`granule_id|input_s3`+`collection_id` in accepted/running/succeeded within 7 days. Skip if found (the pipelines have no idempotency of their own; GeoPackage runs create a new datastore every time).
5. Submit via maap-py (`submitJob(identifier=<tag>, algo_id, version, queue="maap-dps-czdt-worker-8gb", **params)`). Tag convention: `CMR_subscriber_ingest_<concept_id>` so the catalog job inherits it.
6. Write run record: `{run_id, parent_job_id, algo_id, version, params (secrets by name only), receipts:[validate, select], submitted_at}`.
7. Hand off to [monitor](../agents/monitor.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
