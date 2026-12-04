---
type: External Service
title: MMGIS STAC API
description: CZDT's STAC API behind MMGIS; target of collection upserts and bulk item inserts.
tags: [service, stac, catalog]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/catalog-job.md }
  - { predicate: reads_secret, target: /services/maap-secrets.md }
  - { predicate: checked_by, target: /computations/verify-stac-publication.md }
---

# MMGIS STAC API

Endpoints (Bearer token = MAAP secret `titiler_token_secret_name`):

| method | path | use |
|---|---|---|
| GET | `/stac/collections/{id}` | existence check (non-200 ⇒ treated as absent) |
| POST | `/stac/collections` | create |
| PUT | `/stac/collections/{id}` | update temporal extent (links cleared first to avoid duplicates) |
| POST | `/stac/collections/{id}/bulk_items` | body `{"items": {id: item}, "method": "insert"|"upsert"}` |

Item URL convention reported to CMSS: `<mmgis_host>/stac/collections/<cid>/items/<item_id>`.
Read endpoints for verification (standard STAC API): `GET /stac/collections/{id}/items/{item_id}`.

Reads need the Bearer token too (checked 2026-12-03). Without it the API answers with the MMGIS login page and HTTP 200, so a status code alone does not show that a read worked: check that the body is JSON.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
