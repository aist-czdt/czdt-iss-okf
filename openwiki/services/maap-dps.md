---
type: External Service
title: MAAP DPS
description: NASA MAAP Data Processing System — runs registered algorithms on queue workers; accessed with maap-py (<5).
resource: https://api.maap-project.org
tags: [service, compute, maap]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
sources:
  - { title: "CZDT team meeting, 2026-11-06", resource: "evidence:ER-2026-11-06-01" }
relations:
  - { predicate: used_by, target: /agents/job-runner.md }
  - { predicate: used_by, target: /agents/monitor.md }
  - { predicate: has_failure_mode, target: /failures/maap-api-connection-refused.md }
  - { predicate: has_failure_mode, target: /failures/maap-api-timeout-nat-hairpin.md }
---

# MAAP DPS

maap-py calls used: `MAAP(maap_host)`, `submitJob(identifier, algo_id, version, queue, **params)`, `getJob(id)`, `job.retrieve_status()`, `job.retrieve_result()`, `searchGranule`, `downloadGranule`, `secrets.get_secret`, `aws.s3_signed_url`, `profile.account_info()`.
Statuses seen in code: accepted, running, queued, succeeded, failed, deleted, revoked.
Inside a job, `_job.json` provides `params`, `tag`, `job_info.job_queue`, `job_info.job_payload.payload_task_id` (own job id).
Worker limits in configs: 8 GB queue, 50 GB disk, triage `soft_time_limit`/`time_limit` 86 400 s.
maap-py is pinned `<5` (PR #19); v5 broke the API used here.

## Console visibility and agent access (expert, draft)

From the 2026-11-06 team meeting (evidence record ER-2026-11-06-01, claims 21-23):

* Admins see every user's jobs; everyone else sees only their own jobs.
* Anyone can find another user's jobs by typing a batch keyword (e.g. `PACE`) in the console's batch search. MAAP calls this a bug, but it is the workaround today. Batch names carry a `CZDT-` prefix only some of the time.
* For team visibility, the options today are that batch search or a shared operator account (another MAAP project chose an operator account). Native team visibility is a MAAP feature request. Jobs are tied to the submitter's S3 prefix, which a shared account would change.
* MAAP has MCPs for job status and error details, but none for submitting jobs or searching the algorithm catalog. The [job runner](../agents/job-runner.md) therefore needs maap-py and a token.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
