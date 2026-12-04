---
type: Attested Computation
title: validate-job-params
description: Validate a _job.json params object for a target algorithm; returns errors (block submission) and warnings (known silent-failure traps).
runtime: python
parameters:
  - { name: job_json, type: path, required: true }
  - { name: algorithm, type: string, required: true }
computation: /references/computations/validate_job_params.py
executor:
  resource: /references/skills/run-python-computation.md
  receipt: [computation, input_sha256, result]
attester:
  resource: /references/attesters/attest_rerun.py
tags: [computation, validation]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: encodes, target: /parameters/job-parameters.md }
  - { predicate: prevents, target: /failures/enable-concat-ignored.md }
  - { predicate: prevents, target: /failures/s3-folder-steps-none.md }
  - { predicate: gates, target: /playbooks/submit-ingest-job.md }
---

# validate-job-params

```
python references/computations/validate_job_params.py --job-json job.json --algorithm czdt-iss-localized-pipeline
```
Exit 0 when valid, 2 when invalid. Receipt written to stdout.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
