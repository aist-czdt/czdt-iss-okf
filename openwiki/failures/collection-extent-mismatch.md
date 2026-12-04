---
type: Failure Mode
title: Collection extent disagrees with its items
description: A pgSTAC collection's spatial extent does not contain its items (or claims the globe for a regional product), so bbox-filtered discovery misses it or over-promises coverage.
tags: [failure, stac, discovery]
signature: "extent.*\"ok\": false"
remediation: auto_fix
gate: human
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /services/mmgis-stac-api.md }
  - { predicate: affects, target: /essential-variables/water-clarity.md }
  - { predicate: detected_by, target: /computations/verify-ev-onboarded.md }
  - { predicate: affects, target: /pipelines/catalog-job.md }
---

# Collection extent disagrees with its items

Seen on 2026-11-05 (`ev_scaffold.py --probe-items`):

* `C4124887231-OB_CLOUD-Kd_wavelength_490` (and `a_`, `aph_`): the collection bbox is [-6.75, 12.15, 53.4, 54.6] while the items cover [-82.51, 22.82, -66.73, 45.31]. Items are **outside** the extent, which makes this a hard failure.
* PACE `C3620139643-*`, SWOT `C3233942278-*`, `lis_FloodedFrac_tavg`: the collection bbox is global while the items cover a regional box. This is a soft failure; the extent over-promises coverage.

**Why a re-ingest does not fix it.** For an existing collection, the [catalog job](../pipelines/catalog-job.md) merges the temporal extent but keeps the stored spatial extent, only clamping it to ±180/±90 (`_fix_spatial_extent`, 3e88ee6).

**Remediate.** PUT the collection with the union of its item bboxes. This is a production write, so a human approves it. Then re-run verify-ev-onboarded.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it.
<!-- /review:generated -->
