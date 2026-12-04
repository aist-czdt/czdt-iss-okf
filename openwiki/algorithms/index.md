---
type: Section Index
title: DPS algorithms
---

# DPS algorithms

All run on container `mas.maap-project.org/root/maap-workspaces/custom_images/maap_base:v4.2.0`, queue `maap-dps-czdt-worker-8gb`, repo `aist-czdt/czdt-iss-ingest-job`.

* [czdt-iss-localized-pipeline](./czdt-iss-localized-pipeline.md) - Main algorithm (35 inputs), routes to gridding/CBEFS by config name.
* [czdt-iss-catalog-job](./czdt-iss-catalog-job.md) - Follow-up cataloging job.
* [czdt-iss-preprocess-gridding](./czdt-iss-preprocess-gridding.md) - Swath gridding + pipeline.
* [czdt-iss-preprocess-lis](./czdt-iss-preprocess-lis.md) - LIS + pipeline.
* [czdt-iss-preprocess-cbefs](./czdt-iss-preprocess-cbefs.md) - CBEFS + pipeline (standalone runner suspect).
* [czdt-iss-product-ingest](./czdt-iss-product-ingest.md) - Legacy generic DPS-chained pipeline.
* [czdt-iss-ingest](./czdt-iss-ingest.md) - DAAC granule staging to S3.
* [czdt-ftp-ingest](./czdt-ftp-ingest.md) - FTP download (incomplete).
* [Transformer DPS algorithms](./transformer-dps-algorithms.md) - CZDT_NETCDF_TO_ZARR, CZDT_ZARR_CONCAT, CZDT_ZARR_TO_COG.
