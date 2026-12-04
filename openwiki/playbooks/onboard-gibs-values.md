---
type: Playbook
title: Onboard the values behind a GIBS layer
description: Keep the GIBS picture for fast display and ingest the float product it was drawn from into pgSTAC (Zarr + COG), so TiTiler, zarr_series and SDAP can read numbers for the same layer.
tags: [playbook, onboarding, gibs, essential-variable]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
relations:
  - { predicate: executed_by, target: /agents/dataset-profiler.md }
  - { predicate: executed_by, target: /agents/config-author.md }
  - { predicate: extends, target: /playbooks/onboard-new-dataset.md }
  - { predicate: reads, target: /essential-variables/index.md }
  - { predicate: uses, target: /pipelines/localized-pipeline.md }
  - { predicate: uses, target: /pipelines/gridding-preprocessing.md }
  - { predicate: uses, target: /pipelines/ease2-preprocessing.md }
  - { predicate: uses, target: /pipelines/stac-concat.md }
  - { predicate: gated_by, target: /computations/verify-ev-onboarded.md }
---

# Onboard the values behind a GIBS layer

A GIBS layer is a pre-coloured picture. It is fast to draw, but no pixel holds a number, and SDAP, `zarr_series` and TiTiler have nothing to read. The fix is two layers for one EV: **GIBS for display, pgSTAC for values**. Leave the picture where it is. The value layer is ingested from the product GIBS draws, and both are listed under the same EV.

## Steps

1. **Find the source.** Open the EV concept and read the picture layer's `values` block: `concept_id`, `short_name`, `variable`, `grid`, `route`.
   * `route: localized`: regular lat/lon L3 netCDF. Continue.
   * `route: gridding`: an L2 swath. Use the gridding preprocessor with a pace/swot-style config.
   * `route: ease2`: SMAP/NISAR HDF5 on EASE-2. Use the [EASE-2 preprocessor](../pipelines/ease2-preprocessing.md). It is **proposed, not deployed**: while its concept says so, stop and escalate to developers with a link to it.
   * `route: no-route`: stop and escalate to developers with the `gap` text. Today that covers VIIRS flood depth (no CMR product).
2. **Confirm the variable on one granule.** Open one granule from `concept_id` and check that `variable` exists with the expected units and fill value. Record the time/lat/lon names. The scaffold marks variable names it has not read from a granule.
3. **Pick the window.** Ingest only the keep-up window plus margin (`KEEPUP` = 31 days → 35), clipped to the CZDT AOI with `output_extent`. A global daily L3 for a full mission is not the goal.
4. **Author the zarr config** from the nearest existing one (see [onboard a new dataset](./onboard-new-dataset.md), step 3). Then **dry-run** one granule with `steps=netcdf2zarr,zarr2cog` into a scratch `s3_prefix`.
5. **Human gate.** A maintainer approves the collection id (`<concept_id>-<variable>`, the transformer's naming) and the STAC `title`, which should be the MMGIS label of the picture plus "(values)". Without the title, agents show the raw id.
6. **Promote.** Run the full window into pgSTAC (catalog job), then [stac-concat](../pipelines/stac-concat.md) with `days_back=31` for SDAP.
7. **Gate:** run [verify-ev-onboarded](../computations/verify-ev-onboarded.md) on the new collection and attach the attested receipt.
8. **Record.** Re-run `tools/ev_scaffold.py`. The new pgSTAC collection joins the EV and the picture keeps its row. Add any gotchas to the EV's Notes.

## Do not

* Do not invert a continuous GIBS palette and call the result a value: an rgb is a bin, not a number. Categorical palettes such as DSWx classes are the exception, because their rgb→class mapping is exact.
* Do not write to production pgSTAC from a dry run. Dry runs end at `zarr2cog`, and only step 6 catalogs.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it.
<!-- /review:generated -->
