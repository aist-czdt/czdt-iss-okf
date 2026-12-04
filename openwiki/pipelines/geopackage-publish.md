---
type: Pipeline
title: GeoPackage publish to GeoServer
description: Downloads a .gpkg from S3, creates a GeoPackage datastore in GeoServer workspace czdt, renames the auto-published layer to the file stem, and reports WFS GetFeature URLs to CMSS.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/geoserver_ingest.py
tags: [pipeline, vector, geoserver, wfs]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: writes_to, target: /services/geoserver.md }
  - { predicate: consumes, target: /formats/geopackage.md }
  - { predicate: reads_secret, target: /services/maap-secrets.md }
  - { predicate: has_failure_mode, target: /failures/geoserver-layer-name-drift.md }
---

# GeoPackage publish

* Input type `s3_gpkg` (URL ends `.gpkg`). Local name `output/ondemand_<YYYYmmddHHMMSS>_<file>` (timestamped so each run makes a new datastore — commit "Create new file everytime for IASS gpkg").
* GeoServer user `ingest`, password from MAAP secret `geoserver_secret`, workspace `czdt`.
* Host: localized pipeline requires `--geoserver-host`; generic pipeline uses a hard-coded IP ([risk](../risks/hardcoded-endpoints.md)).
* Layer detection = diff of layer list before/after datastore creation with sleeps of 1 s and 3 s, then REST PUT to rename the featureType. If verification throws, it **assumes success**.
* WFS URL reported: `<host>/czdt/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=czdt:<layer>&outputFormat=application/json&maxFeatures=10000`.
* No STAC item is created for vector products — they are notified to CMSS only.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
