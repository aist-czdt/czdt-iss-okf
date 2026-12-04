---
type: Essential Variable
title: Water clarity
description: Diffuse attenuation Kd(490) and absorption at 490 nm.
mmgis_group: Nowcast / Water Clarity
keepup_window_days: 31
tags: [essential-variable, water-clarity]
generated: {by: czdt-okf-author/ev_scaffold.py, at: '2026-12-04T00:00:00Z'}
status: draft
stale_after: '2027-01-03T00:00:00Z'
relations:
- {predicate: ingested_by, target: /pipelines/localized-pipeline.md}
- {predicate: published_by, target: /pipelines/catalog-job.md}
- {predicate: stored_as, target: /formats/zarr.md}
- {predicate: stored_as, target: /formats/cog.md}
- {predicate: served_by, target: /services/mmgis-stac-api.md}
- {predicate: rolled_up_by, target: /pipelines/stac-concat.md}
- {predicate: dataset_family, target: /datasets/pace-swot-gridding.md}
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: C4124887231-OB_CLOUD-Kd_wavelength_490
  kind: stac
  role: keep-up
  collection: C4124887231-OB_CLOUD-Kd_wavelength_490
  first: '2026-04-01'
  last: '2026-12-03'
  lag_days: 1
  bbox: [-6.75, 12.15, 53.4, 54.6]
  variable: Kd_wavelength_490
  max_lag_days: 7
  source_concept: C4124887231-OB_CLOUD
- id: C4124887231-OB_CLOUD-a_wavelength_490
  kind: stac
  role: archive
  collection: C4124887231-OB_CLOUD-a_wavelength_490
  first: '2026-08-04'
  last: '2026-08-04'
  lag_days: 122
  bbox: [-6.75, 12.15, 53.4, 54.6]
  variable: a_wavelength_490
  source_concept: C4124887231-OB_CLOUD
- id: C4124887231-OB_CLOUD-aph_wavelength_490
  kind: stac
  role: archive
  collection: C4124887231-OB_CLOUD-aph_wavelength_490
  first: '2026-08-04'
  last: '2026-08-04'
  lag_days: 122
  bbox: [-6.75, 12.15, 53.4, 54.6]
  variable: aph_wavelength_490
  source_concept: C4124887231-OB_CLOUD
---

# Water clarity

Diffuse attenuation Kd(490), absorption at 490 nm, red reflectance Rrs(665), suspended matter (TSM/SPM).

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 3 layers: 2 archive, 1 keep-up.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `C4124887231-OB_CLOUD-Kd_wavelength_490`<br>C4124887231-OB_CLOUD-Kd_wavelength_490 | stac | keep-up | 2026-04-01 → 2026-12-03 | 1 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C4124887231-OB_CLOUD-a_wavelength_490`<br>C4124887231-OB_CLOUD-a_wavelength_490 | stac | archive | 2026-08-04 → 2026-08-04 | 122 | pgSTAC (COG `asset` + `zarr`) — no title |
| `C4124887231-OB_CLOUD-aph_wavelength_490`<br>C4124887231-OB_CLOUD-aph_wavelength_490 | stac | archive | 2026-08-04 → 2026-08-04 | 122 | pgSTAC (COG `asset` + `zarr`) — no title |
<!-- /ev:generated -->

## Notes

* **`C4124887231-OB_CLOUD-Kd_wavelength_490` has a wrong collection extent.** The bbox is [-6.75, 12.15, 53.4, 54.6], but the items cover [-82.51, 22.82, -66.73, 45.31]. A STAC search filtered on the collection extent over the US coast will miss it. The catalog job merges only the temporal extent into an existing collection, so a re-ingest will not fix this: PUT the collection with the right spatial extent (human-gated, production). See [collection extent disagrees with items](../failures/collection-extent-mismatch.md). (live pgSTAC check 2026-11-05)
* `a_wavelength_490` and `aph_wavelength_490` hold one item each (2026-08-04). They are not keep-up. (live pgSTAC check 2026-11-05)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
