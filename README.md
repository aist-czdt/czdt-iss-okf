# CZDT ISS knowledge bundle (OKF)

This bundle holds what a person needs to know to onboard a new CZDT essential variable and to keep the existing ones updating. Each change to the knowledge base is human reviewed, and written so agents can assist with both.

**Status: mostly unreviewed draft.** Every page was written by a model or a script, and a person has reviewed 1 of 110 so far. Each page ends with a "Review state" section that says whether it is one of them, and `okf.bundle.json` has the current count (`human_verified`). A page marked `stable` without a review was marked by the model, not by a reviewer. Treat the content as a starting point for review, not as CZDT's operating procedure.

The bundle is in the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format): Markdown pages with a YAML header, in `openwiki/`. It covers the CZDT ISS ingest job on NASA MAAP DPS.

Source analysed: `github.com/aist-czdt/czdt-iss-ingest-job`, `main` @ `3e88ee6` (first read at `0aae10b`).
The essential variable pages are generated from the pgSTAC catalog (`tools/ev_scaffold.py`).

## Layout

```
docs/
  01-repo-analysis.md            what the repo does, history, 14 findings + doc drift, upstream fixes
  02-multi-agent-architecture.md agents, state machine, graph queries, rollout plan
  03-format-comparison.md        OKF vs STAC, UMM, JSON-LD/RDF, Neo4j, RO-Crate, CWL, RAG, AGENTS.md…
  04-okf-vs-agent-primitives.md  OKF vs LLM Wiki, CLAUDE.md, MEMORY.md, Skills, subagents; landscape
  05-care-to-okf-mapping.md      AKD co-design (CARE) and TRUST-17 norms → bundle; interview agents
bundle/czdt-ingest/              OKF v0.2 bundle (126 Markdown files, 110 of them knowledge pages)
  index.md, log.md
  system/ pipelines/ steps/ algorithms/ parameters/ services/ libraries/
  formats/ datasets/ playbooks/ failures/ risks/ agents/ computations/
  references/computations/*.py   attested computations (validate params, select algorithm, verify STAC)
  references/attesters/*.py      deterministic attesters for their receipts
  references/examples/*.json     sample _job.json inputs
                                 (Interview Records, which name speakers, live in the private
                                  czdt-iss-okf-evidence repository; pages cite them as evidence:<id>)
templates/agent-role.md          Agent Role template: CARE phases 1-3 + TRUST-17 `trust:` block
skills/czdt-okf-interviewer/     skill: harvest a transcript / interview an expert into draft concepts
tools/
  okf_validate.py                OKF v0.2 conformance checker (+ --strict link/relation checks, --trust TRUST-17 coverage)
  trust_norms.yaml               TRUST-17 norms N1-N17 (draft v0.1) and tiers, with an interview question per norm
  okf_gaps.py                    interview queue: open questions, TRUST-17 gaps, drafts, by expert and CARE phase
  okf_graph.py                   bundle → graph.json / graph.jsonld / graph.cypher / graph.graphml
  ev_scaffold.py                 pgSTAC catalog → bundle/czdt-ingest/essential-variables/*.md (keeps hand-written notes)
  okf_manifest.py                bundle → okf.bundle.json (generated manifest; --check fails if stale)
  okf_review.py                  front matter → the "Review state" section at the end of each page (--check fails if stale)
  okf_refresh.sh                 runs okf_review, okf_manifest, okf_graph and the validator in order
okf.bundle.json                  generated manifest: counts, statuses, human-verified share, content_sha256
.claude-plugin/plugin.json       Claude Code plugin (name czdt-iss-okf)
skills/czdt-ingest/SKILL.md      the skill an agent loads: how to walk the bundle, trust rules, human gates
graph/                           generated knowledge graph exports
```

## Use as a Claude Code plugin

From a checkout of this repository:

```
claude --plugin-dir .
```

