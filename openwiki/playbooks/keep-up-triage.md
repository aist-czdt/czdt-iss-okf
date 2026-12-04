---
type: Playbook
title: Triage a variable that has stopped updating
description: The order in which to check the catalog, the upstream archive and the job history when an essential variable's keep-up collection falls behind, and which failure mode each result points to.
tags: [playbook, keep-up, triage, stac, cmr, dps]
sources:
  - { title: "Keep-up stall investigations, 2026-11-20 and 2026-11-24", resource: "evidence:SR-2026-11-20-01" }
  - { title: "Catalog writes that completed without writing, 2026-09-28", resource: "evidence:SR-2026-09-28-01" }
generated: { by: czdt-okf-author/claude-fable-5-2, at: 2026-12-04T00:00:00Z }
verified:
  - { by: "human:bsatoriu", at: 2026-12-04T00:00:00Z }
status: stable
relations:
  - { predicate: reads, target: /essential-variables/index.md }
  - { predicate: reads, target: /services/mmgis-stac-api.md }
  - { predicate: reads, target: /services/cmr.md }
  - { predicate: reads, target: /services/maap-dps.md }
  - { predicate: uses, target: /computations/verify-ev-onboarded.md }
  - { predicate: routes_to, target: /failures/catalog-queue-starved.md }
  - { predicate: routes_to, target: /failures/stac-write-rejected-http-200.md }
  - { predicate: then_runs, target: /playbooks/triage-failed-job.md }
---

# Triage a variable that has stopped updating

Use this when an essential variable that normally updates by itself has stopped receiving new data. [Triage a failed job](./triage-failed-job.md) starts from one job. This playbook starts from a variable and finds out whether there is a job to look at.

## When to start

* A keep-up layer on the variable's [essential variable page](../essential-variables/index.md) trails by more than its `max_lag_days` (7 days, or 60 for MERRA-2).
* Or someone reports that a map layer or time series has stopped moving.

Lag differs by source, so compare with the variable's own normal. Seen in November 2026: about 3 hours for PACE near-real-time products, 2 to 3 days for SWOT Level 2 sea surface height, and 2 days for MUR sea surface temperature.

If several variables fell behind at about the same time, expect a shared cause (the catalog queue or the catalog host) and go to step 3 after a quick step 1.

## What you need

* The catalog token in `CZDT_STAC_TOKEN`. Reads need it; see [MMGIS STAC API](../services/mmgis-stac-api.md).
* A way to see the team's jobs on MAAP; see [MAAP DPS](../services/maap-dps.md).
* If a team member without operator access needs to perform step 3, use the MAAP console's batch search to find the batch by name.

## Steps

Work through the three sources in this order. Each answer tells you whether the problem is in the catalog, upstream, or in the jobs.

1. **Check the catalog.** Ask for the newest item of the keep-up collection:

   ```
   curl -s -H "Authorization: Bearer $CZDT_STAC_TOKEN" \
     "https://iss.czdt.smce.nasa.gov/stac/search?collections=<collection id>&sortby=-datetime&limit=1"
   ```

   Note the item's datetime and the source granule it names. An HTML answer means the token is missing or wrong, not that the catalog is empty. To check every keep-up collection of one variable at once, run [verify-ev-onboarded](../computations/verify-ev-onboarded.md) and read its `current` check. That check allows each layer its `max_lag_days`, which is 7 days for most layers, so it passes a stall of a day or two on a fast source such as PACE. For those, compare the newest item's datetime with the source's normal lag yourself.

2. **Check the upstream archive.** Ask CMR for the newest granules of the layer's `source_concept` over the CZDT domain:

   ```
   curl -s "https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id=<source_concept>&bounding_box=-82.506,22.820,-66.727,45.315&sort_key=-start_date&page_size=5"
   ```

   If CMR has no granule newer than the newest catalog item, the stall is upstream. Report that and stop: nothing is wrong with the pipeline.

3. **Check the job history.** If CMR has newer granules, find the jobs for them. Each granule gets one [localized pipeline](../pipelines/localized-pipeline.md) job from the [CMR subscriber](../services/cmr-subscriber.md), and that job submits one [catalog job](../pipelines/catalog-job.md). Match what you see to one of these:

   | What you see | What it means | Go to |
   |---|---|---|
   | No pipeline job for the new granules | The subscription did not fire | The owner of the [CMR subscriber](../services/cmr-subscriber.md) |
   | Pipeline jobs completed; catalog jobs queued, none started | The shared catalog queue has no free worker | [Catalog queue starved](../failures/catalog-queue-starved.md) |
   | Catalog jobs completed; the catalog has no new item | The catalog rejected the write and the job did not notice | [STAC write rejected with HTTP 200](../failures/stac-write-rejected-http-200.md) |
   | Jobs failed | Read the job's error | [Triage a failed job](./triage-failed-job.md) |

   For failed catalog jobs, first check the `mmgis_host` the job was given. It must be `https://iss.czdt.smce.nasa.gov`. After the catalog host moved on 2026-11-19, every job that still passed the old direct address failed with connect timeouts.

4. **Confirm in the catalog.** After the fix, repeat step 1. A completed job is not proof of a write. Only a newer item in the catalog is.

## What to report

State the variable and collection, the datetime of the newest catalog item, the newest granule in CMR, which row of the table matched, and the failure mode you followed.

## Notes

* PACE catalog extents can look newer than they are. Night-side granules outside the domain are sometimes cataloged, so judge PACE freshness by the last daytime pass, between about 16:00 and 19:00 UTC.
* Step 2 works only for sources that are in CMR. Workflow outputs such as the LIS products reach the pipeline another way, and this bundle does not yet say how to check their upstream.
* When step 2 cannot be done because the source is not in CMR, ask a CZDT operator for guidance.

## To confirm in review

* Is the bounding box in step 2 the one the team uses for the CZDT domain?

<!-- review:generated -->
## Review state

**Reviewed by a person.** Reviewed by bsatoriu on 2026-12-04. Drafted by `czdt-okf-author/claude-fable-5-2` on 2026-12-04.
<!-- /review:generated -->
