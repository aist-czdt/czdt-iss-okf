---
type: Log
title: Bundle change log
---

# Log

## 2026-12-04

* New playbook: [triage a variable that has stopped updating](./playbooks/keep-up-triage.md). It checks the catalog, then the upstream archive, then the job history, and routes to a failure mode. The bundle's goal names keeping variables updating, and until now no page covered it.
* New failure modes: [catalog queue starved](./failures/catalog-queue-starved.md), from the stalls of 2026-11-20 and 2026-11-24, and [STAC write rejected with HTTP 200](./failures/stac-write-rejected-http-200.md), from 2026-09-28. The second is still live: at `9145993` the catalog job does not read the response body.
* The three pages cite the ingest code at `9145993` and evidence records `SR-2026-11-20-01` and `SR-2026-09-28-01`. Names, account details and addresses stay in those records.
* All three were drafted with `status: draft`, no `verified` entry, and a closing list of points for a reviewer to confirm.
* First review: the playbook was corrected and signed (`verified`, `status: stable`). It is the first reviewed page in the bundle. One point stays open on it: whether the bounding box in step 2 is the team's. The two failure modes are still drafts.
* Every page now ends with a `## Review state` section, written by `tools/okf_review.py` from the page's front matter. It says in words whether a person has reviewed the page, who drafted it, and when to check it again. The reason: OpenWiki's MCP tools return page sections and not front matter, so an agent reading through them could not tell a reviewed page from a draft. Measured on 2026-12-04 with the same question through both readers: the agent that read the files said the pages were unreviewed drafts, and the agent that read through OpenWiki did not.
* CI now checks that each review section matches its front matter. `tools/okf_refresh.sh` runs the review, manifest and graph tools in order.

## 2026-12-03

* The bundle moved to the team repository `czdt-iss-okf`, and the Claude Code plugin was renamed from `czdt-okf` to `czdt-iss-okf`. It now lives in `openwiki/` so OpenWiki's MCP tools can serve it, `bundle/czdt-ingest` is a link to it, and links in page bodies are relative to the page.
* Interview Records moved out of the bundle to a private evidence repository (`czdt-iss-okf-evidence`). Pages cite a record by id (`evidence:ER-2026-11-06-01`) in `sources`. Speaker names, timestamps and transcript ids were removed from pages; the record keeps them. `derived_from` relations to the record were dropped, because their target is no longer in the bundle.
* Essential variables now rest on the pgSTAC catalog alone. `tools/ev_scaffold.py` no longer reads a map viewer's data folder. Dropped: 77 layers that were the viewer's own stored grids, 3 GeoServer overlays, 2 dead or unreachable rows, per-layer map tree position and colour settings, and seven pages whose layers were all of that kind (coral heat stress, ocean currents, ocean eddies, ocean winds, sargassum, seascapes, storm scenarios). Kept: the 80 catalog collections and the 16 GIBS picture layers, which are now listed in the script. The pages were then regenerated from a catalog listing saved on 2026-12-04 (UTC) from a signed-in session, because the catalog now asks for a login. The newest-item probe was not run, so the newest item date, asset list and item-extent flag are not recorded in this snapshot.
* Surface water extent: the catalog now holds the two OPERA DSWx collections (`C2617126679-POCLOUD-WTR`, `C2949811996-POCLOUD-WTR`), which the generator reported as unfiled. They are filed under that variable. The DSWx picture layers' route changed from `no-route` to `localized`, since the localized pipeline now converts GeoTIFF granules with `cog2zarr`. Other pages still describe the pipeline as of `3e88ee6`, before GeoTIFF input.
* Notes that described how the viewer or an agent prototype behaved were removed, and the two are no longer named. Source tags that named them moved to evidence records `SR-2026-11-05-01` and `SR-2026-11-06-01`.
* Code citations now point at `aist-czdt/czdt-iss-ingest-job`. The 18 whose cited file or lines are unchanged moved to commit `9145993`; 26 cite code that has changed since and still point at the commit they were read from, and 2 cite a file since deleted. The bundle stays pinned to `3e88ee6` until those are reread.
* The catalog now needs a Bearer token for reads (checked 2026-12-03). `tools/ev_scaffold.py` and `verify-ev-onboarded` read it from `CZDT_STAC_TOKEN`, like `verify-stac-publication`, and treat a login page as a failure. The pages that said no token was needed are corrected. Not yet run against the live catalog with a token.
* The bundle's stated goal changed. It was to automate the ingest job with a multi-agent system that replaces a human operator, a goal inferred from the code. It is now to hold what a person needs to onboard a variable and keep the existing ones updating, with agents assisting. [What this bundle is for](./system/automation-goal.md) was rewritten, and the README, this index, and the agent and playbook indexes say the same.
* Removed the *committed debug log* risk: the file was deleted upstream. Added an Apache-2.0 license, matching the ingest repository.
* No page was reviewed: `verified` is still absent everywhere.

