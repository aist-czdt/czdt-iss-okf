---
type: Section Index
title: Playbooks
---

# Playbooks

Procedures the team performs, written as steps a person can follow and an agent can assist with. Some steps name a proposed agent role; read that as whoever does the step. Steps also name the check that gates them.

* [Choose the pipeline](./choose-pipeline.md) - Map a request (granule/S3 object/dataset) to algorithm + params.
* [Submit an ingest job](./submit-ingest-job.md) - Validate, submit, record.
* [Triage a failed job](./triage-failed-job.md) - Classify failure, remediate or escalate.
* [Triage a variable that has stopped updating](./keep-up-triage.md) - Catalog, then upstream, then jobs; which failure mode each result points to.
* [Re-run cataloging with upsert](./rerun-catalog-with-upsert.md) - Recover from bulk_items conflicts.
* [Onboard a new dataset](./onboard-new-dataset.md) - Profile, author config, dry-run, promote.
* [Register a new algorithm version](./register-algorithm-version.md) - Preprocessor change → tag → YAML bump → register → test job → subscriber. Draft, from a team meeting.
* [Onboard GIBS values](./onboard-gibs-values.md) - Keep the GIBS picture, ingest the float product behind it.
