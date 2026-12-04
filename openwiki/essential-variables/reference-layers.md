---
type: Reference Layer Set
title: Reference layers
description: 'Static context: Maryland 3 m DEM and Gridded Population of the World v4. No time axis, no keep-up.'
mmgis_group: Other / Reference
tags: [essential-variable, reference-layers]
generated: {by: czdt-okf-author/ev_scaffold.py, at: '2026-12-04T00:00:00Z'}
status: draft
stale_after: '2027-01-03T00:00:00Z'
relations:
- {predicate: verified_by, target: /computations/verify-ev-onboarded.md}
layers:
- id: MD_GCS_3m_NAVDm
  kind: stac
  role: reference
  collection: MD_GCS_3m_NAVDm
  first: '1970-01-01'
  bbox: [-180.0, -90.0, 180.0, 90.0]
- id: gpw_v4
  kind: stac
  role: reference
  collection: gpw_v4
  first: '1970-01-01'
  bbox: [-180.0, -90.0, 180.0, 90.0]
---

# Reference layers

Static context: Maryland 3 m DEM, Gridded Population of the World v4, shellfish areas, county boundaries. No time axis, no keep-up.

## Layers

<!-- ev:generated -->
Snapshot 2026-12-04 from the pgSTAC catalog; picture layers are the GIBS layers listed in `tools/ev_scaffold.py`. 2 layers: 2 reference.

| layer | kind | role | window | lag (d) | values / ingest route |
|---|---|---|---|---|---|
| `MD_GCS_3m_NAVDm`<br>MD_GCS_3m_NAVDm | stac | reference | 1970-01-01 → ? |  | pgSTAC (COG `asset` + `zarr`) — no title |
| `gpw_v4`<br>gpw_v4 | stac | reference | 1970-01-01 → ? |  | pgSTAC (COG `asset` + `zarr`) — no title |
<!-- /ev:generated -->

## Notes

* Static; no keep-up or 31-day window. `MD_GCS_3m_NAVDm` and `gpw_v4` carry a 1970 start and no end in STAC.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/ev_scaffold.py` on 2026-12-04; nobody has checked it. Check it again after 2027-01-03.
<!-- /review:generated -->
