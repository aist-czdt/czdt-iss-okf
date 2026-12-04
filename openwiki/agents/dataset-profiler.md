---
type: Agent Role
title: Dataset profiler
description: Opens a sample granule and emits a structured profile — variables, dims, coordinate names, grid type, CRS, time encoding.
tags: [agent, analysis]
autonomy: full
tools: [xarray_open (sandboxed), s3_get, cmr_search]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: executes, target: /playbooks/onboard-new-dataset.md }
  - { predicate: reads, target: /formats/netcdf.md }
  - { predicate: hands_off_to, target: /agents/config-author.md }
---

# Dataset profiler

Profile is produced by deterministic code (`xarray.open_dataset(...).to_dict(data=False)`); the LLM only interprets it (e.g. "curvilinear ROMS grid ⇒ needs preprocessor"). Profiles are stored and linked from the dataset concept.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
