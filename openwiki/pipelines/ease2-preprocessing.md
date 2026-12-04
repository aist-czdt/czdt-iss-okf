---
type: Pipeline
title: EASE-2 preprocessing pipeline (proposed)
description: PROPOSED, not deployed. Converts SMAP and NISAR soil-moisture HDF5 on the EASE-Grid 2.0 (EPSG:6933) into CF NetCDF on a regular lat/lon grid clipped to the AOI, then runs the localized pipeline, as LIS and CBEFS preprocessing do.
resource: evidence:SR-2026-11-06-01
tags: [pipeline, preprocessor, ease2, smap, nisar, soil-moisture, proposed]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-06T00:00:00Z }
status: draft
sources:
  - { title: "Prototype code and tests for the EASE-2 conversion", resource: "evidence:SR-2026-11-06-01" }
relations:
  - { predicate: handles, target: /datasets/smap-nisar-ease2.md }
  - { predicate: then_runs, target: /pipelines/localized-pipeline.md }
  - { predicate: uses, target: /libraries/czdt-iss-transformers.md }
  - { predicate: modelled_on, target: /pipelines/lis-preprocessing.md }
  - { predicate: modelled_on, target: /pipelines/cbefs-preprocessing.md }
  - { predicate: feeds, target: /steps/netcdf2zarr.md }
  - { predicate: unblocks, target: /essential-variables/soil-moisture.md }
  - { predicate: used_by, target: /playbooks/onboard-gibs-values.md }
---

# EASE-2 preprocessing pipeline (proposed)

> **Status: proposed.** Neither the transformer module nor the DPS algorithm (`czdt-iss-preprocess-ease2`) exists upstream at 3e88ee6. An agent that finds `route: ease2` on a layer escalates to developers and **submits nothing** until this concept says it is registered. The design below is what developers build, so the agent and the human use the same description.

## Why it is needed

[netcdf2zarr](../steps/netcdf2zarr.md) needs a regular grid with 1-D `lat`/`lon` (or `time_coord`/`lat_coord`/`lon_coord`) axes. SMAP and NISAR soil moisture are on **EASE-Grid 2.0 Global** (EPSG:6933: Lambert cylindrical equal area on WGS84, standard parallel 30°). This breaks netcdf2zarr in three ways:

* EASE columns are evenly spaced in longitude, but rows are **not** evenly spaced in latitude: they are equal-area, so row spacing in degrees scales with cos(lat).
* The coordinates are 2-D `cell_lat`/`cell_lon` arrays, or per-cell `EASE_row_index`/`EASE_column_index` lists, rather than axes.
* The files are HDF5 with groups (`Geophysical_Data/`, `Soil_Moisture_Retrieval_Data_AM/`, `science/LSAR/SME2/grids/`).

## Grids

| name | cell (m) | columns × rows | products |
|---|---|---|---|
| M09 | 9008.055210146 | 3856 × 1624 | SPL2SMP_E, SPL3SMP_E, SPL4SMGP |
| M03 | 3002.6850700487 | 11568 × 4872 | SPL2SMAP_S (3 km field) |
| M01 | 1000.89502334956 | 34704 × 14616 | SPL2SMAP_S (1 km field) |
| N200 | 200.179004669912 | 173520 × 73080 | NISAR L3 SME2 |

M03 and M01 nest exactly in M09 (M09/3 and M09/9), and N200 is M01/5. Origin: x₀ = −columns/2 · cell, y₀ = +rows/2 · cell. The centre of cell (r, c) is (x₀ + (c+½)·cell, y₀ − (r+½)·cell).

## Steps

1. **Download** `input_s3` (or the DAAC granule) to `input/<file>`.
2. **Window.** Convert the AOI (`output_extent`, CZDT box) to EASE x/y and keep the inclusive row/column window whose cell centres fall inside it. A Bay-sized box at N200 is too big for one request, and the reference code refuses it with a size, not a coarser grid.
3. **Read** the window from the product (one reader per layout):

   | product | layout | read |
   |---|---|---|
   | SPL2SMP_E v006 (`C2938663676-NSIDC_CPRD`) | 1-D list of retrieved cells with `EASE_row_index`/`EASE_column_index` | scatter into the window |
   | SPL2SMAP_S v003 (`C2938663471-NSIDC_CPRD`) | 2-D scene tile, every cell carrying its row/column; `_1km` and `_3km` groups | scatter into the window |
   | SPL3SMP_E v006 (`C2938664763-NSIDC_CPRD`) | 2-D global M09, `_AM` / `_PM` groups | slice `[r0:r1, c0:c1]` |
   | SPL4SMGP v008 (`C3480440870-NSIDC_CPRD`) | 2-D global M09, one HDF5 chunk per variable, 3-hourly | slice (NSIDC OPeNDAP returns just the window) |
   | NISAR L3 SME2 (`C2854344945-ASF` provisional, `C2850265000-ASF` beta) | 2-D frame with 1-D global `EASEGridRowIndex`/`EASEGridColumnIndex`; `soilMoisture` plus `algorithmCandidates/{DSG,PMI,TSR}` | slice the frame, place it at its offset |

