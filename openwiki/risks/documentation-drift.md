---
type: Risk
title: Documentation drift
description: README.md, CLAUDE.md and PIPELINE_UPDATES.md describe scripts, exceptions and exit codes that are not in the repository; agents grounded on those docs will hallucinate commands.
tags: [risk, documentation]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: mitigated_by, target: /agents/knowledge-curator.md }
  - { predicate: affects, target: /system/czdt-iss-ingest-job.md }
---

# Documentation drift

| Doc claim | Reality at `0aae10b` |
|---|---|
| `src/pipeline_daac.py`, `src/pipeline_netcdf.py` | do not exist |
| `src/async_job.py`, `JobFailedException`, exit code 5 on job failure | do not exist |
| `.maap/run_pipeline_from_daac.sh` | does not exist |
| `--variables "PRECTOT PRECCON"` (space-separated) | localized splits on commas |
| catalog job algorithm `v0.1.2` (sample YAML) | code submits `v0.1.9` |
| gridding YAML "raw LIS NetCDF" | gridding is for swath data |
| `--output-extent` "comma-separated" | parser expects spaces |
| FTP ingest uploads to S3 | download only |

This is the strongest argument for a curated, verified bundle: raw docs are not safe agent context.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
