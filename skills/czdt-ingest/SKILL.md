---
name: czdt-ingest
description: Operational knowledge for ingesting data into the CZDT (Coastal Zone Digital Twin) on NASA MAAP DPS — netCDF → Zarr → COG → pgSTAC → TiTiler/SDAP. Use when planning, submitting, monitoring, triaging or verifying a CZDT ingest job, onboarding a new dataset or essential variable (e.g. soil moisture, SST, chlorophyll), giving a GIBS picture layer real values, or answering what a CZDT pipeline, parameter, failure or STAC collection means.
when_to_use: CZDT ingest, MAAP DPS ingest jobs, czdt-iss-ingest-job, essential variable onboarding, pgSTAC/TiTiler collection checks, ingest failure triage.
metadata:
  okf_version: "0.2"
  bundle: czdt-ingest
  manifest: okf.bundle.json
---

# CZDT ingest knowledge (OKF bundle)

The knowledge is an Open Knowledge Format v0.2 bundle at `${CLAUDE_PLUGIN_ROOT}/bundle/czdt-ingest/`. This skill only says how to read it. Do not answer from memory when the bundle has a concept for the question.

## How to read it

1. Open `${CLAUDE_PLUGIN_ROOT}/bundle/czdt-ingest/index.md`. Each concept is a Markdown file with YAML frontmatter (`type`, `title`, `description`, `status`, `relations`).
2. Follow links and `relations[].target`. A link in a page body is relative to that page's file. A `relations[].target` is bundle-relative: `/playbooks/onboard-new-dataset.md` means `${CLAUDE_PLUGIN_ROOT}/bundle/czdt-ingest/playbooks/onboard-new-dataset.md`. Load only what the task needs.
3. Where to start:
   * **Doing something** (submit, onboard, re-run): `playbooks/index.md`.
   * **One essential variable**: `essential-variables/<slug>.md`. Its `layers` list each pgSTAC collection with its role and keep-up state and, for a GIBS picture, the source product and its `route`.
   * **A failure**: `failures/index.md`. Match the error text against each concept's `signature`.
   * **A parameter or rule**: `parameters/job-parameters.md`, `parameters/routing-rules.md`.
   * **Who does what**: `agents/index.md`.
4. Check `${CLAUDE_PLUGIN_ROOT}/okf.bundle.json` for the upstream commit the bundle is pinned to and its `stale_after`. After that date, say the knowledge may be stale.

## Trust rules

* `status: draft`, or no `verified` entry, means a machine wrote it and no human has signed it. Say so when it decides an action.
* Every page ends with a `## Review state` section that says the same in words. Report it for each page your answer rests on.
* `status: deprecated` concepts describe fixed behaviour. Read their "Upstream status" section before acting on them.
* A concept tagged `proposed` (e.g. `pipelines/ease2-preprocessing.md`) is a design, not a deployed capability. Escalate; do not submit jobs that depend on it.
* An essential-variable layer with `route: no-route` or `route: ease2` (proposed) cannot be ingested today. Escalate with its `gap` text.

## Acting

* **Production writes are human-gated.** These are pgSTAC catalog jobs, `upsert=true` re-ingests and collection PUTs. Playbooks mark the gate; stop there and ask.
* Dry runs end at `zarr2cog` in a scratch `s3_prefix`.
* Attested computations (`computations/*.md`) are deterministic checks. Run the script named in `computation`, then the `attester`, and attach the receipt:

  ```
  cd ${CLAUDE_PLUGIN_ROOT}/bundle/czdt-ingest/references
  CZDT_STAC_TOKEN=<token> python computations/verify_ev_onboarded.py --ev ../essential-variables/soil-moisture.md > /tmp/r.json
  python attesters/attest_ev_receipt.py --receipt /tmp/r.json --ev ../essential-variables/soil-moisture.md
  ```

  These are GET-only against `https://iss.czdt.smce.nasa.gov/stac`. The catalog needs a Bearer token, read from `CZDT_STAC_TOKEN`. Without it the catalog answers with a login page and the check fails. Never print the token or put it in a receipt.

## Improving the bundle

A correction is a pull request to `https://github.com/aist-czdt/czdt-iss-okf`. Edit the concept, add a dated `log.md` entry, and run:

```
sh tools/okf_refresh.sh
```

Never set `verified` yourself; a named human does.

To add what an expert knows (from a meeting transcript or an interview), use the `czdt-okf-interviewer` skill. It writes an Interview Record to the private evidence repository and the draft concepts here, which cite the record by id.
