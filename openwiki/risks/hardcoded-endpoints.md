---
type: Risk
title: Hard-coded endpoints and versions
description: Service hosts, buckets, queues and dependent algorithm versions are literals in code, so environment changes require code edits and rebuilds.
tags: [risk, configuration]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /pipelines/generic-pipeline.md }
  - { predicate: affects, target: /pipelines/localized-pipeline.md }
---

# Hard-coded endpoints and versions

| Literal | Where |
|---|---|
| GeoServer host as a raw IP:port over HTTP | `src/pipeline_generic.py:26` |
| `maap-ops-workspace` bucket for concat manifests | `src/pipeline_generic.py` |
| catalog job `v0.1.9`, queue `maap-dps-czdt-worker-8gb` | `src/localized_pipeline.py` `submit_catalog_job` |
| step algorithm versions `master` / `create-stac` / `main` | `src/pipeline_generic.py` |
| CMR host `cmr.earthdata.nasa.gov` | `src/stage_from_daac.py` |
| FTP path `/composite` | `src/stage_from_ftp.py` |
| CBEFS collection prefix and slice suffixes | `src/preprocess_cbefs_pipeline.py` |
| Routing by config filename | `.maap/localized-pipeline/run-localized-pipeline.sh` |

Agents should treat these as facts **of this commit** — the bundle's `stale_after` exists for this reason.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
