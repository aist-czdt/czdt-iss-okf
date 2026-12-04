---
type: Skill
title: Submit a MAAP DPS job
description: Minimal maap-py (<5) submission snippet used by the job runner.
tags: [skill, maap]
---

# Submit a MAAP DPS job

```python
from maap.maap import MAAP
maap = MAAP(maap_host="api.maap-project.org")
job = maap.submitJob(identifier=tag, algo_id=algo_id, version=version,
                     queue="maap-dps-czdt-worker-8gb", **params)
if not job.id:
    raise RuntimeError(job.error_details or job.response_code)
```

Poll with `job.retrieve_status()`; terminal statuses: succeeded, failed, deleted, revoked. Treat anything else as in-progress, with a wall-clock cap.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Its author is not recorded, and nobody has checked it.
<!-- /review:generated -->
