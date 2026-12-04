---
type: External Service
title: CMSS logger
description: CZDT message service receiving pipeline log lines (POST /log) and product-available events (POST /product).
tags: [service, events, logging]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: used_by, target: /agents/monitor.md }
---

# CMSS logger

* `POST {host}/log` body `{"level":"info","msg_body":"..."}` — no auth, no timeout set.
* `POST {host}/product` body `{"concept_id", "ogc":[item urls], "uris":[asset hrefs], "job_id"}` — optional Bearer, 10 s timeout.
* All failures are swallowed as warnings. A missing product event is therefore not proof the pipeline failed, and vice-versa.
* The product event is the natural completion signal an automated monitor should subscribe to, cross-checked with the STAC API.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
