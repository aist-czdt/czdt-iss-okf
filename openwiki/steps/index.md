---
type: Section Index
title: Pipeline steps
---

# Pipeline steps

* [stage](./stage.md) - Acquire the granule (CMR/DAAC, FTP, or S3).
* [netcdf2zarr](./netcdf2zarr.md) - CF NetCDF → Zarr driven by a zarr config YAML.
* [concat](./concat.md) - Concatenate Zarr stores along time (optional).
* [zarr2cog](./zarr2cog.md) - Zarr → per-variable/per-time COGs + local STAC catalog.json.
* [catalog](./catalog.md) - Publish catalog.json to the STAC API and notify CMSS.
