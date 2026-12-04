---
type: Failure Mode
title: CBEFS slice missing
description: If the CBEFS preprocessor doesn't emit one of s0_1/s0_2/s19_1/s19_2, find_file returns None and subprocess gets None in argv (TypeError → exit 1), after earlier slices were already published.
tags: [failure, cbefs, partial, code-read]
signature: "expected str, bytes or os.PathLike object, not NoneType"
remediation: escalate
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/preprocess_cbefs_pipeline.py#L152-L201" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/cbefs-preprocessing.md }
---

# CBEFS slice missing

Result is a partial publication (e.g. surface collections updated, bottom not). Triage must list which of the four collections got new items before deciding to rerun.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
