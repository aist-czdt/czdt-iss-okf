---
type: Code Repository
title: czdt-iss-transformers
description: Sibling repo with the actual data transforms — cf2zarr, zarr_concat, zarr2cog, and LIS/CBEFS/gridding preprocessors; cloned from master at build time.
resource: https://github.com/aist-czdt/czdt-iss-transformers
tags: [repository, dependency, transforms]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: draft
relations:
  - { predicate: provides, target: /steps/netcdf2zarr.md }
  - { predicate: provides, target: /steps/concat.md }
  - { predicate: provides, target: /steps/zarr2cog.md }
  - { predicate: has_risk, target: /risks/unpinned-transformers.md }
---

# czdt-iss-transformers

Modules imported by this repo:
`czdt_iss_transformers.cf2zarr.convert_cf_to_zarr`, `.zarr_concat.main`, `.zarr2cog.main`,
`.preprocessors.lis.lis_preprocessor.preprocess_lis_data`, `.preprocessors.cbefs.cbefs_preprocessor.main`, `.preprocessors.gridding.gridding_preprocessor.main`.

**Not analysed in this bundle.** A follow-up bundle should cover the zarr config schema, STAC collection naming inside zarr2cog, and preprocessor internals — they are the knowledge an onboarding agent needs most.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it.
<!-- /review:generated -->