4. **Mask.** Fill (−9999) and values outside 0..1 m³/m³ (0..100 for `_pctl`) become NaN. For SMAP `retrieval_qual_flag`: bit 1 means not attempted and bit 2 means failed, so both are dropped. Bit 0 means not recommended; those cells are kept by default and dropped only with `quality=recommended`. For NISAR, see the dataset concept.
5. **To lat/lon.** Columns map to longitude **exactly**, because longitude is linear in EASE x. For an evenly spaced latitude axis with the same row count, each output row takes the **nearest** EASE row. Nothing is interpolated, so every value is a real retrieval. Over a Bay-sized box row spacing varies by about 4 %, so a row is repeated or skipped only near the edges, which moves a value by less than one cell.
6. **Daily composite** (optional, `--daily`): L2 averages the AM and PM passes that crossed the box, and L4 averages the eight 3-hourly fields. Without it, one time step per granule is written.
7. **Write** `output/<base>_preprocessed.nc`: CF-1.8 with `time`, `lat` (N→S), `lon` (W→E), float32 variables in `m3 m-3` with `_FillValue` NaN, and `grid_mapping` attributes recording the source EASE grid and the window. This is the input contract of the [localized pipeline](./localized-pipeline.md).
8. **Run** `python localized_pipeline.py --input-netcdf output/<base>_preprocessed.nc <forwarded args>`, the same hand-off as [LIS](./lis-preprocessing.md).

## Interface to build

* **Transformer:** `czdt_iss_transformers.preprocessors.ease2.preprocess_ease2(in, out, product, variables, aoi, daily=False, quality="retrieved")`.
* **Pipeline script:** `src/preprocess_ease2_pipeline.py`.
* **DPS algorithm:** `czdt-iss-preprocess-ease2`. It is not routed by the localized runner's filename rules, just as LIS isn't (see [routing rules](../parameters/routing-rules.md)).
* **Parameters:** those of LIS (`input_s3`, `collection_id`, `s3_bucket`, `role_arn`, `cmss_logger_host`, `mmgis_host`, `titiler_token_secret_name`, `zarr_config_url`, `concept_id`, `upsert`), plus `ease2_product` (`smap_l2|smap_l2_1km|smap_l2_3km|smap_l3|smap_l4|nisar`), `variables`, `output_extent`, `daily`, `quality`.
* **Zarr config:** after step 7 the coordinates are plain `time/lat/lon`, so one config per product, with only `variables` changed, is enough.

## Reference implementation

Prototype code already runs steps 2–5 for SMAP L2, SMAP/S1 1 km and 3 km, NISAR and SMAP L4 (evidence record SR-2026-11-06-01):

* `ease_xy` / `ease_lonlat`: closed-form forward projection and Newton inverse (Snyder 1987, eq. 3-16), with no pyproj dependency.
* `ease_window`, `ease_centres`, `_scatter`, `to_latlon`, `smap_quality`, `nisar_mask`.
* Readers: `read_l2_swath`, `read_l2_sp`, `read_nisar`, `read_l4_dap`.

Its tests check the projection against pyproj and the L4 file's own `cell_lat`/`cell_lon` (max error 4e-6° over the Bay), the window and centres, grid nesting, nearest-row selection, the quality bits and the readers. Developers should port that code and its tests rather than rewrite them. SPL3SMP_E is not in it yet; it is a 2-D M09 slice like L4.

## Gates

1. A dry run with `steps=netcdf2zarr,zarr2cog` into a scratch `s3_prefix`.
2. Human approval of the collection id (`<concept_id>-<variable>`) and STAC title.
3. Promotion through the [catalog job](./catalog-job.md).
4. [verify-ev-onboarded](../computations/verify-ev-onboarded.md) on `/essential-variables/soil-moisture.md`.

Then change this concept's status line and `route` in `tools/ev_scaffold.py` from proposed to deployed.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-06; nobody has checked it.
<!-- /review:generated -->
