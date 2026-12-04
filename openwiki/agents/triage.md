---
type: Agent Role
title: Triage agent
description: Matches failed-run evidence against failure-mode signatures, applies remediations within budget, and escalates with an evidence pack.
tags: [agent, diagnosis]
autonomy: supervised-for-escalations
tools: [log_fetch, okf_bundle_search, regex_match, issue_tracker]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executes, target: /playbooks/triage-failed-job.md }
  - { predicate: reads, target: /failures/index.md }
  - { predicate: reads, target: /parameters/exit-codes.md }
  - { predicate: hands_off_to, target: /agents/knowledge-curator.md }
---

# Triage agent

Two-stage: deterministic signature match first (cheap, auditable); LLM reasoning only when no or multiple signatures match, and its conclusion must cite log lines and bundle concepts.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
