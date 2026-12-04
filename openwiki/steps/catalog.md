---
type: Pipeline Step
title: catalog
description: Publish the zarr2cog catalog.json to the MMGIS STAC API and send CMSS product-available notifications.
tags: [step, publish]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: implemented_by, target: /pipelines/catalog-job.md }
  - { predicate: consumes, target: /formats/stac.md }
  - { predicate: writes_to, target: /services/mmgis-stac-api.md }
  - { predicate: reports_to, target: /services/cmss-logger.md }
---

# catalog

In the localized pipeline this step only **submits** the [catalog job](../pipelines/catalog-job.md); the actual publication happens after the parent DPS job succeeds. "Pipeline job succeeded" therefore does **not** mean "product is discoverable" — completion must be judged on the catalog job plus an API check.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
