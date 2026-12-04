---
type: Pipeline
title: Catalog job
description: Separate DPS job that waits for a parent job to finish, fetches its catalog.json, normalises asset hrefs to s3:// URIs, upserts collections/items to the MMGIS STAC API, and notifies CMSS.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/catalog_job.py
tags: [pipeline, catalog, stac]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-catalog-job.md }
  - { predicate: implements, target: /steps/catalog.md }
  - { predicate: writes_to, target: /services/mmgis-stac-api.md }
  - { predicate: reads_secret, target: /services/maap-secrets.md }
  - { predicate: reports_to, target: /services/cmss-logger.md }
  - { predicate: has_failure_mode, target: /failures/failed-parent-retried-48h.md }
  - { predicate: has_failure_mode, target: /failures/bulk-insert-conflict.md }
  - { predicate: has_failure_mode, target: /failures/silent-item-ingest-failure.md }
  - { predicate: has_failure_mode, target: /failures/no-catalog-json.md }
  - { predicate: has_failure_mode, target: /failures/maap-api-connection-refused.md }
  - { predicate: has_failure_mode, target: /failures/s3-href-region.md }
  - { predicate: verified_by, target: /computations/verify-stac-publication.md }
  - { predicate: has_failure_mode, target: /failures/collection-extent-mismatch.md }
  - { predicate: has_failure_mode, target: /failures/stac-non-finite-values.md }
---

# Catalog job

## Flow

1. `maap.getJob(parent_job_id)`; poll status with exponential backoff (max 64 s, max 172 800 s).
2. `get_dps_output([parent], "catalog.json")` → presigned URL → `pystac.Catalog`.
3. `process_catalog_items`: convert `https://<bucket>.s3[.<region>].amazonaws.com/...` hrefs to `s3://` (fixed for region-qualified URLs in PR #17).
4. Token from MAAP secret `titiler_token_secret_name`.
5. For each collection: `upsert_collection` → GET `/stac/collections/{id}`; if exists, PUT with merged temporal extent and **forced item upsert**; else POST collection then `bulk_items` with `method=insert|upsert`.
6. `cmss_product_available({concept_id, ogc:[item URLs], uris:[asset hrefs], job_id: parent})`.

## Behaviours an agent must know

* **Since 3e88ee6 (v0.2.5) the exit code is 1 if any collection failed.** Older versions exited 0 and showed failures only in the printed summary (`Failed collections: N`). Either way, verify against the API ([computation](../computations/verify-stac-publication.md)).
* The pipelines submit catalog job `v0.2.5` by default (`CATALOG_JOB_VERSION` in `localized_pipeline.py`). The optional input `catalog_job_version` overrides it per job, so a catalog fix can ship without rebuilding every pipeline.
* An existing collection keeps its stored **spatial** extent (clamped to ±180/±90); only the temporal extent is merged ([failure](../failures/collection-extent-mismatch.md)).
* inf/nan in descriptive fields are dropped with a warning; in bbox/geometry/extent they fail the collection ([failure](../failures/stac-non-finite-values.md)).
* Existing collection ⇒ items are always upserted regardless of `--upsert`; new collection ⇒ `insert` unless `--upsert`, which conflicts on re-runs ([failure](../failures/bulk-insert-conflict.md)).
* Only the asset keyed `asset` is reported in `uris`.
* Before v0.2.5 a failed parent did not fail fast ([failure](../failures/failed-parent-retried-48h.md), fixed in PR #23).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
