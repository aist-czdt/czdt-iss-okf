---
type: Playbook
title: Triage a failed job
description: Classify a failed or suspicious run against known failure modes and remediate, retry, or escalate.
tags: [playbook, triage]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executed_by, target: /agents/triage.md }
  - { predicate: reads, target: /failures/index.md }
  - { predicate: reads, target: /parameters/exit-codes.md }
  - { predicate: feeds, target: /agents/knowledge-curator.md }
---

# Triage a failed job

"Failed" includes silent failures: catalog job exit 0 with `Failed collections: N>0`, parent succeeded but no catalog job, catalog job running > 2 h after parent terminal.

1. Collect: DPS status, exit code, last 200 lines of `_stderr.txt`/`_stdout.txt`, `_job.json`, catalog-job summary block, CMSS messages for the job id.
2. Match each [failure mode](../failures/index.md) `signature` regex against the logs; pick the most specific match.
3. Apply the failure's `remediation`:
   * `auto_retry` ⇒ resubmit once with identical params (e.g. transient MAAP API).
   * `auto_fix` ⇒ apply the listed param change, re-validate, resubmit (e.g. add `steps` containing concat).
   * `escalate` ⇒ open an issue with the evidence bundle.
4. No match ⇒ escalate **and** send the evidence to the [knowledge curator](../agents/knowledge-curator.md) to draft a new failure concept (`status: draft`).
5. Never retry more than twice per run; never flip `upsert` without the human gate.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
