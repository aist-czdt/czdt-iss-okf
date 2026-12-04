---
type: Agent Role
title: Job runner
description: Deduplicates, submits DPS jobs via maap-py, and writes run records; also submits catalog-only reruns.
tags: [agent, execution]
autonomy: full-after-gates
tools: [maap_submit_job, maap_list_jobs, run_store]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executes, target: /playbooks/submit-ingest-job.md }
  - { predicate: executes, target: /playbooks/rerun-catalog-with-upsert.md }
  - { predicate: uses, target: /services/maap-dps.md }
  - { predicate: hands_off_to, target: /agents/monitor.md }
---

# Job runner

Mostly deterministic tool code. The LLM is not needed for submission; keep this agent as a thin, audited tool wrapper with idempotency keys `sha256(algo_id|version|input|collection_id)`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
