---
type: Dataset Family
title: CBEFS / ChesROMS ECB HR
description: Chesapeake Bay Environmental Forecast System (ROMS, curvilinear) averages; variables oxygen, salt, temp; published as 4 collections.
tags: [dataset, ocean, model, chesapeake]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: processed_by, target: /pipelines/cbefs-preprocessing.md }
  - { predicate: submitted_via, target: /algorithms/czdt-iss-localized-pipeline.md }
---

# CBEFS / ChesROMS

* Trigger config: `zarr_config_url` ending `cbefs_cfg.yaml`.
* Default variables `oxygen,salt`; resolution 0.005°.
* Collections: `chesroms_ECB_HR_avg-{surface,bottom}-{nowcast,forecast}` (sigma layer s0 = surface, s19 = bottom; `_1` nowcast, `_2` forecast).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
