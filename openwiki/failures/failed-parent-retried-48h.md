---
type: Failure Mode
title: Failed parent job retried for 48 h by catalog job
description: When the parent job ends failed/deleted/revoked, the catalog job keeps polling until max_wait_time instead of exiting, holding a worker slot.
tags: [failure, catalog, code-read]
signature: "Parent job .* ended with status: (failed|deleted|revoked)"
remediation: auto_fix
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/catalog_job.py#L128-L160" }
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/catalog_job.py#L424-L431" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: deprecated
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: detected_by, target: /agents/monitor.md }
---

# Failed parent retried for 48 h

## Mechanism (from code, not reproduced)

`wait_for_parent_completion` raises `ValueError` for failed/deleted/revoked, intending "no retry". But `main()` wraps it again with `backoff.on_exception(backoff.expo, Exception, max_value=max_backoff, max_time=max_wait_time)`. `ValueError` is an `Exception`, so the outer wrapper retries it until 172 800 s — and the job's DPS `time_limit` (86 400 s) likely kills it first, with a misleading timeout.
Unknown statuses also raise `ValueError` while the log says "Will retry".

## Remediation

* Monitor agent: when a parent is terminal-failed and its catalog job is still running after 10 min, cancel the catalog job (`maap.cancelJob`) and mark the run failed with this concept id.
* Code fix (developer): catch only `RuntimeError` in the outer wrapper, or use `giveup=lambda e: isinstance(e, ValueError)`.

## Upstream status (3e88ee6): fixed

PR #23 and commit 8ac5311 add a `ParentJobFailed` exception for failed/revoked/dismissed/offline/deduped, plus `deleted` past a grace period. The poll loop gives up on it (`giveup=lambda e: isinstance(e, ParentJobFailed)`), and `main()` exits 1. A failed parent now fails the catalog job within one poll. The monitor rule above is needed only for algorithm versions older than catalog job v0.2.5. (https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/catalog_job.py)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
