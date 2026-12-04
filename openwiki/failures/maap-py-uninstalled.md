---
type: Failure Mode
title: maap-py uninstalled by conda during build
description: conda env update for czdt-iss-transformers removes or upgrades maap-py, producing ImportError for maap.maap or API mismatches with maap-py>=5.
tags: [failure, build, environment]
signature: "ModuleNotFoundError: No module named 'maap'|ImportError: cannot import name 'MAAP'|AttributeError: .*DPSJob"
remediation: escalate
sources:
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/blob/0aae10b/.maap/localized-pipeline/build.sh }
  - { resource: https://github.com/aist-czdt/czdt-iss-ingest-job/pull/19, title: Pin maap-py to <5 }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /algorithms/czdt-iss-localized-pipeline.md }
  - { predicate: related_risk, target: /risks/unpinned-transformers.md }
---

# maap-py uninstalled by conda

`build.sh` now ends with `conda run -n ingest pip install 'maap-py<5'` and a comment that maap-py "has been observed to be uninstalled somehow by the above conda step". Aug-2026 history (PR #20) contains a run of `debug: build script conda/pip env` commits chasing this.
Escalate to a developer: requires a new algorithm build. An automation agent should never attempt to edit build scripts in production.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
