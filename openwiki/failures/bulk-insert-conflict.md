---
type: Failure Mode
title: bulk_items insert conflict
description: Cataloging a brand-new collection id whose items already exist (re-run) with method=insert returns a conflict; items are not updated.
tags: [failure, catalog, stac]
signature: "Failed to create collection items for .*: (409|4\\d\\d)|ConflictError"
remediation: auto_fix
gate: human
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/create_stac_items.py }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: remediated_by, target: /playbooks/rerun-catalog-with-upsert.md }
---

# bulk_items insert conflict

Code prints the hint itself: *"The bulk insert may fail with a ConflictError if any item already exists. Consider using the --upsert flag"*.
Nuance: when the collection **already exists**, `upsert_collection` passes `True` for items regardless of the flag — so conflicts only occur on the create-collection path (e.g. collection deleted but items remain, or a collection POST that returned 2xx while a prior run's items exist).
Fix: [re-run catalog with upsert](../playbooks/rerun-catalog-with-upsert.md) after human approval.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
