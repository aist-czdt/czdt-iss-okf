---
type: Playbook
title: Choose the pipeline
description: Decide algorithm, script and steps for an ingest request.
tags: [playbook, routing]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executed_by, target: /agents/intake.md }
  - { predicate: gated_by, target: /computations/select-algorithm.md }
  - { predicate: reads, target: /parameters/routing-rules.md }
  - { predicate: reads, target: /datasets/index.md }
---

# Choose the pipeline

1. **Identify the dataset family** from collection concept id / short name / S3 path. Look it up in [datasets](../datasets/index.md). Unknown ⇒ go to [onboard](./onboard-new-dataset.md).
2. **Pick the algorithm**:
   * LIS → `czdt-iss-preprocess-lis`
   * CBEFS → `czdt-iss-localized-pipeline` with `zarr_config_url=…/cbefs_cfg.yaml`
   * PACE/SWOT swath → `czdt-iss-localized-pipeline` with `pace_cfg.yaml`/`swot_cfg.yaml` + `gridding_config_url`
   * Regular-grid NetCDF / Zarr / GeoPackage → `czdt-iss-localized-pipeline`
   * Never: `czdt-ftp-ingest` (incomplete), `czdt-iss-product-ingest` (deprecated) unless a human asks.
3. **Run** [select-algorithm](../computations/select-algorithm.md) with the draft params; the receipt must agree with step 2. Disagreement ⇒ stop and escalate (the bundle or the request is wrong).
4. If variables are multi-dimensional, add `variable_subselections` ([grammar](../parameters/variable-subselection.md)).
5. If you need concat, set **both** `enable_concat=true` and `steps=...,concat,...`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
