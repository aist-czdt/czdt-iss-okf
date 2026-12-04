---
type: Section Index
title: Agent roles
---

# Agent roles

A proposed multi-agent design. None of these agents is built, and the pages are a design proposal, not reviewed knowledge of how CZDT works. In the design, every agent reads this bundle and only the knowledge curator writes to it.

* [Orchestrator](./orchestrator.md) - Owns the run state machine, delegates, enforces gates.
* [Intake](./intake.md) - Turns CMR events / user requests into ingest plans.
* [Dataset profiler](./dataset-profiler.md) - Inspects sample granules.
* [Config author](./config-author.md) - Drafts params and zarr/gridding configs.
* [Job runner](./job-runner.md) - Validates and submits DPS jobs.
* [Monitor](./monitor.md) - Watches parent + catalog jobs; detects silent failures.
* [Catalog verifier](./catalog-verifier.md) - Proves products are discoverable.
* [Triage](./triage.md) - Classifies failures, remediates or escalates.
* [Knowledge curator](./knowledge-curator.md) - Keeps the bundle true; proposes new concepts.
* [Interviewer](./interviewer.md) - Harvests transcripts and interviews experts into draft concepts (propose-only).
