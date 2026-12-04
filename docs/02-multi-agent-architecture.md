# 02 — Multi-agent automation of the ingest job

> A design proposal from September 2026. It is not the bundle's goal and nothing in it is built. The bundle's goal is in the [README](../README.md).

Goal: replace the human operator who plans, submits, watches, verifies and triages CZDT ingest jobs. Humans approve only new collections, upserts, and new datasets. The OKF bundle is the shared grounding. Deterministic attested computations make the pass/fail decisions.

## 1. Architecture

```mermaid
flowchart LR
  subgraph Triggers
    CMR[CMR subscription event]
    REQ[Operator / scientist request]
  end
  subgraph Control["Orchestrator (deterministic workflow)"]
    SM[(Run store + state machine)]
    GATE{{Human gate}}
  end
  subgraph Agents
    IN[Intake]
    PR[Dataset profiler]
    CA[Config author]
    JR[Job runner]
    MO[Monitor]
    CV[Catalog verifier]
    TR[Triage]
    KC[Knowledge curator]
  end
  subgraph Knowledge
    OKF[(OKF bundle - git)]
    KG[(Knowledge graph - Neo4j / JSON-LD)]
    COMP[[Attested computations]]
  end
  subgraph Platform
    DPS[MAAP DPS]
    STAC[MMGIS STAC API]
    CMSS[CMSS]
    S3[(S3)]
  end
  CMR --> IN
  REQ --> IN
  IN --> SM
  SM --> CA --> SM
  IN -. unknown dataset .-> PR --> CA
  SM --> GATE --> JR --> DPS
  DPS --> MO
  CMSS --> MO
  MO --> CV --> STAC
  MO -. failure .-> TR
  TR -. retry/fix .-> JR
  TR -. unmatched .-> KC
  KC -- PR --> OKF
  OKF -- okf_graph.py --> KG
  IN & CA & TR -- read --> OKF
  TR -- impact queries --> KG
  CA & IN & CV -- run --> COMP
```

### Design principles

1. **Deterministic spine, LLM leaves.** The orchestrator, job runner and verifier are ordinary code. LLM reasoning is used only where judgement is unavoidable: interpreting requests, profiling new data, drafting configs, triaging unmatched failures.
2. **Knowledge in, receipts out.** Every agent decision cites bundle concept ids. Every gate is a computation receipt checked by an attester, never "the model said it looks fine".
3. **Job status is not truth.** Completion means `verify-stac-publication.ok == true`, because of findings F1–F3.
4. **One writer to knowledge.** Only the knowledge curator edits the bundle, via PRs. Humans add `verified:` entries.
5. **Least privilege.** Secrets are passed by name only. Agents never edit build scripts or algorithm registrations.

## 2. Agent roster

| Agent | LLM? | Reads (bundle) | Tools | Output |
|---|---|---|---|---|
| Orchestrator | no | `/agents/orchestrator.md` | run store, bus, approvals | state transitions |
| Intake | yes | routing rules, datasets, playbook *choose-pipeline* | CMR search, `select_algorithm` | `IngestPlan` + receipt |
| Dataset profiler | light | formats, onboarding playbook | sandboxed xarray, S3 | dataset profile |
| Config author | yes | parameter dictionary, subselection grammar | `validate_job_params` | `_job.json` params + receipt |
| Job runner | no | submit playbook, DPS skill | maap-py submit/list | run record |
| Monitor | no | failure modes F1–F3, CMSS | maap-py status/cancel, log fetch, CMSS | events |
| Catalog verifier | no | STAC service, computation | `verify_stac_publication` + attester | PUBLISHED / FAILED |
| Triage | yes (fallback) | failures index, exit codes | regex signatures, log fetch, graph queries | remediation / escalation |
| Knowledge curator | yes | whole bundle | git diff, `okf_validate`, `okf_graph`, PRs | bundle PRs |

## 3. Run lifecycle

```mermaid
stateDiagram-v2
  [*] --> RECEIVED
  RECEIVED --> PLANNED: select-algorithm
  PLANNED --> VALIDATED: validate-job-params
  VALIDATED --> AWAITING_APPROVAL: new collection / upsert / new dataset
  AWAITING_APPROVAL --> SUBMITTED: approved
  VALIDATED --> SUBMITTED: no gate needed
  SUBMITTED --> PROCESSING
  PROCESSING --> CATALOGING
  CATALOGING --> VERIFYING
  VERIFYING --> PUBLISHED: verify-stac-publication ok
  PUBLISHED --> [*]
  PROCESSING --> FAILED
  CATALOGING --> FAILED
  VERIFYING --> FAILED
  FAILED --> TRIAGED
  TRIAGED --> RETRYING: at most 2 retries
  TRIAGED --> ESCALATED
  RETRYING --> SUBMITTED
  ESCALATED --> [*]
```

