---
type: Dataset Family
title: PACE / SWOT swath gridding
description: Level-2 swath products from PACE (ocean color) and SWOT (altimetry) resampled to a fixed grid before COG generation.
tags: [dataset, swath, ocean]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: processed_by, target: /pipelines/gridding-preprocessing.md }
  - { predicate: uses, target: /parameters/variable-subselection.md }
---

# PACE / SWOT gridding

* Trigger configs: `pace_cfg.yaml`, `swot_cfg.yaml` (as `zarr_config_url`), plus `gridding_config_url`.
* Multi-dimensional variables (e.g. spectral PACE bands) require `variable_subselections` to become 2-D rasters.
* Often submitted by `granule_id` (DAAC staging inside the gridding pipeline).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
