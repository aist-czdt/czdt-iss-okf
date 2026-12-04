---
type: Data Format
title: NetCDF
description: Network Common Data Form (.nc, .nc4); primary input, expected CF-compliant with time/lat/lon coordinates unless overridden.
tags: [format, input, raster]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: converted_to, target: /formats/zarr.md }
---

# NetCDF

Profiling checks an agent should run before submission (`xarray.open_dataset`): data variable names, coordinate names, CRS attrs, curvilinear vs regular grid (curvilinear ⇒ needs a preprocessor such as CBEFS or gridding), time dimension length.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
