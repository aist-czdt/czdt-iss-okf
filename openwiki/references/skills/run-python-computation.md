---
type: Skill
title: Run a python attested computation
description: How an agent executes a python computation from this bundle and records its receipt.
tags: [skill, executor]
---

# Run a python attested computation

1. Resolve `computation` path relative to the bundle root.
2. Run with the bundle's pinned interpreter (Python ≥3.10; PyYAML; `requests`+`pystac` only for verify-stac-publication) in a sandbox with no credentials other than those the concept's parameters name.
3. Capture stdout as the receipt JSON. Non-JSON stdout ⇒ the run is invalid.
4. Run the concept's `attester` with `--receipt <file>` plus the same inputs; attach both receipt and attester exit code to the run record.
5. Never edit receipts after the attester has run.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Its author is not recorded, and nobody has checked it.
<!-- /review:generated -->
