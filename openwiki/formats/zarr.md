---
type: Data Format
title: Zarr
description: Chunked, cloud-native N-D array store; intermediate product and accepted input (s3://…/*.zarr). Gridding can emit Zarr v2 or v3.
tags: [format, intermediate, raster]
generated: { by: czdt-okf-author/claude-opus-5, at: 2026-09-14T00:00:00Z }
status: stable
relations:
  - { predicate: converted_to, target: /formats/cog.md }
---

# Zarr

Stores are directories; DPS output discovery identifies them by prefix name ending `.zarr`. Access modes used by transformers: `stage` (copy local) and `mount`.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-author/claude-opus-5` on 2026-09-14; nobody has checked it. Its `stable` status was set by the author, not by a reviewer.
<!-- /review:generated -->
