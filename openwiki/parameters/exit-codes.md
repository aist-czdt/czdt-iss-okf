---
type: Reference Table
title: Exit codes
description: Process exit codes emitted by the ingest scripts and what they mean.
tags: [errors, reference]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /agents/triage.md }
  - { predicate: used_by, target: /playbooks/triage-failed-job.md }
---

# Exit codes

| code | scripts | meaning |
|---|---|---|
| 0 | all | success — **catalog job also returns 0 with failed collections**; localized returns 0 if catalog-job submission failed |
| 1 | all | unexpected exception, or runner pre-check (`_job.json` missing, required param empty) |
| 2 | stage_from_daac / ftp | granule / FTP file not found |
| 3 | stage_from_daac / ftp | download error |
| 4 | stage_from_daac | S3 upload error |
| 5 | stage_from_daac / ftp | local file missing (PIPELINE_UPDATES claims 5 = job failure — not implemented) |
| 6 | pipelines | ValueError: bad argument, unsupported input suffix, missing zarr_config_url |
| 7 | pipelines | RuntimeError: MAAP init failed, conversion failed, no outputs, child pipeline failed |
| 8 | localized / preprocessors | NotImplementedError |

Preprocessor wrappers convert a child `localized_pipeline.py` failure to exit 7, losing the child's code — read the child's stderr in the log.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
