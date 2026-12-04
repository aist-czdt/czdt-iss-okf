---
type: Failure Mode
title: Failed DPS step not detected by generic pipeline
description: pipeline_generic.wait_for_completion returns normally for any status other than deleted/accepted/running, so a failed step is treated as complete and the next step fails later with a misleading "no files found".
tags: [failure, legacy, code-read]
signature: "No (NetCDF|Zarr) files found (in staging job output|for COG conversion)"
remediation: escalate
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/pipeline_generic.py#L41-L47" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/generic-pipeline.md }
---

# Failed DPS step not detected

Also: `deleted` is retried (treated as in-progress) for up to 48 h. PIPELINE_UPDATES.md documents a `JobFailedException` that would fix this; it is not in the repo. Triage should look up the *previous* sub-job's status when this signature appears.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
