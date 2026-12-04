---
type: Failure Mode
title: MAAP API connection refused
description: MAAP client initialisation fails with HTTPSConnectionPool(host='api.maap-project.org') … Connection refused, killing the job before any work.
tags: [failure, transient, maap]
signature: "Could not initialize MAAP instance: HTTPSConnectionPool\\(host='api\\.maap-project\\.org'.*(Connection refused|Max retries exceeded)"
remediation: auto_retry
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/debug.txt, title: "catalog-job triage dump, 2025-12-09T22:05Z" }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/commit/0cc6992, title: "Add backoff decorator to MAAP instance initialization" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: caused_by, target: /services/maap-dps.md }
  - { predicate: handled_by, target: /agents/triage.md }
---

# MAAP API connection refused

## Evidence

`debug.txt` (committed triage output) shows `czdt-iss-catalog-job` failing at `MaapUtils.get_maap_instance` with `[Errno 111] Connection refused` on `/api/environment/config`. Same day, commit `0cc6992` added `@backoff.on_exception(backoff.expo, RuntimeError, max_value=64, max_time=172800)` to `get_maap_instance`.

## Current behaviour

Since the fix, init retries for up to 48 h, so the signature should appear only as repeated log lines, not as a job failure — unless the outage exceeds the job `time_limit` (86 400 s), in which case DPS kills the job first.

## Remediation

auto_retry once after the MAAP API health check passes. If the job was killed by time limit, resubmit; if a pipeline job, also confirm no orphan catalog job is waiting.

## Upstream status (3e88ee6)

Commit c500cce adds retries to MAAP API calls and S3 downloads in the pipelines too, not only at client init. 85b8f5f retries STAC API calls; `BackoffUtils.fatal_code` retries HTTP 401, 418, 429, 500, 502, 503 and 504 and network errors with no response; any other status gives up at once. Transient refusals should now self-heal inside the job.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
