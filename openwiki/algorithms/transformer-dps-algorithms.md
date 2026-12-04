---
type: DPS Algorithm
title: Transformer DPS algorithms
description: CZDT_NETCDF_TO_ZARR (master), CZDT_ZARR_CONCAT (master), CZDT_ZARR_TO_COG (create-stac) — step algorithms submitted by the generic pipeline, defined outside this repo.
tags: [algorithm, external, legacy]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: implements, target: /steps/netcdf2zarr.md }
  - { predicate: implements, target: /steps/concat.md }
  - { predicate: implements, target: /steps/zarr2cog.md }
  - { predicate: defined_in, target: /libraries/czdt-iss-transformers.md }
---

# Transformer DPS algorithms

| algo_id | version | key params (from `pipeline_generic.py`) |
|---|---|---|
| CZDT_NETCDF_TO_ZARR | master | input_s3, zarr_access=stage, config, config_path=input/<cfg>, pattern, output, variables |
| CZDT_ZARR_CONCAT | master | config, zarr_manifest (s3), zarr_access=mount, duration=P5D, output |
| CZDT_ZARR_TO_COG | create-stac | zarr (trailing /), zarr_access=stage, time/latitude/longitude, output_name, concept_id |

Outputs are discovered by listing the job's S3 output prefix for `.nc/.nc4`, `.zarr` (prefix mode) or `catalog.json` (`MaapUtils.get_dps_output`).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
