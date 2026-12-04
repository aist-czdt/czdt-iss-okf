---
type: Pipeline Step
title: zarr2cog
description: Convert a Zarr store to Cloud-Optimized GeoTIFFs and write a local STAC catalog.json describing them.
tags: [step, transform]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: uses, target: /libraries/czdt-iss-transformers.md }
  - { predicate: consumes, target: /formats/zarr.md }
  - { predicate: produces, target: /formats/cog.md }
  - { predicate: produces, target: /formats/stac.md }
  - { predicate: precedes, target: /steps/catalog.md }
  - { predicate: has_failure_mode, target: /failures/cog-values-wrapped-8bit.md }
---

# zarr2cog

Localized call: `zarr2cog.main(zarr=<path>, concept_id=<concept_id|collection_id>, output="cog", time, latitude, longitude, zarr_access="stage")`; results collected with `glob("output/*.tif")` and `output/catalog.json`.
DPS-chained: `CZDT_ZARR_TO_COG:create-stac`, one job per Zarr store.

The STAC collection id(s) inside `catalog.json` are decided by the transformer from `concept_id` (per-variable naming described in PIPELINE_UPDATES.md: `<collection_id>_<VARIABLE>`). Agents verifying publication must read collection ids from `catalog.json`, not assume the input `collection_id`.
Most common new-dataset failure: coordinate names differ from `time/lat/lon` → pass `time_coord/lat_coord/lon_coord`.

**Since 3e88ee6:** the pipelines pass `--source-granule-id` (the staged DAAC granule) into zarr2cog. czdt-iss-transformers ≥ 2026-09-15 reads `args.source_granule_id` unconditionally for its "cog-source" merge, so the namespace must always carry it, even as `None`. The build also runs `verify_cog_roundtrip.py` to catch [8-bit wrapped values](../failures/cog-values-wrapped-8bit.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
