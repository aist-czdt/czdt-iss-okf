---
type: Pipeline Step
title: concat
description: Optional concatenation of Zarr stores along time via zarr_concat.
tags: [step, transform, optional]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: uses, target: /libraries/czdt-iss-transformers.md }
  - { predicate: consumes, target: /formats/zarr.md }
  - { predicate: produces, target: /formats/zarr.md }
  - { predicate: precedes, target: /steps/zarr2cog.md }
  - { predicate: has_failure_mode, target: /failures/enable-concat-ignored.md }
---

# concat

Runs only when **both** `enable_concat=true` **and** `concat` is in `--steps`. With the default `steps=all` it never runs ([failure](../failures/enable-concat-ignored.md)).
Localized call concatenates `[current_output]` — a single store — so in the localized path it is effectively a copy to `output/concatenated.zarr`. Real multi-granule concatenation exists only in the DPS-chained path (manifest on `maap-ops-workspace`).

**Window concat for SDAP.** The [STAC concat](../pipelines/stac-concat.md) pipeline (3e88ee6) reuses the `CZDT_ZARR_CONCAT` PGE on the zarr assets of an existing pgSTAC collection, at version `concat-cb`, which clips to the Chesapeake box. This is how an EV's 31-day window reaches SDAP.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
