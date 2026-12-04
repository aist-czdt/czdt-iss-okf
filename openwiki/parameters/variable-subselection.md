---
type: Parameter Grammar
title: Variable subselection
description: Grammar of --variable-subselections and the derived variable names that replace --variables.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/preprocess_gridding_pipeline.py
tags: [parameters, gridding]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/gridding-preprocessing.md }
---

# Variable subselection

```
selection := <var>:<coord>:<value>[:<method>]
method    := nearest | pad | ffill | backfill | bfill | isel      (absent → exact .sel)
list      := selection ("," selection)*
```
Derived name: `<var>_<coord>_<value>`; for `isel`: `<var>_<coord>_i_<value>`. The derived names become `variables` for netcdf2zarr/zarr2cog, so resulting STAC collection ids include them.

Example: `Rrs:wavelength:443:nearest,chlor_a:depth:0:isel` → variables `Rrs_wavelength_443,chlor_a_depth_i_0`.
Set iteration order means `variables` order is not deterministic.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
