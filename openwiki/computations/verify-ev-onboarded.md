---
type: Attested Computation
title: verify-ev-onboarded
description: For each keep-up pgSTAC collection of one essential variable, prove it exists, is current, holds the rolling window, has a consistent extent, carries COG + zarr assets and draws through TiTiler; optionally that SDAP lists it.
runtime: python
parameters:
  - { name: ev, type: path, required: true }
  - { name: stac, type: url, required: false, default: "https://iss.czdt.smce.nasa.gov/stac" }
  - { name: titiler, type: url, required: false, default: "https://iss.czdt.smce.nasa.gov/titilerpgstac" }
  - { name: collection, type: string, required: false }
  - { name: window, type: integer, required: false, default: keepup_window_days }
  - { name: min_days, type: integer, required: false, default: window - 3 }
  - { name: max_lag, type: integer, required: false, default: 7 }
  - { name: sdap_base_url, type: url, required: false }
  - { name: sdap_collection, type: string, required: false }
  - { name: token_env, type: string, required: false, default: CZDT_STAC_TOKEN }
computation: /references/computations/verify_ev_onboarded.py
executor:
  resource: /references/skills/run-python-computation.md
  receipt: [computation, ev_sha256, today, window_days, min_days, collections, failed, ok, checked_at]
attester:
  resource: /references/attesters/attest_ev_receipt.py
tags: [computation, verification, essential-variable, stac, titiler, sdap]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
relations:
  - { predicate: checks, target: /services/mmgis-stac-api.md }
  - { predicate: gates, target: /playbooks/onboard-gibs-values.md }
  - { predicate: gates, target: /playbooks/onboard-new-dataset.md }
  - { predicate: detects, target: /failures/collection-extent-mismatch.md }
  - { predicate: complements, target: /computations/verify-stac-publication.md }
---

# verify-ev-onboarded

```
cd bundle/czdt-ingest/references
CZDT_STAC_TOKEN=<fetched from MAAP secret by name> \
python computations/verify_ev_onboarded.py --ev ../essential-variables/water-clarity.md > /tmp/r.json
python attesters/attest_ev_receipt.py --receipt /tmp/r.json --ev ../essential-variables/water-clarity.md
```

This is GET-only. The catalog needs a Bearer token (checked 2026-12-03): without one it answers every request with a login page and HTTP 200, which this check reports as a failed `exists`. The token is read from the environment, sent only to the catalog's own host, and never written to the receipt. [verify-stac-publication](./verify-stac-publication.md) answers "did this job's items land?"; this one answers "can an agent use this EV today?".

| check | hard | rule |
|---|---|---|
| exists | yes | `GET /stac/collections/{id}` → 200 with JSON |
| titled | warn | the collection has a non-empty `title` |
| current | yes | newest item ≤ the layer's `max_lag_days` (7, or 60 for MERRA-2), else `--max-lag` |
| window | yes | items on ≥ `min_days` distinct days of the last `window` days |
| extent | yes | the newest item's bbox lies inside the collection bbox (±0.5°) |
| assets | yes | the newest item has `asset` (COG) and `zarr` |
| draws | yes | a titiler-pgstac tile over the item bbox on the newest day has pixels (a JPEG answer counts as fully drawn) |
| sdap | opt | with `--sdap-base-url`: SDAP `/list` names each `--sdap-collection` |

A source published behind real time needs a longer window. MERRA-2 holds no items in the last 31 days, so run it with `--window 60`.

First run, 2026-11-05: `precipitation` failed on the window (MERRA-2 at 31 days; LIS TotalPrecip with 25 of 31 days), and `water-clarity` failed on the extent (Kd490 NRT collection bbox).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it.
<!-- /review:generated -->
