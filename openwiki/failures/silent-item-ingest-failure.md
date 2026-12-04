---
type: Failure Mode
title: Silent item ingest failure
description: upsert_collection_items prints non-2xx responses but does not raise, so the catalog job counts the collection as ingested and exits 0.
tags: [failure, silent, catalog, code-read]
signature: "Failed to create collection items for .*: \\d{3}"
remediation: auto_fix
gate: human
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/create_stac_items.py#L131-L160" }
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/catalog_job.py#L466-L481" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: deprecated
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: detected_by, target: /computations/verify-stac-publication.md }
  - { predicate: remediated_by, target: /playbooks/rerun-catalog-with-upsert.md }
---

# Silent item ingest failure

This is the main reason job status alone cannot be trusted: completion must be decided by [verify-stac-publication](../computations/verify-stac-publication.md). CMSS still receives a product event listing item URLs that may 404.

## Upstream status (3e88ee6): mitigated

STAC calls go through `_stac_send` with retries and `raise_for_status`. A failed collection is added to `failed_collections`, and the catalog job then **exits 1** ("Catalog job failed STAC operations - review logs"). The CMSS product notification is still assembled for every collection. Job status is now meaningful, but [verify-stac-publication](../computations/verify-stac-publication.md) remains the proof that items are live. (https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/catalog_job.py)

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
