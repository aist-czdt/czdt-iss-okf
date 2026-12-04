---
type: Pipeline
title: STAC concat (rolling window → SDAP)
description: Reads the zarr assets of one pgSTAC collection over a date window, concatenates them with the CZDT_ZARR_CONCAT PGE, and re-registers the result as an SDAP dataset — the path behind every EV's rolling time series.
resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/stac_cat.py
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/stac_cat.py }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/.maap/run_stac_concat.sh }
tags: [pipeline, sdap, zarr, concat, keep-up, code-read]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
stale_after: 2027-02-05T00:00:00Z
relations:
  - { predicate: reads, target: /services/mmgis-stac-api.md }
  - { predicate: consumes, target: /formats/zarr.md }
  - { predicate: runs_step, target: /steps/concat.md }
  - { predicate: reads_secret, target: /services/maap-secrets.md }
  - { predicate: submits_to, target: /services/maap-dps.md }
  - { predicate: serves, target: /essential-variables/index.md }
  - { predicate: has_failure_mode, target: /failures/maap-api-connection-refused.md }
---

# STAC concat

Added upstream in PR #11 (`stac-cat`, merged into `main` before 3e88ee6). The CZDT team uses it to keep at least a **31-day rolling window** of every essential variable in SDAP. Agents read time series through SDAP rather than computing their own (CZDT meetings 2026-10-19 and 2026-11-05).

## Flow (`src/stac_cat.py`)

1. Open `<mmgis_host>/stac/` with pystac-client. Search `stac_collection` between `start_date` and `end_date`, or over the last `days_back` days. `--days-back` excludes absolute dates.
2. Collect each item's `zarr` asset href (the analysis copy; the `asset` COG is not used).
3. With 0 zarrs, stop. With exactly 1, skip the concat unless `force_concat`; use it when the source zarr version differs from `zarr_version`.
4. Write a manifest of the zarr URLs to `s3://maap-ops-workspace/<user>/zarr_concat_manifests/<id>.json`.
5. Submit DPS `CZDT_ZARR_CONCAT` at **version `concat-cb`**. Upstream's TODO: "Temp using PGE version to subset to Chesapeake", so the concatenated window is clipped to the Chesapeake box whatever the source extent. Parameters: `config=zarr_config_url`, `zarr_manifest`, `zarr_access=mount`, `duration=none`, `zarr_version`, `output=concat.<id>.zarr`. Wait for completion.
6. Take the job's `.zarr` output. If SDAP already lists `sdap_collection`, `GET <sdap>/datasets/remove?name=…`, then `POST <sdap>/datasets/add` with `path=<zarr>`.
7. Confirm with `GET <sdap>/list?nocached=true` that the name is now listed. Otherwise raise.

## Behaviours an agent must know

* **Replace, not append.** Every run deletes and re-adds the SDAP dataset, so between steps 6 and 7 the time series is briefly absent. Schedule runs off-peak, and never run two for the same `sdap_collection` at once.
* A source collection with a wrong spatial extent is still searched correctly: the search is not bbox-filtered. The Chesapeake clip in `concat-cb` decides the output domain.
* Coordinates come from the zarr config's `time_coord/lat_coord/lon_coord` when present (`_get_coords_from_config`); otherwise `time/lat/lon`.
* SSL: GET/POST fall back to `verify=False` with a warning on `SSLError`. Upstream flags this as something to fix.
* Only collections whose items carry a `zarr` asset can be concatenated.

## Parameters (`_job.json` → `run_stac_concat.sh`)

| param | req | default | notes |
|---|---|---|---|
| mmgis_host | yes | — | STAC base |
| titiler_token_secret_name | yes | — | MAAP secret name |
| job_queue | yes | — | queue for the concat PGE |
| zarr_config_url | yes | — | passed to the PGE as `config` |
| stac_collection | yes | — | source pgSTAC collection id |
| sdap_collection | yes | — | SDAP dataset shortName to (re)create |
| sdap_base_url | yes | — | SDAP root (`/list`, `/datasets/add`, `/datasets/remove`) |
| variable | yes | — | variable in the zarr |
| start_date / end_date | one-of | 1970-01-01T00:00:00Z / 2999-12-31T23:59:59Z | ISO |
| days_back | one-of | — | rolling window; `31` for the EV keep-up target |
| zarr_version | no | 3 | 2 or 3 |
| force_concat | no | false | concat even a single zarr |
| maap_host | no | api.maap-project.org | |

The DPS registration YAML for this runner is not in `.maap/sample-algo-configs/` at 3e88ee6. Get the registered algorithm id and version from MAAP before submitting.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it. Check it again after 2027-02-05.
<!-- /review:generated -->
