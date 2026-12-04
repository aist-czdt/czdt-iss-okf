---
type: External Service
title: AWS S3
description: Storage for inputs, zarr/gridding configs, DPS outputs (maap-ops-workspace) and target buckets; region auto-detected per bucket.
tags: [service, storage, aws]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/daac-staging.md }
  - { predicate: has_failure_mode, target: /failures/s3-href-region.md }
---

# AWS S3

* Region via `head_bucket` → `x-amz-bucket-region`; role via STS `assume_role` session `czdt-iss-session-<pid>`.
* URL forms handled: `s3://bucket/key`, `s3://s3-<region>.amazonaws.com:port/bucket/key`, virtual-hosted and path-style HTTPS (region-qualified since PR #17).
* DPS output discovery lists the job's output prefix; Zarr stores are detected by *directory* names ending `.zarr`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
