# 01 — Analysis of `czdt-iss-ingest-job`

Snapshot: `github.com/aist-czdt/czdt-iss-ingest-job`, branch `main` (the only branch), commit `0aae10b` (merge of PR #20 *gridding-subselection*, 2026-09-03). 201 commits, 2025-09 → 2026-09. About 7.8k lines. Every file in `src/`, `.maap/` and `test/` was read, along with the docs and `debug.txt`.

## 1. What the system does

It turns Earth-science inputs (DAAC granules, S3 NetCDF, Zarr, GeoPackage) into:
- Cloud-Optimized GeoTIFFs,
- STAC items in the CZDT MMGIS STAC API,
- WFS layers in GeoServer,
- product-available events in CMSS.

Everything runs as NASA MAAP DPS jobs. The science transforms live in a sibling repo, `czdt-iss-transformers`. This repo is the job wrapper around them: argument plumbing, orchestration, staging, and cataloging.

```mermaid
flowchart TD
  TRIG["CMR subscription / operator"] --> JOB["_job.json"]
  JOB -- jq --> RUN["run-*.sh"]
  RUN -- "route by zarr_config_url" --> PRE

  subgraph LP["czdt-iss-localized-pipeline (DPS job, 50 GB, 8 GB queue)"]
    PRE["preprocessor<br/>gridding / CBEFS / LIS"] --> LPY["localized_pipeline.py"]
    LPY --> STAGE["stage (CMR)"] --> N2Z["netcdf2zarr"] --> CONCAT["concat (optional)"] --> Z2C["zarr2cog"]
    Z2C --> OUT["output/*.tif + catalog.json"]
    OUT --> SUB["submit czdt-iss-catalog-job<br/>(parent_job_id = self)"]
  end

  subgraph CJ["czdt-iss-catalog-job (DPS job)"]
    WAIT["wait(parent)"] --> CAT["read catalog.json"] --> HREF["rewrite to s3:// hrefs"] --> UPS["MMGIS STAC upsert"] --> CMSS1["CMSS product-available event"]
  end

  SUB -- async --> WAIT
  TRIG -. "direct submission" .-> WAIT

  subgraph GP["GeoPackage branch"]
    GS3["GeoPackage on S3"] --> GS["GeoServer datastore / layer"] --> WFS["WFS URL"] --> CMSS2["CMSS event"]
  end
  RUN -- "GeoPackage input" --> GS3
```

## 2. Evolution (from git history)

| Period | Theme | Evidence |
|---|---|---|
| 2025-09 | Generic DPS-chained pipeline, GeoPackage publishing, catalog backoff fixes | `pipeline_generic.py`, "Create new file everytime for IASS gpkg" |
| 2025-10 → 11 | Gridding preprocessor, S3 folder input, transformers on `master` | "gridding preprocessor", "Add support for s3 folder input" |
| 2025-12 | **Localized pipeline** becomes the main path; CBEFS 4-collection split; MAAP init backoff (same day as `debug.txt` outage) | PRs #12–#16, commit `0cc6992` |
| 2026-07 | Catalog-job hardening: region-qualified S3 hrefs, OGC URI dedup, tests; maap-py pinned `<5`; catalog job v0.1.9 | PRs #17–#19 |
| 2026-08 → 09 | Variable subselection for gridding; job-tag propagation; roughly 15 "debug:" commits pushed to DPS to fix conda/maap-py | PR #20 |

The pattern: the team debugs by pushing commits and running them on DPS. That is slow and manual. It is exactly the loop an agent system with a knowledge bundle and dry-run computations can shorten.

## 3. Components

| Component | Purpose | Notes |
|---|---|---|
| `localized_pipeline.py` | current orchestrator | steps in-process; async catalog job |
| `pipeline_generic.py` | legacy orchestrator | one DPS job per step; hard-coded GeoServer IP |
| `preprocess_{lis,cbefs,gridding}_pipeline.py` | preprocess, then subprocess the localized pipeline | CBEFS overrides `collection_id` ×4 |
| `catalog_job.py` | STAC publication | exits 0 even if collections failed |
| `create_stac_items.py` | STAC API client | non-2xx on `bulk_items` is not raised |
| `geoserver_ingest.py` | GeoServer client + CLI | sleep/diff-based layer detection |
| `stage_from_daac.py` / `stage_from_ftp.py` | acquisition | FTP runner never uploads |
| `common_utils.py` | shared AWS/MAAP/CMSS/argparse utils | `detect_input_type` |
| `.maap/**` | DPS build/run/configs | routing by config filename lives in Bash |
| `test/` | 2 test files | covers only PR #17 fixes |

## 4. Findings

"Code-read" means the finding comes from reading the code; it was not reproduced on DPS. Each finding is a concept in `bundle/czdt-ingest/failures/` or `risks/`.

| # | Severity | Finding | Where |
|---|---|---|---|
| F1 | High | A failed or deleted parent job keeps the catalog job retrying up to `max_wait_time` (48 h). The outer `backoff.on_exception(Exception)` catches the `ValueError` that was meant to stop it. | `catalog_job.py:128-160, 424-431` |
| F2 | High | Silent publication failure. `upsert_collection_items` prints HTTP errors but doesn't raise, and `catalog_job` exits 0 even when `failed_collections` is non-empty. Job status alone can't prove a product is published. | `create_stac_items.py:131-160`, `catalog_job.py:466-481` |
| F3 | High | If catalog-job submission fails, the localized pipeline logs a warning and exits 0. The products exist but are never cataloged. | `localized_pipeline.py:398-404` |
| F4 | Medium | `enable_concat=true` does nothing with `steps=all`, because `get_enabled_steps` never includes `concat`. | `localized_pipeline.py:121-140` |
| F5 | Medium | Folder input (`s3://…/`) crashes the localized pipeline: steps is `None`, so `'stage' in None` raises TypeError. | `localized_pipeline.py:426-433` |
| F6 | Medium | Generic pipeline: a `failed` DPS status is treated as complete, and `deleted` is retried for 48 h. | `pipeline_generic.py:41-47` |
| F7 | Medium | CBEFS: a missing slice passes `None` to the subprocess after earlier slices are already published, leaving a partial publication. The user's `collection_id` is ignored. | `preprocess_cbefs_pipeline.py:151-200` |
| F8 | Medium | Existing collection: items are always upserted, whatever `--upsert` says. New collection: `insert` conflicts on re-runs. | `create_stac_items.py:99,122` |
| F9 | Medium | Unpinned `czdt-iss-transformers@master` at build time makes runs non-reproducible. maap-py gets uninstalled by conda and is patched by reinstalling it. | `.maap/localized-pipeline/build.sh` |
| F10 | Medium | Hard-coded values: GeoServer IP over HTTP, catalog-job version/queue, `maap-ops-workspace` bucket, CBEFS collection names. | several |
| F11 | Low | GeoServer layer detection uses sleeps and before/after diffs, and assumes success if verification throws. | `geoserver_ingest.py:340-481` |
| F12 | Low | The FTP ingest algorithm declares 10 inputs, but the runner passes 2 and nothing is uploaded or cataloged. | `.maap/run_ingest_from_ftp.sh` |
| F13 | Low | The standalone CBEFS runner forwards `$@` instead of parsing `_job.json`, so it's likely broken under DPS (plausible, not verified). | `.maap/cbefs-preprocessing/run-cbefs-preprocessing.sh` |
| F14 | Low | Gridding: `zarr_config_url` is required by the Python but not declared in the algorithm YAML. `--output-extent` help says commas, but the parser splits on spaces. | `preprocess_gridding_pipeline.py` |
| D1 | Docs | README, CLAUDE.md and PIPELINE_UPDATES.md reference `pipeline_daac.py`, `pipeline_netcdf.py`, `async_job.py`, `JobFailedException`, exit code 5 and `run_pipeline_from_daac.sh`. None of them exist. | docs |
| S1 | Hygiene | The committed `debug.txt` exposes internal service IPs/ports, job ids, secret names and a registry digest. | repo root |

## 5. What is manual today, and how hard it is to automate

| Manual activity | Knowledge needed | Automatable? |
|---|---|---|
| Pick the algorithm and config for a dataset | routing rules, dataset quirks | Yes for known datasets (deterministic `select-algorithm`) |
| Fill 20–35 DPS parameters | parameter dictionary, environment constants | Yes (`validate-job-params` catches F4/F5/F14 before submission) |
| Watch parent and catalog jobs | status semantics, silent failures F1–F3 | Yes (monitor rules) |
| Decide "is it published?" | STAC API check | Yes (`verify-stac-publication` + attester) |
| Re-catalog with upsert | F8, human policy | Yes, with a human gate |
| Triage failures | failure signatures, exit codes | Mostly: 12 signatures seeded, the rest escalated |
| Onboard a new dataset | NetCDF profiling, zarr config schema (in transformers repo) | Assisted; needs the transformers bundle |
| Fix build/env problems | conda/DPS internals | No, escalate to developers |

## 6. Upstream code fixes recommended (small, high-leverage)

1. `catalog_job.py`: add `giveup=lambda e: isinstance(e, ValueError)` to the outer backoff (F1). Exit non-zero when `failed_collections` is non-empty (F2).
2. `create_stac_items.upsert_collection_items`: `raise_for_status()`, and return success so callers count correctly (F2).
3. `localized_pipeline.submit_catalog_job`: fail the job (exit 7) when submission fails (F3). Read the catalog version from config.
4. `get_enabled_steps`: include `concat` when `enable_concat`; handle `s3_folder` (F4, F5).
5. Pin transformers to a tag in `build.sh` (F9). Delete `debug.txt` and add it to `.gitignore` (S1). Fix the docs (D1).

With these five fixes, most of the agents' "silent failure" logic becomes a plain exit-code check.
