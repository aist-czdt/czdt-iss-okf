---
type: Failure Mode
title: Region-qualified S3 href not converted
description: Before PR #17, https://bucket.s3.us-west-2.amazonaws.com/... hrefs were not converted to s3:// (convert returned None and overwrote the href), and OGC URIs were duplicated per asset.
tags: [failure, fixed]
signature: "Could not convert asset href to s3 URI"
remediation: escalate
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/pull/17 }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/test/test_catalog_job_fixes.py }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: deprecated
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: affects, target: /services/aws-s3.md }
---

# Region-qualified S3 href not converted

Fixed in catalog job ≥ v0.1.8, covered by `test/test_catalog_job_fixes.py`. If this signature reappears, the pipeline is submitting an old catalog-job version.
The legacy generic pipeline still has the pre-fix pattern (assigns `None` href if conversion fails, duplicates OGC URIs per asset).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
