---
type: DPS Algorithm
title: czdt-iss-preprocess-cbefs
description: CBEFS preprocessing algorithm; its runner forwards "$@" instead of parsing _job.json, unlike every other runner.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/sample-algo-configs/czdt-iss-preprocess-cbefs.yml
tags: [algorithm, cbefs]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: runs, target: /pipelines/cbefs-preprocessing.md }
  - { predicate: alternative_to, target: /algorithms/czdt-iss-localized-pipeline.md }
---

# czdt-iss-preprocess-cbefs

Prefer submitting CBEFS through [czdt-iss-localized-pipeline](./czdt-iss-localized-pipeline.md) with a `zarr_config_url` ending `cbefs_cfg.yaml` — that is the path the Dec-2025 commits exercised. The standalone runner uses `conda activate` (others use `source activate` / `conda run`) and forwards raw positional args, which the flag-based parser cannot consume. Plausible breakage; not reproduced.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
