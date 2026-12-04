# 03 — OKF compared with other knowledge formats

**Name clash:** in this document, OKF means Google Cloud's *Open Knowledge Format* (spec v0.1 June 2026, v0.2 July 2026). It is **not** the Open Knowledge Foundation, whose Frictionless *Data Package* is compared separately below.

## 1. What OKF is, briefly

- **Bundle:** a directory of Markdown files with YAML frontmatter. One file = one concept.
- **Frontmatter:** only `type` is required. `title`, `description`, `resource` and `tags` are recommended.
- **v0.2 trust fields:** `sources` (provenance), `generated` / `verified` (trust), `status` / `stale_after` (lifecycle).
- **Links:** ordinary Markdown links with bundle-relative paths form a graph. Link types are deliberately not defined; the relationship is carried by the surrounding prose.
- **Reserved files:** `index.md` for progressive disclosure, `log.md` for change history.
- **`type: Attested Computation`:** a sanctioned, parameterised computation with an executor, a receipt and a deterministic attester.
- **Conformance:** parseable frontmatter plus non-empty `type`. Consumers must tolerate unknown keys and broken links.

## 2. The question being answered

We need a format for **operational knowledge**: how jobs are chosen, parameterised, run, verified and repaired. Humans and LLM agents must both use it, it must live in git next to code, and it must compile into a queryable knowledge graph. Formats built for *data product metadata* (STAC, UMM) or *workflow execution* (CWL) cover only part of this.

## 3. Comparison matrix

Scores: ● strong, ◐ partial, ○ weak or not applicable.

| Criterion | **OKF v0.2** | STAC | CMR UMM / ISO 19115 | JSON-LD / RDF+OWL | Property graph (Neo4j) | RO-Crate | Frictionless Data Package | CWL / OGC App Package | Wiki / README | Vector RAG chunks | AGENTS.md / Agent Skills |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Human readable/editable | ● | ◐ | ○ | ○ | ○ | ◐ | ◐ | ◐ | ● | ○ | ● |
| LLM-agent readable | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ◐ | ● |
| Captures procedures / tacit know-how | ● | ○ | ○ | ◐ | ◐ | ○ | ○ | ◐ | ● | ◐ | ● |
| Typed relationships | ◐ (prose; typed via extension) | ◐ (link rel) | ◐ | ● | ● | ● | ○ | ◐ | ○ | ○ | ○ |
| Schema rigor / validation | ◐ (minimal) | ● | ● | ● (SHACL) | ◐ | ● | ● | ● | ○ | ○ | ○ |
| Provenance & trust | ● (sources/generated/verified) | ◐ (processing ext.) | ● (lineage) | ● (PROV-O) | ◐ | ● (PROV, Workflow Run Crate) | ◐ | ◐ | ○ | ○ | ○ |
| Freshness / lifecycle | ● (status, stale_after) | ○ | ◐ | ◐ | ○ | ◐ | ○ | ○ | ○ | ○ | ○ |
| Executable / verifiable knowledge | ● (Attested Computation) | ○ | ○ | ○ | ○ | ◐ (run records) | ○ | ● (runs workflows) | ○ | ○ | ◐ (scripts) |
| Git-native diff / review | ● | ◐ | ○ | ◐ | ○ | ◐ | ◐ | ● | ● | ○ | ● |
| Query capability | ○ (compile first) | ● (STAC API, CQL2) | ● (CMR search) | ● (SPARQL) | ● (Cypher) | ◐ | ○ | ○ | ○ | ◐ (similarity) | ○ |
| Scale (10⁵+ entities) | ◐ | ● | ● | ● | ● | ◐ | ● | ○ | ○ | ● | ○ |
| Tooling maturity | ○ (months old) | ● | ● | ● | ● | ◐ | ● | ● | ● | ● | ◐ |
| Earth-science ecosystem fit | ◐ | ● | ● | ◐ | ○ | ◐ | ◐ | ● (OGC ADES, MAAP) | ◐ | ○ | ○ |
| Vendor neutral / open | ● | ● | ● | ● | ◐ | ● | ● | ● | ● | ◐ | ◐ |
| Barrier to authoring | ● low | ◐ | ○ high | ○ high | ◐ | ◐ | ● | ◐ | ● | ● | ● |

## 4. Format-by-format pros and cons (for this use case)

### OKF v0.2
**Pros**
- Plain Markdown + YAML. Scientists, operators and LLMs read the same file, and PR review works unchanged.
- Progressive disclosure (`index.md`) keeps agent context small, with precise citations.
- First-class provenance (`sources`), trust (`generated` vs `verified`) and staleness (`stale_after`). This matters a lot here, because the repo's own docs have drifted.
- *Attested Computation* turns prose rules into deterministic, receipt-backed checks. We used it for parameter validation, routing and publication verification.
- Tolerant by design: unknown keys and types are allowed. We could add `relations`, `signature`, `remediation` and `autonomy` and stay conformant.
- Compiles cleanly to other graph formats; `tools/okf_graph.py` emits JSON-LD, Cypher and GraphML.

**Cons**
- Very new (v0.2, about 3 months old). The spec may change, and consumer tooling barely exists.
- Links are untyped. Without an extension such as our `relations`, the graph is "A mentions B", which is too weak for impact analysis. Extensions are not interoperable across bundles.
- Weak validation: only `type` is required, and no schema per type. Rigor has to come from local conventions or CI.
- No query language. You compile to Neo4j/RDF to query, which means two representations to keep in sync (solved here by generating from one source).
- Doesn't scale to per-granule or per-run records (millions of files). Keep those in STAC and a run store.
- Prose-first content can be ambiguous. Deterministic code must rely on the machine fields, not the prose.

