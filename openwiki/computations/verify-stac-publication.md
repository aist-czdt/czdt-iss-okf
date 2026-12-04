---
type: Attested Computation
title: verify-stac-publication
description: For every item in a catalog.json, GET it from the STAC API and compare asset hrefs (after s3:// normalisation); ok only if none missing or mismatched.
runtime: python
parameters:
  - { name: catalog_json, type: path, required: true }
  - { name: mmgis_host, type: url, required: true }
  - { name: token_env, type: string, required: false, default: CZDT_STAC_TOKEN }
computation: /references/computations/verify_stac_publication.py
executor:
  resource: /references/skills/run-python-computation.md
  receipt: [computation, catalog_sha256, checked, missing, mismatched, ok, checked_at]
attester:
  resource: /references/attesters/attest_stac_receipt.py
tags: [computation, verification, stac]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: detects, target: /failures/silent-item-ingest-failure.md }
  - { predicate: checks, target: /services/mmgis-stac-api.md }
  - { predicate: gates, target: /playbooks/rerun-catalog-with-upsert.md }
---

# verify-stac-publication

```
CZDT_STAC_TOKEN=<fetched from MAAP secret by name> \
python references/computations/verify_stac_publication.py --catalog-json catalog.json --mmgis-host https://<host>
```
The token is read from the environment and never written to the receipt.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
