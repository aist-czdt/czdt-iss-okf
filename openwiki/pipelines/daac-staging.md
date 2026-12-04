---
type: Pipeline
title: DAAC staging
description: Searches CMR (cmr.earthdata.nasa.gov) for a granule by readable name within a collection, downloads its first OnlineAccessURL via maap-py, and (standalone) uploads to S3 under <prefix>/<collection>/<file>.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/src/stage_from_daac.py
tags: [pipeline, staging, cmr]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: registered_as, target: /algorithms/czdt-iss-ingest.md }
  - { predicate: implements, target: /steps/stage.md }
  - { predicate: reads_from, target: /services/cmr.md }
  - { predicate: writes_to, target: /services/aws-s3.md }
---

# DAAC staging

* Search: `maap.searchGranule(cmr_host="cmr.earthdata.nasa.gov", concept_id=collection_id, readable_granule_name=granule_id, limit=2)`. More than one hit → warning, first one used (ambiguity is silent).
* Download: `OnlineAccessURLs.OnlineAccessURL[0].URL` → `maap.downloadGranule`. Assumes URL 0 is the data file (not a `.xml`/`.md5`).
* Upload key: `<s3_prefix>/<collection_id>/<filename>`; role assumed via STS if `role_arn`.
* Exit codes: 2 not found, 3 download, 4 upload, 5 file, 6 value, 7 runtime, 1 other.
* The localized and gridding pipelines import `search_and_download_granule` and skip the upload.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