### STAC
- **Pros:** the standard for EO product discovery. CZDT already publishes it. Rich extensions, STAC API search, broad tooling.
- **Cons:** it describes *data*, not *how to produce or repair it*. No procedures, failure modes or agent guidance. **Verdict:** keep it for products and link to it from OKF (`resource`).

### CMR UMM / ISO 19115
- **Pros:** authoritative collection/granule metadata and lineage. It is the natural event source (CMR subscriptions).
- **Cons:** heavy schemas, not human-authorable for ops knowledge, no procedures. **Verdict:** a source of facts that the Intake agent reads live; don't copy it into the bundle.

### JSON-LD / RDF / OWL (+ SHACL, PROV-O)
- **Pros:** formal semantics, SPARQL, reasoning, validation (SHACL), provenance vocabulary, linkable across organisations.
- **Cons:** high authoring cost; engineers and scientists won't hand-edit Turtle; LLMs read it worse than Markdown; ontology design takes a long time. **Verdict:** a *compilation target* for interoperability (`graph.jsonld`), not the authoring format.

### Property graph (Neo4j / Cypher, GraphML)
- **Pros:** fast multi-hop queries (blast radius, coverage gaps), easy to visualise, typed edges.
- **Cons:** no standard serialisation for knowledge text; database-bound; poor git diffs; not directly LLM-friendly. **Verdict:** the *query layer*, regenerated from OKF on every merge.

### RO-Crate (incl. Workflow Run RO-Crate)
- **Pros:** research-object packaging with JSON-LD + schema.org, strong provenance of workflow runs, adopted in research infrastructure.
- **Cons:** built for packaging datasets and run outputs, not operational how-to. JSON-LD authoring overhead. **Verdict:** a good format for **per-run provenance records** emitted by the job runner/verifier, cross-linked from OKF failure and playbook concepts.

### Frictionless Data Package (Open Knowledge Foundation)
- **Pros:** simple JSON descriptors for tabular data, schemas and validation.
- **Cons:** data-centric, no procedures or relationships beyond resources. **Verdict:** not suitable. Mentioned only because of the "OKF" acronym clash.

### CWL / OGC Application Package (ADES)
- **Pros:** executable workflow definitions, portable across OGC-compliant processors (MAAP is moving in this direction), strict typing of inputs.
- **Cons:** describes *what to run*, not *when, why, or how to recover*. **Verdict:** complementary. A CWL package could replace the Bash `_job.json` parsing, and an OKF concept would point to it as `resource`.

### Wiki / README / Confluence
- **Pros:** zero learning curve, rich prose.
- **Cons:** no structure, no trust or freshness signals, drifts. This repo's README and CLAUDE.md already describe non-existent files. **Verdict:** migrate the valuable parts into OKF concepts.

### Vector RAG over docs and code
- **Pros:** zero curation, handles large corpora, fuzzy recall.
- **Cons:** retrieves *similar* text, not *correct* text. It surfaced drifted docs as confidently as code. No provenance, no graph, non-deterministic. **Verdict:** a fallback search index *over* the OKF bundle, never the source of truth.

### AGENTS.md / CLAUDE.md / Agent Skills (SKILL.md) / llms.txt
- **Pros:** native to coding agents; excellent for "how to work in this repo" instructions and packaged procedures.
- **Cons:** single-file or skill-scoped, no graph, no provenance or trust fields, not a knowledge model. **Verdict:** a *delivery mechanism*. Expose OKF bundles to agents as skills or an MCP server.

## 5. Recommendation: layered, with OKF as the source of truth

```mermaid
flowchart LR
  subgraph AUTH["Authoring and review (git, PRs)"]
    OKF["OKF bundle (operational knowledge)<br/>pipelines · params · failures · playbooks<br/>agents · attested computations"]
  end
  subgraph LIVE["Compiled / live"]
    KG[("Neo4j / JSON-LD<br/>knowledge graph")]
    AG["Agents<br/>(progressive disclosure)"]
  end
  subgraph EXT["Linked external records"]
    STAC["STAC<br/>(products)"]
    CMR["CMR UMM<br/>(source)"]
    RO["RO-Crate<br/>run records"]
  end
  OKF -- CI --> KG
  OKF -- MCP --> AG
  OKF -- "resource links" --> STAC
  OKF -- references --> CMR
  OKF -- references --> RO
```

| Layer | Format | Why |
|---|---|---|
| Operational knowledge (authoring) | **OKF v0.2** + local `relations`/`signature` conventions | human + agent readable, trust/freshness, attested computations |
| Query / impact analysis | **Neo4j** (Cypher) generated from OKF | multi-hop questions |
| Interop / publishing | **JSON-LD** generated from OKF | linkable, SPARQL-able |
| Data products | **STAC** (unchanged) | EO standard, already in place |
| Per-run provenance | **RO-Crate** run records | standard provenance for audits |
| Agent delivery | **MCP server / Agent Skill** over the bundle | how agents actually consume it |

Risks to manage:
- The OKF spec may change → pin `okf_version`, keep extensions namespaced and documented, and run validators in CI.
- Local extensions are not portable → propose typed relations upstream to the OKF repo if other bundles need them.
