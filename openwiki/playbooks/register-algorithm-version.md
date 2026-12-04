---
type: Playbook
title: Register a new pipeline algorithm version
description: After a preprocessor change in czdt-iss-transformers, tag a release, bump the algorithm YAML, register it with maap-py, test one job, then hand off to the CMR subscriber owner.
tags: [playbook, onboarding, maap, registration, interview-harvest]
generated: { by: czdt-okf-interviewer/claude-opus-5-5, at: 2026-11-07T00:00:00Z }
status: draft
sources:
  - { title: "CZDT team meeting, 2026-11-06", resource: "evidence:ER-2026-11-06-01" }
relations:
  - { predicate: follows, target: /playbooks/onboard-new-dataset.md }
  - { predicate: precedes, target: /playbooks/submit-ingest-job.md }
  - { predicate: registers, target: /algorithms/czdt-iss-localized-pipeline.md }
  - { predicate: modifies, target: /libraries/czdt-iss-transformers.md }
  - { predicate: uses, target: /services/maap-dps.md }
  - { predicate: precedes, target: /services/cmr-subscriber.md }
  - { predicate: has_risk, target: /risks/unpinned-transformers.md }
---

# Register a new pipeline algorithm version

Use this when onboarding a new essential variable needs a new or changed preprocessor. A new EV that fits an existing preprocessor and config needs only a new `zarr_config_url` and parameters ([onboard a new dataset](./onboard-new-dataset.md)), not a new algorithm version.

This is how the team does it by hand today, as walked through in the team meeting of 2026-11-06. A new algorithm-registration wizard is being tested on MAAP's UAT environment and is not in operations yet.

1. **Change the preprocessor** in `czdt-iss-transformers` (`preprocessors/`; today: CBEFS, gridding, LIS). The pipeline image carries a copy of this repo, so a change there does nothing until steps 2–4 have run.
2. **Tag a release** that includes the change. Order matters: tag first, then register with the new tag. Registering first builds the old code.
3. **Update the algorithm YAML** (for the localized pipeline, the `czdt-iss-localized-pipeline` YAML): point it at the new tag and bump the algorithm `version` (for example 2.10 → 2.11). In practice the other parameters do not change. The YAML is the payload of MAAP's algorithm-registration API. It is a saved artifact of registering through the UI, kept so the UI can be skipped.
4. **Register** with maap-py's register-algorithm-from-YAML call. It starts a GitLab build and returns the pipeline URL and the job URL for the build log. Watch the build to completion. **Human gate:** this changes the shared MAAP algorithm catalog.
5. **Test one job** with the new version (`submitJob(..., version=<new>)`; see [submit an ingest job](./submit-ingest-job.md)). Use one granule and a scratch output prefix.
6. **Verify** in the MAAP console (job status, logs, outputs), then run [verify-stac-publication](../computations/verify-stac-publication.md) on what it catalogued.
7. **On failure**, fix the preprocessor and go back to step 2: re-tag, re-register, re-test.
8. **Hand off** to the [CMR subscriber](../services/cmr-subscriber.md) owner, who adds the Lambda subscription for the new collection. Only that makes it keep-up. **Human gate.**

## Open questions

These are tracked in evidence record ER-2026-11-06-01:

* Which repo is tagged in step 2? In the meeting it was called the transformers repo, the transform pipeline and the ingest pipeline. The bundle (read from `build.sh` at `0aae10b`) says the build clones `czdt-iss-transformers@master` and does not pin a tag ([risk](../risks/unpinned-transformers.md)).
* Where do the per-EV `zarr_config_url` YAMLs live? For now: open an existing job in the MAAP console and read its inputs.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-interviewer/claude-opus-5-5` on 2026-11-07; nobody has checked it.
<!-- /review:generated -->
