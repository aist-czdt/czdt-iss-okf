---
type: Risk
title: Unpinned transformers dependency
description: build.sh clones czdt-iss-transformers master with --depth 1, so identical algorithm versions can differ in behaviour depending on build time.
tags: [risk, reproducibility]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: affects, target: /libraries/czdt-iss-transformers.md }
  - { predicate: affects, target: /algorithms/czdt-iss-localized-pipeline.md }
---

# Unpinned transformers dependency

Mitigation: pin a tag/commit in build.sh; until then, the job runner records the transformers commit echoed by the build (`git log -1`) in every run record so regressions can be bisected.

## Field report (2026-11-06), unreconciled

In the 2026-11-06 meeting the team said a preprocessor change takes effect only after a new release tag and a re-registered algorithm version ([register a new algorithm version](../playbooks/register-algorithm-version.md)). That suggests transformers is now pinned at release, which contradicts the `build.sh` read above. Open question 1 in evidence record ER-2026-11-06-01 asks which. Until it is answered, keep both readings, and keep recording the transformers commit in every run record.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
