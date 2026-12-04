---
type: Failure Mode
title: No catalog.json in parent outputs
description: Catalog job (or generic pipeline) finds no catalog.json because zarr2cog produced no COGs or wrote elsewhere.
tags: [failure, catalog, transform]
signature: "No STAC catalog files found from (parent job|COG conversion)"
remediation: escalate
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: upstream_cause, target: /steps/zarr2cog.md }
---

# No catalog.json in parent outputs

Typical upstream causes, most likely first:
1. Coordinate names differ from `time/lat/lon` → zarr2cog wrote nothing. Check parent log for `Zarr to COG conversion failed` and the dataset's coord names; auto_fix by adding `time_coord/lat_coord/lon_coord` if the profiler knows them.
2. `variables` names don't exist after subselection rename.
3. Parent actually failed but the catalog job was still waiting ([failure](./failed-parent-retried-48h.md)).
4. Localized pipeline `local_catalog` warning *"No STAC catalog file found"* is non-fatal — the parent still "succeeds".

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
