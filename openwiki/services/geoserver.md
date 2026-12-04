---
type: External Service
title: GeoServer
description: GeoServer instance hosting CZDT vector layers in workspace czdt, managed via geoserver-rest 2.9.1.
tags: [service, vector, ogc]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /pipelines/geopackage-publish.md }
  - { predicate: has_risk, target: /risks/hardcoded-endpoints.md }
---

# GeoServer

Workspace `czdt`, user `ingest`, password secret `geoserver_secret`. `geoserver_ingest.py` is also a CLI (create-workspace, upload-shapefile, upload-geopackage, create-postgis-store, list-*). CLI defaults are `admin/geoserver` — never use defaults against a shared server.