## 2026-11-07

* New **interviews**: the [interviewer](./agents/interviewer.md) agent role (propose-only) and the `czdt-okf-interviewer` skill, which harvests transcripts and runs live interviews. The method follows AKD CARE phases 2-3; see `docs/05-care-to-okf-mapping.md`.
* First harvest: EV ingestion pipeline meeting, 2026-11-06 (evidence record ER-2026-11-06-01). New: [register a new algorithm version](./playbooks/register-algorithm-version.md), [CMR subscriber](./services/cmr-subscriber.md), [NAT hairpin timeouts](./failures/maap-api-timeout-nat-hairpin.md) (deprecated). Updated: routing rules (Rule 0, preprocessor need), MAAP DPS (console visibility, MCP gap), localized pipeline (why stage + transform share a job). Two contradictions are left open and noted on the concepts: [unpinned transformers](./risks/unpinned-transformers.md) and [SMAP EASE-2](./datasets/smap-nisar-ease2.md).
* **TRUST-17** ([draft v0.1](https://github.com/NASA-IMPACT/Trust17-Norms-for-Scientific-Agents), doi:10.5281/zenodo.22820729): Agent Roles can carry a `trust_tier` and a `trust:` block keyed N1-N17, the numbering TRUST-17 itself uses. `tools/trust_norms.yaml` lists the norms with an interview question for each. `okf_validate.py --trust` reports coverage for the layers each tier requires. Only the interviewer is filled in so far (shared tier; N9 and N16 are open). The other 9 agents' gaps are their interview questions.
* All new content is `status: draft` with no `verified` entry.

## 2026-11-06

* Published to an internal OKF marketplace listing as the Claude Code plugin `czdt-okf` (skill `czdt-ingest`) and as an `okf-index.json` entry for other runtimes. The repo root gains `okf.bundle.json`, generated by `tools/okf_manifest.py` (human-verified share is 0 today: every concept awaits a maintainer).
* New [EASE-2 preprocessing](./pipelines/ease2-preprocessing.md) pipeline (**proposed**, not deployed upstream) and dataset family [SMAP / NISAR soil moisture](./datasets/smap-nisar-ease2.md). The design is ported from prototype code that already does the EASE-2 → lat/lon maths (evidence record SR-2026-11-06-01).
* `ev_scaffold.py`: new picture route `ease2`. The three GIBS SMAP layers move from `no-route` to `ease2` and soil moisture gains `values_ingested_by` and `dataset_family` relations. Only `soil-moisture.md` was regenerated (snapshot 2026-11-06); the other EVs stay at 2026-11-05.
* Playbooks (onboard GIBS values, onboard a new dataset) and routing rules now name the EASE-2 route, and tell an agent to escalate while it is proposed.

## 2026-11-05

* Re-pinned to upstream `3e88ee6`. Added [STAC concat](./pipelines/stac-concat.md) (PR #11, rolling window → SDAP). Updated the catalog job (exit 1 on failed collections, `catalog_job_version`, retries, non-finite sanitising, spatial extent kept), zarr2cog (`source_granule_id`, COG round-trip check), concat and the parameter dictionary.
* Failure modes: *failed parent retried 48 h* and *silent item ingest* deprecated (fixed/mitigated upstream). New: [8-bit wrapped COGs](./failures/cog-values-wrapped-8bit.md), [collection extent mismatch](./failures/collection-extent-mismatch.md), [non-finite STAC values](./failures/stac-non-finite-values.md).
* New section [essential variables](./essential-variables/index.md): 21 concepts plus workflow outputs, 178 layers. Generated by `tools/ev_scaffold.py` from a map viewer's layer list and stored grids, the live pgSTAC catalog (GET only, with the newest item probed per collection) and CMR lookups for the products behind GIBS pictures. Notes sections are hand-written and cite their source.
* New playbook [onboard GIBS values](./playbooks/onboard-gibs-values.md) and attested computation [verify-ev-onboarded](./computations/verify-ev-onboarded.md) with its attester. First run: precipitation and water clarity fail (see the computation).
* Everything new is `status: draft` with no `verified` entry.

## 2026-09-14

* Initial bundle generated from a full read of `czdt-iss-ingest-job@0aae10b` (all `src/`, `.maap/`, `test/`, docs, `debug.txt`, git history of 201 commits).
* All concepts are `status: draft` or carry no `verified` entry: a CZDT maintainer must verify before agents treat them as authoritative.
* Failure modes marked *code-read* were derived by reading source, not by reproducing; see each concept's `evidence` section.
