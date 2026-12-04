---
type: External Service
title: NASA CMR
description: Common Metadata Repository at cmr.earthdata.nasa.gov, used (via maap-py) to resolve granule readable names to download URLs.
resource: https://cmr.earthdata.nasa.gov
tags: [service, metadata]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/daac-staging.md }
  - { predicate: used_by, target: /agents/intake.md }
  - { predicate: listened_to_by, target: /services/cmr-subscriber.md }
---

# NASA CMR

Collection concept ids look like `C3620139643-OB_CLOUD` (provider suffix). The catalog-job tag default `CMR_subscriber_ingest_<concept_id>` indicates jobs are triggered by a CMR subscription service outside this repo — the natural event source for an automated intake agent. That service is the [CMR subscriber](./cmr-subscriber.md).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
