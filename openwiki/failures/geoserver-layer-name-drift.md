---
type: Failure Mode
title: GeoServer layer name drift
description: Layer auto-publish detection relies on sleeps and before/after diffs; on slow servers or concurrent uploads the wrong layer is renamed or success is assumed.
tags: [failure, geoserver, race, code-read]
signature: "Could not verify auto-published layers|Failed to rename layer|auto-incremented the name"
remediation: escalate
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/geoserver_ingest.py#L340-L481" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/geopackage-publish.md }
---

# GeoServer layer name drift

Verification: GET the reported WFS URL with `maxFeatures=1` and confirm a FeatureCollection with ≥1 feature. Serialize GeoPackage jobs (one at a time per workspace) in the job runner to avoid the concurrent diff race.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