Monitor rules that encode tacit knowledge:
- Parent terminal and no catalog job with the same tag after 10 min → FAILED (F3).
- Parent failed and catalog job still running → cancel it (F1).
- Catalog summary shows `Failed collections: N>0` → FAILED even if the exit code is 0 (F2).
- CBEFS run → expect 4 catalog jobs and 4 collections.

## 4. How agents consume the bundle

- **Progressive disclosure.** Agents get the root `index.md` (about 1 KB) in the system prompt and open section indexes and concepts on demand. That keeps context small and every citation precise.
- **Delivery.** Expose the bundle through a small MCP server with three tools, `okf_search(query, type?)`, `okf_read(path)` and `okf_graph_query(cypher)`, plus the computations as tools. The same bundle can also be mounted as an Agent Skill directory.
- **Machine fields.** `signature` (failures), `remediation`, `gate`, `autonomy` and `relations` are extension keys. They are OKF-conformant because consumers must ignore unknown keys, and they let deterministic code use the same knowledge the LLM reads.
- **Freshness.** `stale_after` (90 days) plus the curator's commit watcher. When a stale concept is used, the agent drops to supervised mode.

## 5. Knowledge graph use

`tools/okf_graph.py` compiles the bundle to `graph/graph.cypher`, `graph.jsonld`, `graph.graphml` and `graph.json`. Current graph: 81 concept nodes and 267 edges (249 typed, 18 untyped body links). Useful queries:

```cypher
// Blast radius: what breaks if the MMGIS STAC API is down?
MATCH (s:Concept {id:'/services/mmgis-stac-api.md'})<-[*1..2]-(x) RETURN DISTINCT x.id, x.type;

// Which failure modes can a localized run hit, and which computation prevents or detects them?
MATCH (p:Concept {id:'/pipelines/localized-pipeline.md'})-[:RUNS_STEP|TRIGGERS*0..1]->(n)-[:HAS_FAILURE_MODE]->(f)
OPTIONAL MATCH (f)-[:PREVENTED_BY|DETECTED_BY]->(c)
RETURN f.title, collect(c.title);

// Playbooks without an attested gate (automation gaps)
MATCH (p:Playbook) WHERE NOT (p)-[:GATED_BY]->() RETURN p.title;

// Concepts still draft that agents rely on
MATCH (a:AgentRole)-[:READS|EXECUTES]->(c) WHERE c.status='draft' RETURN a.title, c.id;
```

Triage uses the graph for impact analysis. The curator uses it for coverage checks, e.g. every failure mode must have a remediation edge.

## 6. Rollout

| Phase | Scope | Exit criterion |
|---|---|---|
| 0. Shadow (2–4 wks) | Agents plan, validate and triage in parallel with the human operator. No submissions. | ≥95% plan agreement; triage matches the human diagnosis ≥80% |
| 1. Recovery automation | Catalog-only reruns, cancelling orphan catalog jobs, publication verification | zero wrong upserts; verifier catches every silent failure in replay |
| 2. Routine ingest | Known dataset families (CBEFS, PACE/SWOT, LIS) end to end | ≥90% hands-off, MTTR halved |
| 3. Assisted onboarding | Profiler + config author for new datasets, human gate at dry-run | new dataset onboarded in < 1 day |

Metrics: hands-off rate, time from trigger to verified publication, silent-failure catches, escalation rate, bundle concepts verified / total, stale concepts used.

## 7. Implementation notes

- **Orchestrator:** a workflow engine such as Temporal, Airflow or AWS Step Functions, or a plain Python service with a Postgres run store.
- **Agents:** Claude Agent SDK (or equivalent). Tools = maap-py wrappers, S3, STAC read client, MCP bundle server. Model: a strong model for intake, config and triage; the deterministic agents need none.
- **CI:** `okf_validate.py --strict` and `okf_graph.py` on every bundle PR; attester unit tests (see `bundle/czdt-ingest/references/examples/`).
- **Next bundle:** `czdt-iss-transformers`, covering zarr config schema, zarr2cog collection naming and preprocessor internals. Onboarding depends on it.
- **Upstream fixes** in `01-repo-analysis.md` §6 remove most of the monitor's special cases.
