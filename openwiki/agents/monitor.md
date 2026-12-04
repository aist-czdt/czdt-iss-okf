---
type: Agent Role
title: Monitor
description: Tracks parent and child catalog jobs, CMSS events and timeouts; detects the silent-failure patterns job status hides.
tags: [agent, observability]
autonomy: full
tools: [maap_get_job, maap_cancel_job, cmss_subscribe, log_fetch]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: uses, target: /services/maap-dps.md }
  - { predicate: uses, target: /services/cmss-logger.md }
  - { predicate: detects, target: /failures/failed-parent-retried-48h.md }
  - { predicate: detects, target: /failures/silent-item-ingest-failure.md }
  - { predicate: hands_off_to, target: /agents/catalog-verifier.md }
  - { predicate: hands_off_to, target: /agents/triage.md }
---

# Monitor

Checks every 2–5 min (poll) or on CMSS event:
* parent terminal + no catalog job with tag within 10 min ⇒ FAILED (catalog submission failure is only a warning in the pipeline).
* parent failed + catalog job running ⇒ cancel catalog job, FAILED.
* catalog job exit 0 ⇒ parse `=== CATALOG JOB SUMMARY ===`; `Failed collections: N>0` ⇒ FAILED; else hand to verifier.
* CBEFS runs ⇒ expect 4 catalog jobs.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
