---
type: DPS Algorithm
title: czdt-iss-ingest
description: DAAC granule staging algorithm (version main) — CMR search, download, upload to S3.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/.maap/sample-algo-configs/CZDT_granule_ingest.yml
tags: [algorithm, staging]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: runs, target: /pipelines/daac-staging.md }
---

# czdt-iss-ingest

Positional runner (`run_ingest_from_daac.sh $1..$5`): granule_id, collection_id, s3_bucket, s3_prefix, role_arn. `local_download_path` is declared but not passed (defaults to `output`).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
