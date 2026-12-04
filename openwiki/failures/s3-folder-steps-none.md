---
type: Failure Mode
title: S3 folder input crashes localized pipeline
description: input_s3 ending in "/" is detected as s3_folder, get_enabled_steps returns None, and `'stage' in None` raises TypeError (exit 1).
tags: [failure, code-read]
signature: "TypeError: argument of type 'NoneType' is not iterable"
remediation: auto_fix
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/localized_pipeline.py#L554-L561" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/localized-pipeline.md }
  - { predicate: prevented_by, target: /computations/validate-job-params.md }
---

# S3 folder input crashes localized pipeline

Folder inputs are supported only by the gridding pipeline (commit "Add support for s3 folder input"). Fix: route folder inputs to gridding if a gridding config applies; otherwise expand to one job per `.nc` object.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
