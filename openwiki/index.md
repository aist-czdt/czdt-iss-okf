---
okf_version: "0.2"
type: Bundle Index
title: CZDT ISS Ingest — Knowledge Bundle
description: What a person needs to know to onboard a new CZDT essential variable and to keep the existing ones updating, written so agents can assist with both. Covers the CZDT ISS ingest job on NASA MAAP DPS.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/tree/3e88ee6
tags: [czdt, maap, dps, ingest, stac, cog, zarr, sdap, essential-variables, okf]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
stale_after: 2027-02-05T00:00:00Z
---

# CZDT ISS Ingest — Knowledge Bundle

Source snapshot: `main` @ `3e88ee6` (2026-09-24; PRs #11 *stac-cat*, #21-#23 since the first snapshot `0aae10b`). Concepts updated for 3e88ee6 cite it; older `resource` links that pin `0aae10b` still describe code that did not change.

The [essential variables](./essential-variables/index.md) are generated from the pgSTAC catalog by `tools/ev_scaffold.py`.

Start with [what this bundle is for](./system/automation-goal.md) and [the system](./system/czdt-iss-ingest-job.md).
To *do* something, go to [Playbooks](./playbooks/index.md) first.

What people said in meetings and interviews is kept in a private evidence repository (`czdt-iss-okf-evidence`). Pages here cite it by record id, for example `evidence:ER-2026-11-06-01`, and carry no speaker names.

## Sections

* [System](./system/czdt-iss-ingest-job.md) - What the repository is, how it is deployed, and the target end state.
* [Pipelines](./pipelines/index.md) - The nine end-to-end entry points (localized, generic, LIS/CBEFS/gridding preprocessors, catalog job, staging, GeoPackage).
* [Pipeline steps](./steps/index.md) - The atomic stages: stage → netcdf2zarr → concat → zarr2cog → catalog.
* [DPS algorithms](./algorithms/index.md) - Registered MAAP algorithms, their versions, queues and inputs.
* [Parameters & rules](./parameters/index.md) - Canonical job parameter dictionary, routing rules, exit codes.
* [Services](./services/index.md) - MAAP DPS, CMR, S3, MMGIS STAC API, CMSS logger, GeoServer, MAAP secrets.
* [Data formats](./formats/index.md) - NetCDF, Zarr, COG, STAC, GeoPackage.
* [Datasets](./datasets/index.md) - Dataset families with known handling (LIS, CBEFS, PACE/SWOT gridding, OB_CLOUD).
* [Essential variables](./essential-variables/index.md) - Every EV with a pgSTAC collection or a GIBS picture: its collections, their keep-up state, and the CMR product + route behind each GIBS picture.
* [Playbooks](./playbooks/index.md) - Procedures the team performs, written so a person can follow them and an agent can assist.
* [Failure modes](./failures/index.md) - Known failure signatures, root causes (from reading code/logs) and remediations.
* [Risks](./risks/index.md) - Documentation drift, hard-coded endpoints, secrets hygiene.
* [Agent roles](./agents/index.md) - A proposed multi-agent design. Not built, and not reviewed knowledge of how CZDT works.
* [Attested computations](./computations/index.md) - Deterministic checks agents must run and attach receipts for.
