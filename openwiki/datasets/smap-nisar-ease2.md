---
type: Dataset Family
title: SMAP / NISAR soil moisture (EASE-2)
description: NSIDC SMAP L2/L3/L4, SMAP/Sentinel-1 and ASF NISAR L3 soil moisture; HDF5 on EASE-Grid 2.0, so they need the (proposed) EASE-2 preprocessor before CF→Zarr.
tags: [dataset, land, soil-moisture, smap, nisar, ease2]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-06T00:00:00Z }
status: draft
sources:
  - { title: "Prototype code for the EASE-2 conversion", resource: "evidence:SR-2026-11-06-01" }
relations:
  - { predicate: processed_by, target: /pipelines/ease2-preprocessing.md }
  - { predicate: measures, target: /essential-variables/soil-moisture.md }
---

# SMAP / NISAR soil moisture (EASE-2)

| product | concept id | grid | cadence | variables (path) | access that works |
|---|---|---|---|---|---|
| SPL2SMP_E v006 | `C2938663676-NSIDC_CPRD` | M09 | half orbits, ~daily | `Soil_Moisture_Retrieval_Data/soil_moisture`, `retrieval_qual_flag` | HTTPS byte range; no OPeNDAP in CMR |
| SPL2SMAP_S v003 | `C2938663471-NSIDC_CPRD` | M01, M03 | every several days | `Soil_Moisture_Retrieval_Data_{1km,3km}/soil_moisture_{1km,3km}` | HTTPS byte range, ~5 MB scenes |
| SPL3SMP_E v006 | `C2938664763-NSIDC_CPRD` | M09 | daily | `Soil_Moisture_Retrieval_Data_{AM,PM}/soil_moisture` | download |
| SPL4SMGP v008 | `C3480440870-NSIDC_CPRD` | M09 | 3-hourly | `Geophysical_Data/sm_surface`, `sm_rootzone`, `sm_profile`, `*_pctl` | NSIDC OPeNDAP (window only, ~30 KB) |
| NISAR L3 SME2 | `C2854344945-ASF` (provisional), `C2850265000-ASF` (beta) | N200 | 12-day repeat, ~240 km swath | `science/LSAR/SME2/grids/soilMoisture`, `algorithmCandidates/{DSG,PMI,TSR}/soilMoisture` | HTTPS byte range, 512×512 chunks |

Handling: the [EASE-2 preprocessor](../pipelines/ease2-preprocessing.md), **proposed and not deployed**. Until it is, this family has no ingest route and none of its values are in pgSTAC.

## Quirks (measured over the Chesapeake box, 2026-11-03)

* **Resolution.** The SMAP radiometer footprint is ~36 km, and "9 km" is the Backus-Gilbert enhanced posting, so neighbouring cells are not independent. SMAP/Sentinel-1 is the only SMAP product at 1 km. L4 is a model analysis (GMAO, with SMAP Tb assimilated), not a retrieval, and is the only one with root-zone moisture.
* **Quality.** With SMAP `retrieval_qual_flag` set to recommended-only, a dense-vegetation pass kept 44 of 559 valid cells. Keep every successful retrieval by default and report the recommended share.
* **NISAR.** Each file holds an average plus three retrievals that disagree far beyond their stated uncertainty: medians 0.248 (average), 0.365 (DSG), 0.108 (PMI) and 0.269 (TSR) m³/m³ on one window. Ingest all four as separate variables. Under the product's own flags, 73–100 % of cells are not recommended. Provisional wins over beta on a shared date.
* **Latency.** L2 is about 1 day behind, L4 2–3 days, NISAR days to weeks. SMAP/S1 over the Bay was about 4 months behind (newest 2026-06-29). For the keep-up check, SMAP/S1 needs a `max_lag_days` far above 7.
* **L4 layout.** Each variable is a single HDF5 chunk of the whole globe (1624 × 3856), so a byte-range read buys nothing; OPeNDAP or a full download is the way in.

## Open conflict (2026-11-06)

The team said some SMAP L3 products may need no preprocessor (evidence record ER-2026-11-06-01, claim 18, hedged). This concept says every SMAP product needs the EASE-2 route. Open question 5 in that record asks which L3 products were meant. Until it is answered, follow this concept.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-06; nobody has checked it.
<!-- /review:generated -->
