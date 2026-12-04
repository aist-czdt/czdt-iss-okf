---
type: External Service
title: MAAP secrets
description: MAAP user secrets store; holds the STAC API token and GeoServer password.
tags: [service, secrets]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/catalog-job.md }
---

# MAAP secrets

Known secret names: `czdt_titiler_token` (value of `titiler_token_secret_name` in observed runs), `geoserver_secret`.
Agents must reference secrets **by name only**; never write secret values into run records or this bundle.
