---
type: Code Repository
title: czdt-iss-ingest-job
description: Python/Bash job wrappers that turn Earth-science granules (NetCDF, Zarr, GeoPackage) into COGs + STAC items and publish them to the CZDT MMGIS STAC API via NASA MAAP DPS.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/tree/0aae10b
tags: [repository, python, bash, maap, dps]
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/README.md, title: README }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/PIPELINE_UPDATES.md, title: PIPELINE_UPDATES }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/CLAUDE.md, title: CLAUDE.md }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
stale_after: 2026-12-14T00:00:00Z
relations:
  - { predicate: depends_on, target: /libraries/czdt-iss-transformers.md }
  - { predicate: deployed_on, target: /services/maap-dps.md }
  - { predicate: publishes_to, target: /services/mmgis-stac-api.md }
  - { predicate: publishes_to, target: /services/geoserver.md }
  - { predicate: reports_to, target: /services/cmss-logger.md }
  - { predicate: contains, target: /pipelines/localized-pipeline.md }
  - { predicate: contains, target: /pipelines/generic-pipeline.md }
  - { predicate: contains, target: /pipelines/catalog-job.md }
---

# czdt-iss-ingest-job

## Summary

~7.8k lines (Python 4.2k, Bash, YAML). No package structure: scripts in `src/` import each other by module name.
It is a *job wrapper* layer: the scientific transforms (CF→Zarr, Zarr concat, Zarr→COG, LIS/CBEFS/gridding preprocessors) live in [czdt-iss-transformers](../libraries/czdt-iss-transformers.md), which is cloned at build time from its `master` branch.

## Two execution generations

| Generation | Entry | How steps run | Status |
|---|---|---|---|
| 1. Chained DPS jobs | [generic pipeline](../pipelines/generic-pipeline.md) (`czdt-iss-product-ingest`) | Each step is a separate DPS job (`CZDT_NETCDF_TO_ZARR`, `CZDT_ZARR_CONCAT`, `CZDT_ZARR_TO_COG`), polled with backoff | legacy, still registered |
| 2. Localized | [localized pipeline](../pipelines/localized-pipeline.md) (`czdt-iss-localized-pipeline`) | All steps in-process via transformer imports; cataloging split into a follow-up [catalog job](../pipelines/catalog-job.md) | current (most commits since 2025-12) |

## Module map

| File | Role |
|---|---|
| `src/common_utils.py` | `AWSUtils`, `MaapUtils`, `LoggingUtils` (CMSS), `ConfigUtils` (shared argparse, input-type detection), exceptions |
| `src/localized_pipeline.py` | current orchestrator |
| `src/pipeline_generic.py` | DPS-chained orchestrator + GeoPackage→GeoServer |
| `src/preprocess_{lis,cbefs,gridding}_pipeline.py` | preprocess then subprocess `localized_pipeline.py` |
| `src/catalog_job.py` | waits for parent job, reads `catalog.json`, upserts to STAC API |
| `src/create_stac_items.py` | STAC API client (collection upsert, `bulk_items`) |
| `src/geoserver_ingest.py` | GeoServer REST client + CLI |
| `src/stage_from_daac.py`, `src/stage_from_ftp.py` | download granules |
| `src/ingest.py` | original single-file NetCDF→COG (used by `.maap/run.sh`) |
| `.maap/**` | DPS build/run scripts and sample algorithm configs |
| `test/` | pytest for S3 href normalisation and OGC URI dedup (PR #17) |

## Deployment

Algorithms are registered on MAAP with container `maap_base:v4.2.0`, queue `maap-dps-czdt-worker-8gb`, 50 GB disk (10 GB for the catalog job). Parameters arrive in `_job.json`; runner scripts translate them to CLI flags with `jq`. See [DPS algorithms](../algorithms/index.md) and [job parameters](../parameters/job-parameters.md).

## Known weak points

See [failure modes](../failures/index.md) and [risks](../risks/index.md); documentation drift is significant — README/CLAUDE.md describe files (`pipeline_daac.py`, `pipeline_netcdf.py`, `async_job.py`) that do not exist.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer. Check it again after 2026-12-14.
<!-- /review:generated -->
