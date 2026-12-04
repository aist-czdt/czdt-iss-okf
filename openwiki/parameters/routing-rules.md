---
type: Decision Rule
title: Routing rules
description: How input parameters decide input_type and which Python script actually runs.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/localized-pipeline/run-localized-pipeline.sh
tags: [routing, rules]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
sources:
  - { title: "CZDT team meeting, 2026-11-06", resource: "evidence:ER-2026-11-06-01" }
relations:
  - { predicate: encoded_in, target: /computations/select-algorithm.md }
  - { predicate: applies_to, target: /pipelines/localized-pipeline.md }
  - { predicate: used_by, target: /agents/intake.md }
---

# Routing rules

## Rule 0: does the product need a preprocessor? (expert, draft)

From the team meeting of 2026-11-06 (evidence record ER-2026-11-06-01, claims 17-18). Not yet checked against code:

```
generic gridded products (e.g. MERRA)  → no preprocessor; localized pipeline as is
many L2 products (e.g. PACE, SWOT)     → gridding preprocessor
CBEFS, LIS                             → their own preprocessors
some SMAP L3 (hedged)                  → maybe no preprocessor. CONFLICTS with the EASE-2 route; open question 5
```

Anything that fits none of these is a new preprocessor ⇒ [register a new algorithm version](../playbooks/register-algorithm-version.md).

## Rule 1 — script selection (Bash, localized algorithm)

```
zarr_config_url endswith pace_cfg.yaml or swot_cfg.yaml → preprocess_gridding_pipeline.py
zarr_config_url endswith cbefs_cfg.yaml                 → preprocess_cbefs_pipeline.py
otherwise                                                → localized_pipeline.py
```
LIS has no route here; use algorithm `czdt-iss-preprocess-lis`. The [EASE-2 preprocessor](../pipelines/ease2-preprocessing.md) (proposed) will likewise be its own algorithm, `czdt-iss-preprocess-ease2`, not a filename route.

## Rule 2 — input type (`ConfigUtils.detect_input_type`)

```
granule_id non-empty and != "none"  → daac
input_s3 endswith .nc | .nc4         → s3_netcdf
input_s3 endswith .zarr | .zarr/     → s3_zarr
input_s3 endswith .gpkg              → s3_gpkg
input_s3 endswith /                  → s3_folder   (localized: crashes; gridding: OK)
otherwise                            → ValueError (exit 6)
input_netcdf set (localized only)    → netcdf  (checked first)
```

## Rule 3 — steps

See the table in [localized pipeline](../pipelines/localized-pipeline.md). `concat` needs both the flag and explicit step.

An intake agent should evaluate these with the deterministic [select-algorithm computation](../computations/select-algorithm.md), not by re-reading prose.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
