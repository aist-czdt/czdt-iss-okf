---
type: Failure Mode
title: Non-finite floats in a STAC record
description: inf/nan in a collection or item (statistics, summaries, raster:bands) made the STAC API reject the record with "Out of range float values are not JSON compliant"; since 3e88ee6 descriptive ones are dropped and structural ones raise StacApiError naming the path.
tags: [failure, catalog, stac]
signature: "Out of range float values are not JSON compliant|has non-finite coordinates and cannot be cataloged|dropping non-finite value"
remediation: auto_fix
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/create_stac_items.py" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: affects, target: /steps/catalog.md }
---

# Non-finite floats in a STAC record

At 3e88ee6, `sanitize_stac_dict` handles inf/nan in two ways:
* **Descriptive** fields (properties, asset metadata, summaries): the value is dropped and a warning logged (`dropping non-finite value <path>=<v>`). The record is still cataloged.
* **Structural** fields (`bbox`, `geometry`, `extent`, `proj:*`): the record raises `StacApiError` naming the path, because the georeferencing is wrong and must not be written.

Remediation: a warning needs no action. A `StacApiError` on coordinates means the source grid is bad: open the Zarr, find the NaN coordinate (often a fill value on a lat/lon edge), fix the config's coordinate handling and re-run.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it.
<!-- /review:generated -->