The plugin is named `czdt-iss-okf`. It provides the `czdt-ingest` skill, which reads the bundle, and the `czdt-okf-interviewer` skill. In Claude Code they appear as `czdt-iss-okf:czdt-ingest` and `czdt-iss-okf:czdt-okf-interviewer`.

After any bundle change, run `sh tools/okf_refresh.sh` and commit what it changes. CI (`.github/workflows/ci.yml`) checks on every push that the bundle passes `okf_validate.py --strict`, that each page's review section and `okf.bundle.json` are current, and that `graph/` matches a fresh `okf_graph.py` run.

Every page ends with a `## Review state` section that says in words whether a person has reviewed it. `tools/okf_review.py` writes it from the page's front matter (`verified`, `status`, `generated`, `stale_after`), because some readers, OpenWiki's MCP tools among them, do not return front matter to an agent. Do not edit the section by hand: change the front matter and rerun the tool.

## Use

```bash
pip install pyyaml pystac requests
sh tools/okf_refresh.sh                                     # after any change: review sections, manifest, graph, validator
python tools/okf_validate.py bundle/czdt-ingest --strict
python tools/okf_validate.py bundle/czdt-ingest --trust     # which TRUST-17 norms each agent still lacks
python tools/okf_graph.py bundle/czdt-ingest --out graph
python tools/okf_gaps.py bundle/czdt-ingest --evidence ../czdt-iss-okf-evidence/records --expert <name>   # what to ask one person next
cypher-shell < graph/graph.cypher          # optional: load into Neo4j

# attested computations
cd bundle/czdt-ingest/references
python computations/validate_job_params.py --job-json examples/pace-gridding-job.json \
       --algorithm czdt-iss-localized-pipeline > /tmp/r.json
python attesters/attest_rerun.py --receipt /tmp/r.json --job-json examples/pace-gridding-job.json

# essential variables: regenerate from the pgSTAC catalog (GET only), then verify one.
# The catalog needs a Bearer token: export CZDT_STAC_TOKEN first. Without a token, save
# /stac/collections?limit=200 from a signed-in session, pass the file to --stac and leave out --probe-items.
cd ../../..
python tools/ev_scaffold.py \
       --stac https://iss.czdt.smce.nasa.gov/stac --probe-items https://iss.czdt.smce.nasa.gov/stac
cd bundle/czdt-ingest/references
python computations/verify_ev_onboarded.py --ev ../essential-variables/water-clarity.md > /tmp/ev.json
python attesters/attest_ev_receipt.py --receipt /tmp/ev.json --ev ../essential-variables/water-clarity.md
```

`ev_scaffold.py` exits 2 and names any catalog collection that no EV claims, so a new collection cannot go unfiled. It rewrites only the frontmatter and the `<!-- ev:generated -->` block; a concept's `## Notes`, `verified` and `status` survive.

## Bundle conventions (OKF-conformant extensions)

OKF requires consumers to ignore unknown frontmatter keys, so these are safe:

| key | on | meaning |
|---|---|---|
| `relations: [{predicate, target}]` | any concept | typed graph edges (OKF links are untyped) |
| `signature` | Failure Mode | regex over job logs for deterministic triage |
| `remediation` | Failure Mode | `auto_retry` / `auto_fix` / `escalate` |
| `gate: human` | Failure Mode | remediation needs approval |
| `autonomy`, `tools` | Agent Role | allowed autonomy and tool surface |
| `mmgis_group`, `keepup_window_days`, `layers` | Essential Variable | MMGIS tree position, rolling-window target, every layer with its role (`keep-up`, `archive`, `event`, `workflow-output`, `picture`, `reference`), STAC extent/lag, and for a picture its `values` source and ingest `route` (`localized`, `gridding`, `ease2` (proposed), `no-route`) |

Every concept is `generated` by the model and has **no `verified` entry**. A CZDT maintainer should review it and add `verified: [{by: human:<id>, at: …}]` before agents treat it as authoritative. Concepts derived only from reading code are tagged `code-read`.
