---
type: Data Format
title: Cloud-Optimized GeoTIFF
description: Tiled, overview-bearing GeoTIFF served by TiTiler; final raster deliverable, one file per variable (and time step).
tags: [format, output, raster]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: described_by, target: /formats/stac.md }
---

# COG

Legacy `ingest.py` writes EPSG:4326, DEFLATE + PREDICTOR=2 via `gdal.Translate(format="COG")`; filename `<input_base>_<VARIABLE>.tif`. Validation for agents: `rio cogeo validate` and CRS/bounds match the STAC item.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
