# 04 — OKF compared with LLM Wiki and agent primitives

This document compares OKF with **agent-facing knowledge and instruction mechanisms**: the LLM Wiki pattern, `CLAUDE.md`/`AGENTS.md`, auto-memory (`MEMORY.md`), Agent Skills and subagents. For data and metadata formats (STAC, UMM, RDF, RO-Crate, CWL…), see [03-format-comparison.md](03-format-comparison.md).

OKF here means Google Cloud's *Open Knowledge Format* v0.2, as described in [03](03-format-comparison.md). Check spec details upstream before relying on them.

## 1. OKF: pros and cons

**Pros**
- **Plain Markdown with YAML frontmatter, one concept per file.** People, LLMs and git diffs all read the same file, and review is just a pull request.
- **Trust and freshness fields are part of the format.** `sources`, `generated` vs `verified`, `status` and `stale_after` mark what a machine wrote, what a person approved and what has gone stale. Almost nothing else in this space has that.
- **Attested Computation.** Prose rules can become deterministic checks that produce a receipt. This is OKF's most distinctive idea, and this bundle uses it for parameter validation, routing and STAC verification.
- **Built for step-by-step reading.** `index.md` lets an agent load only what it needs.
- **A conformance bar exists, and it's low.** Unknown keys are allowed, so extensions like `relations`, `signature` and `autonomy` stay compliant.
- **Converts easily into a graph.** `tools/okf_graph.py` already outputs JSON-LD, Cypher and GraphML.

**Cons**
- **Very new.** It's about 3 months old, the spec may change, and outside tooling barely exists. Adoption is unproven.
- **Links have no types.** Without the `relations` extension, the graph only says "A mentions B". Extensions don't carry over to other people's bundles.
- **Weak schema.** There's no schema per concept type, so any rigor has to come from local CI.
- **No query layer.** You have to convert to Neo4j or RDF to query, which means two representations to keep in sync.
- **Doesn't scale to per-granule or per-run records.** Those belong in STAC or RO-Crate.
- **Easy to fill with unreviewed text.** Every concept in `bundle/czdt-ingest/` is `generated` and none are `verified`. An unreviewed OKF bundle is just a tidier wiki that can drift like any other.

## 2. Competitive landscape

These tools sit on different layers, and most comparisons go wrong by lining up items from different layers.

| Layer | What it answers | Players |
|---|---|---|
| **Knowledge model** (source of truth) | "What is true about this domain?" | **OKF**, Karpathy's LLM Wiki pattern, Obsidian/Logseq vaults, RDF/OWL, RO-Crate |
| **Retrieval / graph** | "Find the relevant facts" | Vector RAG, Microsoft GraphRAG, LightRAG, Neo4j, Cognee |
| **Agent memory** | "What did I learn during a session?" | Claude Code auto-memory (`MEMORY.md`), ChatGPT/Claude memory, Mem0, Zep/Graphiti, Letta |
| **Instructions / context** | "How should I behave here?" | `CLAUDE.md`, `AGENTS.md`, `.cursor/rules`, `llms.txt` |
| **Procedure packaging** | "How do I do task X?" | Agent Skills (`SKILL.md`), slash commands, CWL/OGC app packages |
| **Actors** | "Who does the work?" | Subagents (`.claude/agents/*.md`), Agent SDK, LangGraph, CrewAI |
| **Delivery / transport** | "How does the agent get at the knowledge?" | MCP servers and resources, skills, file reads |
| **Enterprise knowledge + AI** | Same questions, but hosted | Glean, Notion AI, Confluence Rovo, Google Agentspace |

OKF competes directly only on the first layer. For everything else it's either an input or something those tools can deliver.

## 3. OKF vs. LLM Wiki

Karpathy's LLM Wiki: raw sources go in, an LLM writes and maintains interlinked Markdown pages with an `index.md` and a `log.md`, and it runs ingest, query and lint passes.

| | LLM Wiki | OKF |
|---|---|---|
| Nature | A pattern or workflow | A spec with conformance rules |
| Structure | Freeform pages, links | Typed concepts (`type:`), set frontmatter fields |
| `index.md` / `log.md` | Yes, by convention | Yes, reserved with a defined structure |
| Provenance / trust | Informal | `sources`, `generated`/`verified` |
| Staleness | The lint pass catches it | `stale_after`, `status` fields |
| Executable knowledge | No | Attested Computation |
| Tooling | Any LLM plus Obsidian | Validators (e.g. `tools/okf_validate.py`) |
| Best for | Personal research, fast accumulation | Operational knowledge shared across teams and agents |

