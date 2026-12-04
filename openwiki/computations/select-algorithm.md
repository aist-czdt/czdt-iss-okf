---
type: Attested Computation
title: select-algorithm
description: Deterministically compute input_type, executed script and default steps from params, mirroring run-localized-pipeline.sh and ConfigUtils.
runtime: python
parameters:
  - { name: job_json, type: path, required: true }
  - { name: algorithm, type: string, required: false }
computation: /references/computations/select_algorithm.py
executor:
  resource: /references/skills/run-python-computation.md
  receipt: [computation, input_sha256, result]
attester:
  resource: /references/attesters/attest_rerun.py
tags: [computation, routing]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: encodes, target: /parameters/routing-rules.md }
  - { predicate: gates, target: /playbooks/choose-pipeline.md }
---

# select-algorithm

```
python references/computations/select_algorithm.py --job-json job.json
```

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
