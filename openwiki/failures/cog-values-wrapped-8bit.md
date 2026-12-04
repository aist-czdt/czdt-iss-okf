---
type: Failure Mode
title: COG values wrapped to 8 bits
description: An ingest image built from unpinned conda-forge packages wrote COGs holding the Zarr values modulo 256 (MUR SST Kelvin → 0..51), while the job reported success.
tags: [failure, zarr2cog, build, data-quality]
signature: "verify_cog_roundtrip|values differ|COG .* (min|max) .* (0|51)\\b"
remediation: escalate
gate: human
sources:
  - { resource: "https://github.com/aist-czdt/czdt-iss-ingest-job/blob/3e88ee6/.maap/localized-pipeline/verify_cog_roundtrip.py" }
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-11-05T00:00:00Z }
status: draft
relations:
  - { predicate: affects, target: /steps/zarr2cog.md }
  - { predicate: affects, target: /essential-variables/sea-surface-temperature.md }
  - { predicate: detected_by, target: /computations/verify-ev-onboarded.md }
---

# COG values wrapped to 8 bits

In September 2026, MUR SST COGs held Kelvin modulo 256 (0..51, land 0) although their Zarrs held 271..307 K. The same code and data were fine on other library versions. In pgSTAC, `C2036880657-POCLOUD-*` is affected on scattered days, every day since 2026-07-02 among them.

* **Detect.** Upstream's build now runs `verify_cog_roundtrip.py`. It writes a float64 Zarr the way cf2zarr does, converts it with `zarr2cog.convert_timeslice_to_cog`, reads the COG back, and fails the build if the values differ. At run time, a COG whose range is 0..255 for a field that physically cannot be (SST in K) is this failure.
* **Remediate.** Rebuild the algorithm image so it passes the round trip, then re-ingest the affected days with `upsert=true`. Human gate: this rewrites production items.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-11-05; nobody has checked it.
<!-- /review:generated -->
