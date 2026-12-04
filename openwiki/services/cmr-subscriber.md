---
type: External Service
title: CMR subscriber (Lambda listeners)
description: AWS Lambda functions, one per subscribed collection, that listen for newly published CMR granules and submit localized-pipeline jobs; the trigger for keep-up ingest. CMR sources only.
tags: [service, trigger, keep-up, cmr, lambda, interview-harvest]
generated: { by: czdt-okf-interviewer/claude-opus-5-5, at: 2026-11-07T00:00:00Z }
status: draft
sources:
  - { title: "CZDT team meeting, 2026-11-06", resource: "evidence:ER-2026-11-06-01" }
relations:
  - { predicate: listens_to, target: /services/cmr.md }
  - { predicate: submits, target: /algorithms/czdt-iss-localized-pipeline.md }
  - { predicate: uses, target: /services/maap-dps.md }
  - { predicate: used_by, target: /agents/intake.md }
---

# CMR subscriber (Lambda listeners)

Owner: the team member who maintains the CMR subscriptions (named in evidence record ER-2026-11-06-01). The code is not in czdt-iss-ingest-job, and this bundle has not read it.

* Each subscription is a Lambda function that listens to one data source. When a new granule is published, it submits a set of MAAP jobs of the [localized pipeline](../pipelines/localized-pipeline.md), passing the DAAC `granule_id` and `collection_id` (so `input_s3` is blank) and the CZDT bucket as the output.
* All the jobs for one EV are grouped into one MAAP batch.
* **CMR only.** Sources that are not in CMR, such as CBEFS, reach the pipeline another way. That route is not yet described here.
* A new collection is subscribed last, after its pipeline version has passed a test job ([register a new algorithm version](../playbooks/register-algorithm-version.md), step 8).

This is consistent with the catalog-job tag default `CMR_subscriber_ingest_<concept_id>` ([CMR](./cmr.md)).

For an automated [intake agent](../agents/intake.md), these listeners are the event source. Today, adding a subscription is a manual step done by its owner.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-interviewer/claude-opus-5-5` on 2026-11-07; nobody has checked it.
<!-- /review:generated -->
