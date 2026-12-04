# 05: AKD co-design (CARE) and TRUST-17 → OKF

How NASA IMPACT's Accelerated Knowledge Discovery (AKD) co-design method and the TRUST-17 agent norms map onto this bundle. It also covers how interview agents fill the gaps.

## Sources

* AKD: <https://nasa-impact.github.io/AI-Agents-for-Science/> and `/vision/`. It has five pillars. Pillar 1 is "co-design from the start".
* CARE, the co-design method: <https://github.com/NASA-IMPACT/AKD-CARE> (Apache-2.0) and the paper <https://ntrs.nasa.gov/citations/20260000926>. You can run it in the **CARE Studio** (AKD Labs UI; the `akd-labs` repo is not public) or with its phase prompts in any chat model.
* TRUST-17: Ramachandran, Jha, Gebre & Bugbee (2026), *17 Community Norms for Trustworthy AI Agents in Science*, draft v0.1, <https://github.com/NASA-IMPACT/Trust17-Norms-for-Scientific-Agents>, doi:10.5281/zenodo.22820729. It has three layers (Agent-Level N1-N5; Development and Verification N6-N11; Operational and Ecosystem N12-N17), applied by tier. [`tools/trust_norms.yaml`](../tools/trust_norms.yaml) lists them with an interview question for each.

## CARE phase → bundle

| CARE phase (repo folder) | Elicits | Lands in |
|---|---|---|
| 1 Scope & Decompose (`phase_1_scope_and_decompose`) | target workflow, users, constraints | Agent Role `description` and `trust.purpose`/`boundaries`, plus the section `index.md` |
| 2 Key Information Elicitation (`2_1_system_inventory`, `2_2_context_workspace`, `2_3_tool_design`, `2_4_output_format`) | systems, domain context, tools, output formats | `services/`, `datasets/`, `essential-variables/`, `parameters/`, `formats/`, Agent Role `tools` and `trust.tools_authorized` |
| 3 Reasoning Policy & Guardrails (`3_1_reasoning_strategy`, `3_2_policy_guardrails`) | expert decision logic, safety limits | `playbooks/`, `parameters/routing-rules.md`, `failures/` (`remediation`, `gate: human`), Agent Role `autonomy` and the `trust.escalation`/`human_oversight`/`request_safety` norms |
| 4 Implementation (`phase_4_prompt_architecture_and_tool_orchestration`) | the engineered agent prompt | `skills/*/SKILL.md` (this plugin), the ADK agent, the LibreChat agent. These read the bundle and do not copy it. |
| 5 Benchmarking & Verification (`phase_5_benchmarking`) | query sets, scoring rubrics | `computations/` + `references/attesters/` (deterministic checks) and `trust.attestation`; a `benchmarks/` folder of question sets comes later |

The split: **CARE is how knowledge is elicited, and OKF is where it lives.** If the CARE Studio's Markdown export comes back, it gets imported as draft concepts through the same pull request as everything else, not kept as a second store.

## TRUST-17 → Agent Role frontmatter

Every Agent Role declares a `trust_tier` (TRUST-17's proportionate application: `personal` → layer 1; `shared` → layers 1-2, with layer 3 advisory; `operational` → all three) and a `trust:` block keyed N1-N17. `lifecycle_phase` is an optional CZDT extension (feedback proposed by the CZDT project lead). The template is [`templates/agent-role.md`](../templates/agent-role.md).

```
python tools/okf_validate.py bundle/czdt-ingest --trust     # coverage table; missing norms are warnings
```

A missing required norm is an interview question for whoever owns that agent. `--trust` prints the norm's question next to each gap.

## Interviews

Two modes, one output:

1. **Transcript harvest (P3, now).** The [`czdt-okf-interviewer`](../skills/czdt-okf-interviewer/SKILL.md) skill reads a meeting transcript, pulls out claims, checks each one against the bundle, and writes:
   * an **Interview Record**, `records/<date>-<slug>.md` in the private evidence repository (`czdt-iss-okf-evidence`), with every claim, the concept it changed or corroborated, the timestamp it came from, and the open questions (each addressed to a named expert);
   * new or edited concepts with `status: draft`, `sources:` citing the record by id (`evidence:<id>`), and no `verified` entry. Speaker names, timestamps and transcript ids stay in the record.
2. **Live interview (P4, next).** The same skill asks a named expert the open questions from earlier records, plus any `--trust` gaps (TRUST-17 norms), using CARE phases 2–3, and writes another Interview Record. It runs first in Claude Code, then as a LibreChat agent on chat.czdt through propose-only MCP tools.

In both modes the interviewer is propose-only: a human merges the PR and adds `verified`. Corroboration (two sources agree) is recorded as a `corroborates` relation on the Interview Record. It is not `verified`.

First harvest: evidence record `ER-2026-11-06-01` (a team meeting on 2026-11-06).

## The interview queue

`tools/okf_gaps.py` lists what is still unknown and whom to ask, grouped by person and CARE phase:

| Gap | Source |
|---|---|
| `open` | an open question in an Interview Record without `**Answered:**` |
| `trust` | a TRUST-17 norm the Agent Role's tier requires and its `trust:` block lacks; filed under the norm's `care` phase in `trust_norms.yaml` |
| `stale` | `stale_after` has passed |
| `orphan` | no relation or body link in or out |
| `unverified` | `status: draft` and no `verified` entry |

Whom to ask comes from the concept's `owners:`, then the people a record's `attribution` names for it, then the participants of an interview that produced or updated it. An agent's TRUST-17 gaps go to its N12 steward when one is named. Anything else is `unassigned`, for the maintainer to route. Most of the bundle is unassigned today: its concepts were read from code, not from people, so `owners:` is the first thing to ask.

```
EV=../czdt-iss-okf-evidence/records   # Interview Records live in the private evidence repository
python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV                   # everyone
python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV --expert <name>   # one person, for a live interview
python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV --json            # for the interviewer or an MCP tool
```
