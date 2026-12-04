---
# Template for an Agent Role concept: AKD CARE phases 1-3 plus the TRUST-17 norms
# (draft v0.1, doi:10.5281/zenodo.22820729; ids and questions in tools/trust_norms.yaml).
# Copy it to bundle/<id>/agents/<slug>.md. Fill what you can. A norm you cannot answer is an
# interview question: leave it out, and `okf_validate.py --trust` will list it. Do not write
# "gap" as an answer. A trust answer is a short string, or a bundle-relative path to the
# concept that answers it.
type: Agent Role
title: <Agent name>
description: <one sentence: what it does, for whom>                    # CARE 1
tags: [agent, <area>]
autonomy: <full | full-for-known-datasets | supervised | propose-only>  # CARE 3
tools: [<tool>, ...]                                                     # CARE 2.3
trust_tier: <personal | shared | operational>   # TRUST-17 proportionate application
generated: { by: <author>, at: <ISO 8601> }
status: draft
trust:
  # Layer 1: Agent-Level (every tier)
  N1: <purpose, audience, out of scope; how it recognizes an out-of-scope request>
  N2: <evidence it must cite, e.g. /playbooks/index.md; evidence vs interpretation>
  N3: <tools and data it may use, the identity it runs as, what it does when one fails>
  N4: <limitations it surfaces; when it qualifies, abstains, refuses or escalates, and to whom>
  N5: <the record tying outputs to evidence, versions, tools, steps, approvals, failures>
  # Layer 2: Development and Verification (shared, operational)
  N6: <intended and excluded uses; acceptable and unacceptable failures>
  N7: <where its behaviour is specified as testable requirements>
  N8: <domain experts who designed or reviewed it>
  N9: <evaluation tasks, failure cases and acceptance criteria>
  N10: <human review, approval and override points, and who holds them>
  N11: <versioning; changes that trigger re-evaluation>
  # Layer 3: Operational and Ecosystem (operational; advisory for shared)
  N12: <scientific and technical stewards; support status>
  N13: <maintained documentation>
  N14: <how outputs attribute sources, agents and people>
  N15: <how it is found, versioned and cited>
  N16: <post-release monitoring>
  N17: <governance of changes, contributions, deprecation, retirement>
  # CZDT extension (optional)
  lifecycle_phase: <dev | int | ops, and how that shapes its behaviour>
relations:
  - { predicate: executes, target: /playbooks/<playbook>.md }
  - { predicate: hands_off_to, target: /agents/<agent>.md }
---

# <Agent name>

Input: <what it receives>. Output: <what it produces>.

<Reasoning policy (CARE 3.1): the decision logic an expert would use, step by step, citing playbooks and rules.>
