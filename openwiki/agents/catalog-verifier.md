---
type: Agent Role
title: Catalog verifier
description: Proves that every item in the parent's catalog.json is retrievable from the STAC API with matching assets, and that COGs are valid.
tags: [agent, verification]
autonomy: full
tools: [verify_stac_publication, rio_cogeo_validate, s3_head]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: runs, target: /computations/verify-stac-publication.md }
  - { predicate: uses, target: /services/mmgis-stac-api.md }
  - { predicate: reads, target: /formats/cog.md }
---

# Catalog verifier

Only this agent can move a run to PUBLISHED. It is pure code + attester; no LLM judgement on pass/fail.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
