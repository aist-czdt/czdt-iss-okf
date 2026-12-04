---
type: Failure Mode
title: enable_concat ignored with default steps
description: With steps=all, get_enabled_steps never includes concat, so enable_concat=true silently does nothing.
tags: [failure, silent, code-read]
signature: "Enabled steps: \\[(?!.*concat).*\\]"
remediation: auto_fix
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/localized_pipeline.py#L121-L140" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /steps/concat.md }
  - { predicate: prevented_by, target: /computations/validate-job-params.md }
---

# enable_concat ignored

Prevent at submission: [validate-job-params](../computations/validate-job-params.md) warns when `enable_concat=true` and `steps` is `all`. Fix: set `steps` explicitly, e.g. `netcdf2zarr,concat,zarr2cog,catalog`. Note that in the localized path concat only receives one store anyway.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
