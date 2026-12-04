---
type: Playbook
title: Onboard a new dataset
description: Profile an unfamiliar dataset, author zarr/gridding configs and parameters, dry-run on one granule, then promote to routine ingest.
tags: [playbook, onboarding]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executed_by, target: /agents/dataset-profiler.md }
  - { predicate: executed_by, target: /agents/config-author.md }
  - { predicate: reads, target: /steps/netcdf2zarr.md }
  - { predicate: reads, target: /steps/zarr2cog.md }
  - { predicate: produces, target: /datasets/index.md }
  - { predicate: produces, target: /essential-variables/index.md }
  - { predicate: gated_by, target: /computations/verify-ev-onboarded.md }
---

# Onboard a new dataset

1. **Profile** (dataset-profiler): open one sample granule; record variables, dims, coordinate names, grid type (regular / curvilinear / swath), time encoding, fill values, file size.
2. **Classify**: regular grid ⇒ localized; swath ⇒ gridding; EASE-2 (SMAP, NISAR; EPSG:6933, HDF5) ⇒ [EASE-2 preprocessor](../pipelines/ease2-preprocessing.md) (proposed: escalate until deployed); curvilinear model ⇒ needs a preprocessor (may require new transformer code → escalate to developers).
3. **Author config** (config-author): start from the closest existing zarr config (fetch from S3), change only variable/coord mappings; set `time_coord/lat_coord/lon_coord` if not `time/lat/lon`; add `variable_subselections` for >2-D variables.
4. **Dry run**: submit with `steps=netcdf2zarr,zarr2cog` (no catalog) into a scratch `s3_prefix`. Inspect COGs (`rio cogeo validate`) and `catalog.json` collection ids.
5. **Human gate**: approve collection naming and one COG visually in MMGIS/TiTiler.
6. **Promote**: full run; [verify publication](../computations/verify-stac-publication.md); knowledge curator writes a new `/datasets/<name>.md` with the config URL and quirks.
7. **Keep-up window**: schedule [STAC concat](../pipelines/stac-concat.md) with `days_back=31` so SDAP holds the rolling window.
8. **File it under its essential variable**: re-run `tools/ev_scaffold.py`, give the collection a STAC `title` matching its MMGIS label, and pass [verify-ev-onboarded](../computations/verify-ev-onboarded.md). For a layer MMGIS shows only as a GIBS picture, follow [onboard GIBS values](./onboard-gibs-values.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
