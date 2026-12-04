---
type: Playbook
title: Re-run cataloging with upsert
description: Recover when items were produced but bulk insert conflicted or partially failed, by submitting only the catalog job against the original parent.
tags: [playbook, catalog, recovery]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: remediates, target: /failures/bulk-insert-conflict.md }
  - { predicate: remediates, target: /failures/silent-item-ingest-failure.md }
  - { predicate: executed_by, target: /agents/job-runner.md }
  - { predicate: gated_by, target: /computations/verify-stac-publication.md }
---

# Re-run cataloging with upsert

No need to reprocess data: the catalog job only needs the parent's outputs.

1. Confirm parent job status `succeeded` and `catalog.json` exists in its outputs.
2. **Human gate**: upsert replaces existing items.
3. Submit `czdt-iss-catalog-job` (same version the pipeline uses, currently `v0.1.9`) with `parent_job_id=<original>`, `collection_id`, `mmgis_host`, `titiler_token_secret_name`, `cmss_logger_host`, `upsert=true`.
4. After it exits, run [verify-stac-publication](../computations/verify-stac-publication.md) against the same `catalog.json`. Close the run only if `ok=true`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
