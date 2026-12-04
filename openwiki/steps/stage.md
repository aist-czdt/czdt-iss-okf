---
type: Pipeline Step
title: stage
description: Acquire input data locally — from CMR/DAAC by granule id, from FTP by keyword, or directly from S3.
tags: [step]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: implemented_by, target: /pipelines/daac-staging.md }
  - { predicate: implemented_by, target: /pipelines/ftp-staging.md }
  - { predicate: precedes, target: /steps/netcdf2zarr.md }
  - { predicate: produces, target: /formats/netcdf.md }
---

# stage

Inputs: `granule_id` + `collection_id` (DAAC) **or** `input_s3` **or** `input_netcdf` (local/HTTP/S3) — mutually exclusive in argparse.
Output: local file under `local_download_path` (default `output`).
Pre-check an agent can run cheaply: CMR granule search returns exactly 1 hit and the first OnlineAccessURL is a `.nc`/`.nc4`/`.h5` data file.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
