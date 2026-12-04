---
type: Failure Mode
title: STAC write rejected with HTTP 200
description: The catalog answers an unauthorized write with HTTP 200 and a failure message in the body; the catalog job checks only the status code, so it completes and nothing is written.
tags: [failure, silent, catalog, stac, secrets, keep-up]
signature: "\"status\":\\s*\"failure\".*Unauthorized( Token)?!"
remediation: escalate
gate: human
sources:
  - { title: "Catalog writes that completed without writing, 2026-09-28", resource: "evidence:SR-2026-09-28-01" }
  - { title: "Item writes: any 2xx status counts as success", resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/create_stac_items.py#L297-L303" }
  - { title: "The token is read from the submitting user's MAAP secrets", resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/9145993/src/catalog_job.py#L238-L257" }
generated: { by: czdt-okf-author/claude-fable-5-2, at: 2026-12-04T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /pipelines/catalog-job.md }
  - { predicate: caused_by, target: /services/maap-secrets.md }
  - { predicate: caused_by, target: /services/mmgis-stac-api.md }
  - { predicate: detected_by, target: /computations/verify-stac-publication.md }
  - { predicate: detected_by, target: /playbooks/keep-up-triage.md }
  - { predicate: related_to, target: /failures/silent-item-ingest-failure.md }
---

# STAC write rejected with HTTP 200

## Signature

Catalog jobs for a variable show as completed, often in large numbers, yet the catalog holds no new item from the person who submitted them. Other people's jobs write normally.

The catalog's answer to the rejected write is HTTP 200 with this body:

```
{"status":"failure","message":"Unauthorized!"}
```

or `"Unauthorized Token!"` when a token was sent but is wrong. The job logs the body only at debug level, directly under the line "Successfully created STAC collection items".

## Diagnosis

The catalog job treats any 2xx status from the catalog as a successful write. It does not read the body. As of `9145993` no branch of the ingest repository does (checked 2026-12-04).

The token for the write comes from the MAAP secrets of the person who submitted the job, not from the pipeline. If that person's secret is missing or out of date, every one of their catalog jobs is rejected this way. On 2026-09-28 one submitter's catalog jobs, about 1,300 over nine days, had all completed and written nothing, while two other submitters wrote normally.

Confirm in two steps:

1. Have the submitter check that the secret named by `titiler_token_secret_name` exists in their [MAAP secrets](../services/maap-secrets.md) and is current. Check by name; never print the value.
2. Look for the item in the catalog, or run [verify-stac-publication](../computations/verify-stac-publication.md) on the job's `catalog.json`.

This is not the same as a write blocked on the network path. That returns HTTP 403, and the job fails on it.

## Remediation

1. The submitter creates or refreshes the secret.
2. Resubmit the catalog jobs for the affected period. This writes to the production catalog, so a person approves it. If some items were written, use [re-run cataloging with upsert](../playbooks/rerun-catalog-with-upsert.md).
3. Confirm in the catalog.

## Related

[Silent item ingest failure](./silent-item-ingest-failure.md) was the same symptom with a different cause: a non-2xx answer that was printed and ignored. That one is fixed. This one remains, because the rejection arrives as a 2xx.

## To confirm in review

* Does the current catalog host still answer an unauthorized write with HTTP 200? It did on 2026-11-20, after the host move.
* What does the secrets client do when a secret is missing? On 2026-09-28 it returned an error object, which was then sent as the token. A comment in `catalog_job.py` says it raises a string instead. Which holds for the `maap-py` in the current image is not confirmed.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-fable-5-2` on 2026-12-04; nobody has checked it.
<!-- /review:generated -->
