---
type: Parameter Dictionary
title: Job parameter dictionary
description: Canonical list of _job.json params → CLI flags with defaults, requiredness, and which algorithms accept them.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/common_utils.py
tags: [parameters, schema]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: validated_by, target: /computations/validate-job-params.md }
  - { predicate: used_by, target: /algorithms/czdt-iss-localized-pipeline.md }
  - { predicate: used_by, target: /agents/config-author.md }
---

# Job parameter dictionary

Algorithms: **L** localized, **G** gridding, **S** LIS, **C** CBEFS, **P** product-ingest (generic), **K** catalog job.
"req" = required by argparse or runner; "none" defaults in DPS YAML are the literal string `none`.

| param | CLI flag | default | req | algos | notes |
|---|---|---|---|---|---|
| granule_id | --granule-id | — | one-of | L G P | needs collection_id; value `none` treated as absent (generic) |
| input_s3 | --input-s3 | — | one-of | L G S C P | must start `s3://`; suffix decides input type |
| input_netcdf | --input-netcdf | — | one-of | L | local path/HTTP/S3; also auto-filled from `input/*` |
| collection_id | --collection-id | — | req for DAAC | all | CBEFS overrides it |
| concept_id | --concept-id | collection_id | no | L G S C | used by zarr2cog + catalog |
| s3_bucket | --s3-bucket | — | yes | L G S C P | argparse required even if unused |
| s3_prefix | --s3-prefix | "" | no | L G S C P | |
| role_arn | --role-arn | — | yes | L G S C P | STS assume-role for S3 |
| cmss_logger_host | --cmss-logger-host | — | yes | L G S C P K | |
| mmgis_host | --mmgis-host | — | yes | L G S C P K | STAC API base (`/stac/...`) |
| titiler_token_secret_name | --titiler-token-secret-name | — | yes | L G S C P K | MAAP secret name |
| job_queue | --job-queue | `_job.json.job_info.job_queue` | yes(argparse) | L G S P | sub-job queue |
| zarr_config_url | --zarr-config-url | "" | yes (runner) | L G S C P | S3 URL; filename drives routing |
| gridding_config_url / config | --gridding-config-url / --config | — | G | L G | runner maps both from same value |
| variables | --variables | `*` | no | L G S C P | comma list (localized); `*` not forwarded |
| variable_subselections | --variable-subselections | "" | no | L G | see [grammar](./variable-subselection.md) |
| enable_concat | --enable-concat | false | no | L G S C P | ignored unless `steps` lists concat |
| steps | --steps | all | no | L | stage,netcdf2zarr,concat,zarr2cog,catalog |
| upsert | --upsert | false | no | L G S C K | forwarded to catalog job |
| time_coord / lat_coord / lon_coord | --time-coord ... | time / lat / lon | no | L S C | |
| geoserver_host | --geoserver-host | — | for gpkg | L | |
| local_download_path | --local-download-path (+ --output) | output | no | L G S C P | gridding output name coupled to it |
| maap_host | --maap-host | api.maap-project.org | no | all | env `MAAP_API_HOST` wins where read |
| output_extent | --output-extent | -180,-90,180,90 | no | L G | commas in JSON, spaces on CLI |
| grid_resolution | --grid-resolution | — | xor | L G | > 0 |
| grid_size_lon, grid_size_lat | --grid-size X Y | — | xor | L G | both or neither |
| format | --format | netcdf | no | L G | netcdf / zarr |
| zarr_version | --zarr-version | 3 | no | L G | 2 / 3 |
| pattern | --pattern | *.nc | no | L G | |
| combine | --combine | mean | no | L G | sum mean median min max |
| resolution | --resolution | 0.005 | no | C | CBEFS regrid degrees |
| on_demand | --on-demand | false | no | P | timestamps gpkg filename |
| parent_job_id | --parent-job-id | — | yes | K | |
| max_wait_time / max_backoff | --max-wait-time / --max-backoff | 172800 / 64 | no | K | seconds |
| transformers_path | — | auto | no | L | declared, unused |
| catalog_job_version | --catalog-job-version | `v0.2.5` (build pin) | no | L G S C | 3e88ee6; `none`/empty = build default |
| source_granule_id | --source-granule-id | — | no | L | 3e88ee6; set by the gridding/DAAC stage, forwarded to zarr2cog |

STAC concat (runner `.maap/run_stac_concat.sh`, 3e88ee6) takes its own set of parameters: `stac_collection`, `sdap_collection`, `sdap_base_url`, `variable`, `start_date`/`end_date` or `days_back`, `zarr_version`, `force_concat`. They are listed in [STAC concat](../pipelines/stac-concat.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
