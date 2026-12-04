---
type: Failure Mode
title: Catalog queue starved
description: Pipeline jobs complete but their catalog jobs sit queued, because the one DPS queue that every catalog job shares has no free worker; several variables fall behind at once.
tags: [failure, keep-up, queue, dps, catalog]
remediation: escalate
gate: human
sources:
  - { title: "Keep-up stall investigations, 2026-11-20 and 2026-11-24", resource: "evidence:SR-2026-11-20-01" }
  - { title: "The localized pipeline submits its catalog job to a fixed queue", resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/localized_pipeline.py#L478-L490" }
  - { title: "STAC concat submits a child job and waits for it", resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/stac_cat.py#L213-L239" }
generated: { by: czdt-okf-author/claude-fable-5-2, at: 2026-12-04T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: affects, target: /pipelines/stac-concat.md }
  - { predicate: affects, target: /essential-variables/index.md }
  - { predicate: caused_by, target: /services/maap-dps.md }
  - { predicate: detected_by, target: /playbooks/keep-up-triage.md }
---

# Catalog queue starved

## Signature

Several variables fall behind at the same time. Their pipeline jobs complete, but the catalog jobs those pipelines submit stay queued and none starts. Nothing new reaches the catalog.

There is no log line to match, because the jobs that would write one never start. The sign is in the job list: queued catalog jobs with no start time.

## Why one queue stops everything

The [localized pipeline](../pipelines/localized-pipeline.md) submits every [catalog job](../pipelines/catalog-job.md) to the queue `maap-dps-czdt-worker-8gb`, whatever queue the pipeline job itself ran on. The queue name is fixed in the code.

As of November 2026 that queue also ran the sea surface temperature pipeline jobs and the scheduled [STAC concat](../pipelines/stac-concat.md) jobs, a batch every 6 hours. The SWOT and PACE pipeline jobs ran on a larger queue, so they kept completing while their catalog jobs waited.

## Causes seen

1. **The worker group cannot scale (2026-11-20).** The maximum size of the worker group behind the queue had been set to zero during a manual change to several worker groups, so no worker could start. The queue started no job for about 22 hours. SWOT sea surface height and PACE fell behind.
2. **Waiting parents hold every worker (2026-11-24).** Each STAC concat job submits a child job to the queue named in its `job_queue` parameter and holds its own worker until the child finishes. The scheduled runs named a queue shared with other MAAP projects. Another project had filled that queue, so the children did not start and the parents held every CZDT worker.

## How to tell them apart

Look at how many workers the queue has and what they are running.

* No workers at all: cause 1. Check the worker group's maximum size, then its change history.
* Workers all running STAC concat jobs for hours, with their child jobs queued on the shared queue: cause 2.

## Remediation

Both need a MAAP operator, so escalate with what you found.

* Cause 1: the operator restores the group's maximum size. The queue then drains in the order the jobs were submitted, so the catalog catches up without resubmitting.
* Cause 2: wait for the shared queue to clear, or have the waiting parent jobs stopped. Do not raise the maximum size. It only lets more parents start and wait.

Afterwards, confirm in the catalog as in step 4 of [triage a variable that has stopped updating](../playbooks/keep-up-triage.md).

## To confirm in review

* Do the SWOT and PACE pipeline jobs still run on a different queue from their catalog jobs?
* Has the scheduled STAC concat's `job_queue` changed since 2026-11-24?

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-fable-5-2` on 2026-12-04; nobody has checked it.
<!-- /review:generated -->
