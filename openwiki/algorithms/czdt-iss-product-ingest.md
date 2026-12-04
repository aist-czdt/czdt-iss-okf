---
type: DPS Algorithm
title: czdt-iss-product-ingest
description: Legacy generic pipeline algorithm (version main), runs pipeline_generic.py via run_product_ingest.sh.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/.maap/sample-algo-configs/czdt-iss-product-ingest.yml
tags: [algorithm, legacy]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: deprecated
relations:
  - { predicate: runs, target: /pipelines/generic-pipeline.md }
  - { predicate: superseded_by, target: /algorithms/czdt-iss-localized-pipeline.md }
---

# czdt-iss-product-ingest

Inputs include `on_demand` and `job_queue` (sub-job queue; defaults to the parent's `job_info.job_queue`). Uses the root `environment.yml` build (no transformers checkout, because steps run as separate DPS algorithms).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
