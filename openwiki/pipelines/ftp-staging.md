---
type: Pipeline
title: FTP staging
description: Logs in anonymously to an FTP server, lists /composite, downloads files whose names contain the area-of-interest keyword.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/stage_from_ftp.py
tags: [pipeline, staging, ftp]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: registered_as, target: /algorithms/czdt-ftp-ingest.md }
  - { predicate: implements, target: /steps/stage.md }
  - { predicate: has_risk, target: /risks/documentation-drift.md }
---

# FTP staging

* Path `/composite` hard-coded; example server in config: `floodlight.ssec.wisc.edu`.
* Match rule: every keyword in `[area_of_interest, "."]` is a substring of the LIST filename.
* **Download only.** The algorithm config declares `s3_bucket`, `role_arn`, `mmgis_host`, `overwrite_existing`, … but `run_ingest_from_ftp.sh` passes only `ftp_server` and `area_of_interest`; nothing is uploaded or cataloged. Treat as incomplete.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
