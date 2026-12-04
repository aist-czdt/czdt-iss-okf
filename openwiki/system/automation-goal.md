---
type: Objective
title: What this bundle is for
description: The bundle holds what a person needs to know to onboard a new CZDT essential variable and to keep the existing ones updating, with every change reviewed by a person and written so agents can assist.
tags: [objective]
generated: { by: czdt-okf-author/claude-fable-5-2, at: 2026-12-03T00:00:00Z }
status: draft
relations:
  - { predicate: grounded_in, target: /index.md }
  - { predicate: supported_by, target: /playbooks/index.md }
  - { predicate: supported_by, target: /essential-variables/index.md }
---

# What this bundle is for

This bundle holds what a person needs to know to onboard a new CZDT essential variable and to keep the existing ones updating. Each change to the knowledge base is human reviewed, and written so agents can assist with both.

## The two jobs

* **Onboarding a new essential variable.** Start from [choose the pipeline](../playbooks/choose-pipeline.md), [onboard a new dataset](../playbooks/onboard-new-dataset.md), [onboard GIBS values](../playbooks/onboard-gibs-values.md) and [register a new algorithm version](../playbooks/register-algorithm-version.md).
* **Keeping the existing variables updating.** The [essential variables](../essential-variables/index.md) list each variable's collections and how far each trails today. When a variable stops updating, start from [triage a variable that has stopped updating](../playbooks/keep-up-triage.md). [verify-ev-onboarded](../computations/verify-ev-onboarded.md) checks one variable, and [triage a failed job](../playbooks/triage-failed-job.md) and [re-run cataloging](../playbooks/rerun-catalog-with-upsert.md) cover a single job.

## What already runs without a person

Routine ingest is automated. The [CMR subscriber](../services/cmr-subscriber.md) submits a job when a new granule is published, and the [localized pipeline](../pipelines/localized-pipeline.md) submits its own [catalog job](../pipelines/catalog-job.md). The manual work is the two jobs above.

## How agents fit

Agents assist; they do not replace the people who do this work. A person reviews every change to the bundle and adds `verified` to a page they have checked. Review started on 2026-12-04, and most pages are still unreviewed: each page's "Review state" section says which it is. The [agent roles](../agents/index.md) are a design proposal and none is built.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-fable-5-2` on 2026-12-03; nobody has checked it.
<!-- /review:generated -->
