---
type: Section Index
title: Pipelines
---

# Pipelines

* [Localized pipeline](./localized-pipeline.md) - Current main path; runs all steps in one DPS job, then submits a catalog job.
* [Generic (DPS-chained) pipeline](./generic-pipeline.md) - Legacy path; each step is its own DPS job. Also hosts GeoPackage→GeoServer.
* [LIS preprocessing](./lis-preprocessing.md) - LIS coordinate restructuring, then localized pipeline.
* [CBEFS preprocessing](./cbefs-preprocessing.md) - Curvilinear→WGS84 regrid, split into 4 collections, localized pipeline ×4.
* [EASE-2 preprocessing](./ease2-preprocessing.md) - **Proposed.** SMAP/NISAR EASE-2 HDF5 → CF lat/lon NetCDF, then localized pipeline.
* [Gridding preprocessing](./gridding-preprocessing.md) - Swath→fixed grid (PACE/SWOT) with optional variable subselection.
* [Catalog job](./catalog-job.md) - Waits on a parent job and upserts its STAC catalog into MMGIS.
* [DAAC staging](./daac-staging.md) - CMR search + download + optional S3 upload.
* [FTP staging](./ftp-staging.md) - Anonymous FTP keyword download (SSEC floodlight composites).
* [GeoPackage publish](./geopackage-publish.md) - Vector data to GeoServer WFS.
* [STAC concat](./stac-concat.md) - A collection's zarrs over a rolling window → one SDAP dataset (3e88ee6).
