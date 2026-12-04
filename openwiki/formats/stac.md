---
type: Data Format
title: STAC
description: SpatioTemporal Asset Catalog 1.0 — catalog.json → collections → items with assets (COG, Zarr); the discovery metadata for CZDT products.
resource: https://stacspec.org
tags: [format, metadata, output]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: published_to, target: /services/mmgis-stac-api.md }
---

# STAC

STAC describes *data products*. It is complementary to OKF, which describes *operational knowledge* about how those products are made — the comparison doc explains why STAC alone is not enough for agents.
Asset key `asset` is the primary COG; hrefs are normalised to `s3://` before publication.

**Two assets per CZDT item.** `asset` is the COG that TiTiler draws (one band). `zarr` is the pipeline's analysis copy on `s3://maap-ops-workspace/<user>/dps_output/…/*.zarr`, which keeps float64, the CF attributes and every variable of the source granule. Compute from `zarr`; [STAC concat](../pipelines/stac-concat.md) reads only `zarr`. Each [essential variable](../essential-variables/index.md) lists its collections and whether their items carry both assets.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
