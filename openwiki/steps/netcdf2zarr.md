---
type: Pipeline Step
title: netcdf2zarr
description: Convert CF-compliant NetCDF to Zarr using cf2zarr.convert_cf_to_zarr and a dataset-specific zarr config YAML.
tags: [step, transform]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: uses, target: /libraries/czdt-iss-transformers.md }
  - { predicate: consumes, target: /formats/netcdf.md }
  - { predicate: produces, target: /formats/zarr.md }
  - { predicate: precedes, target: /steps/concat.md }
  - { predicate: precedes, target: /steps/zarr2cog.md }
  - { predicate: requires, target: /parameters/job-parameters.md }
---

# netcdf2zarr

Localized call:
```python
cf2zarr.convert_cf_to_zarr(config_path=zarr_config_url, input_path=src,
                           output_path="output/<base>.zarr", pattern="*.nc*",
                           variables=variables.split(","))
```
DPS-chained equivalent: algorithm `CZDT_NETCDF_TO_ZARR:master` with `zarr_access=stage`, `pattern=*.nc|*.nc4`.

The **zarr config** (`zarr_config_url`, S3) is the dataset-specific knowledge artifact; its filename also selects the preprocessor (`pace_cfg.yaml`, `swot_cfg.yaml`, `cbefs_cfg.yaml`). Configs are not in this repo — an onboarding agent must fetch and read an existing one before authoring a new one ([playbook](../playbooks/onboard-new-dataset.md)).

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
