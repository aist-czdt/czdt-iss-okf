---
type: Agent Role
title: Orchestrator
description: Owns each ingest run's state machine, delegates to specialist agents, enforces human gates and retry budgets.
tags: [agent, control-plane]
autonomy: full
tools: [run_store, message_bus, human_approval]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: delegates_to, target: /agents/intake.md }
  - { predicate: delegates_to, target: /agents/job-runner.md }
  - { predicate: delegates_to, target: /agents/monitor.md }
  - { predicate: delegates_to, target: /agents/catalog-verifier.md }
  - { predicate: delegates_to, target: /agents/triage.md }
  - { predicate: pursues, target: /system/automation-goal.md }
---

# Orchestrator

## Run state machine

```
RECEIVED → PLANNED → VALIDATED → [AWAITING_APPROVAL] → SUBMITTED → PROCESSING
  → CATALOGING → VERIFYING → PUBLISHED
                    ↘ FAILED → TRIAGED → (RETRYING → SUBMITTED) | ESCALATED
```

## Rules

* Transitions require the receipt named in the target state's gate: VALIDATED ⇐ validate-job-params; PLANNED ⇐ select-algorithm; PUBLISHED ⇐ verify-stac-publication `ok=true`.
* Retry budget 2 per run; exponential spacing ≥ 15 min.
* Human gates: new collection, `upsert=true`, new dataset, any `escalate` remediation.
* Deterministic, LLM-light: the orchestrator should be ordinary code (e.g. a workflow engine) with LLM calls only inside specialist agents.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