**Verdict:** OKF is essentially LLM Wiki made formal and given trust and verification fields. Choose LLM Wiki when speed matters and one person curates. Choose OKF when several agents act on the knowledge and you need to know which parts are verified. `bundle/czdt-ingest/` is already an LLM Wiki that happens to be OKF-conformant.

## 4. OKF vs. Claude Code primitives

| | **OKF bundle** | **CLAUDE.md / AGENTS.md** | **MEMORY.md (auto-memory)** | **Skills (SKILL.md)** | **Agents (subagents)** |
|---|---|---|---|---|---|
| Purpose | Domain knowledge base | Standing instructions for a repo | Facts learned across sessions | Packaged procedure plus scripts | Separate worker with its own prompt and tools |
| Loaded | On demand (index → concept) | Always, at session start | Index always; files recalled | Description always; body when triggered | When delegated |
| Scale | Hundreds to thousands of files | One file per directory, kept short | Dozens of small facts | One capability per skill | A few roles |
| Structure | Typed, linked, graph | Freeform | One fact per file, 4 types | Frontmatter plus body plus resources | Frontmatter (tools, model) plus prompt |
| Author | Humans and LLMs, reviewed in PRs | Humans | The model itself | Humans | Humans |
| Trust / freshness | Built in | None | None (can go stale) | None | N/A |
| Portability | Any agent or tool | Mostly Claude (AGENTS.md is cross-vendor) | Claude Code only | Open standard, adopted widely | Claude-specific format |
| Failure mode | Heavy to curate | Grows too long and drifts (`czdt-iss-ingest-job/CLAUDE.md` already references files that don't exist) | Accumulates wrong or stale facts | Overlap between skills, triggers misfire | Too many agents, context lost at handoffs |

### How they fit together

- **OKF is what the agents know.** It's the source of truth.
- **CLAUDE.md is a short pointer:** "Domain knowledge lives in `bundle/czdt-ingest/`; start at `index.md`; treat unverified concepts as hints."
- **Skills deliver OKF playbooks.** Each playbook (`submit-ingest-job`, `triage-failed-job`, …) can become a skill whose body links to OKF concepts and whose scripts are the attested computations in `references/computations/`.
- **Subagents implement OKF agent roles.** `bundle/czdt-ingest/agents/*.md` describe roles like Intake, Triage and Catalog verifier. They aren't runnable. Each would compile into a `.claude/agents/<role>.md` using the declared `tools` and `autonomy`.
- **MEMORY.md holds per-user or per-session quirks.** Anything durable and shared should move into OKF through the knowledge-curator role, go through a PR, and come back `verified`.
- **An MCP server is the neutral route** for agents that aren't Claude (a `get_concept` / `query_graph` / `run_computation` API).

```mermaid
flowchart TB
  OKF["OKF bundle<br/>(source of truth, git + PR review)"]
  OKF -- compile --> KG["Neo4j / JSON-LD<br/>(query layer)"]
  OKF -- pointer --> CM["CLAUDE.md / AGENTS.md"]
  OKF -- package --> SK["Skills<br/>(playbooks + computations)"]
  OKF -- compile --> SA["Subagents<br/>(agent roles)"]
  OKF -- serve --> MCP["MCP server"] --> NC["Non-Claude agents"]
  SA -- "session learnings" --> MEM["MEMORY.md"]
  MEM --> KC["Knowledge curator"]
  KC -- "PR, verified" --> OKF
```

## 5. Bottom line

- **Where OKF wins:** shared operational knowledge that several agents act on, where you need provenance, human verification and deterministic checks. The CZDT ingest automation fits that well.
- **Where it's overkill:** personal notes (use LLM Wiki or MEMORY.md), repo conventions (CLAUDE.md or AGENTS.md), or a single repeatable task (a skill).
- **Biggest risk:** the spec is young and the bundle hasn't been human-verified. Pin `okf_version`, enforce `okf_validate.py --strict` in CI, and get a CZDT maintainer to add `verified` entries to the playbooks and failure modes first.
