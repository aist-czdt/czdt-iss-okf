---
type: Agent Role
title: Config author
description: Produces complete _job.json params (and drafts new zarr/gridding config YAML) from a plan and a dataset profile.
tags: [agent, generation]
autonomy: supervised-for-new-configs
tools: [okf_bundle_search, s3_get, validate_job_params]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: reads, target: /parameters/job-parameters.md }
  - { predicate: reads, target: /parameters/variable-subselection.md }
  - { predicate: gated_by, target: /computations/validate-job-params.md }
  - { predicate: hands_off_to, target: /agents/job-runner.md }
---

# Config author

Loops: draft → validate-job-params → fix errors (max 3) → hand off. Environment constants (hosts, secret names, bucket, role ARN) come from a per-environment profile, never generated.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
