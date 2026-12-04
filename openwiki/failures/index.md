---
type: Section Index
title: Failure modes
---

# Failure modes

Each concept carries a machine-matchable `signature` (regex over job logs), `evidence`, and a `remediation` class: `auto_retry`, `auto_fix`, or `escalate`.

* [MAAP API connection refused](./maap-api-connection-refused.md) - Transient MAAP API outage at client init. auto_retry.
* [bulk_items insert conflict](./bulk-insert-conflict.md) - Re-catalog of existing items without upsert. auto_fix (gated).
* [No catalog.json in parent outputs](./no-catalog-json.md) - zarr2cog produced nothing to catalog. escalate.
* [maap-py uninstalled by conda](./maap-py-uninstalled.md) - Build env loses maap-py. escalate (build).
* [Failed parent retried for 48 h](./failed-parent-retried-48h.md) - Fixed in PR #23 (catalog job v0.2.5). deprecated.
* [Failed DPS status not detected](./failed-dps-status-not-detected.md) - Generic pipeline proceeds after failed step. escalate.
* [enable_concat ignored](./enable-concat-ignored.md) - steps=all never includes concat. auto_fix.
* [s3 folder input crashes localized pipeline](./s3-folder-steps-none.md) - TypeError on None steps. auto_fix.
* [Silent item ingest failure](./silent-item-ingest-failure.md) - Mitigated at 3e88ee6: the catalog job exits 1. deprecated.
* [GeoServer layer name drift](./geoserver-layer-name-drift.md) - Rename/verification race. escalate.
* [Region-qualified S3 href not converted](./s3-href-region.md) - Fixed in PR #17. deprecated.
* [CBEFS slice missing](./cbefs-missing-slice.md) - find_file returns None. escalate.
* [COG values wrapped to 8 bits](./cog-values-wrapped-8bit.md) - Unpinned build writes values mod 256 (MUR SST). escalate (gated).
* [Collection extent disagrees with its items](./collection-extent-mismatch.md) - Discovery misses or over-promises a layer. auto_fix (gated).
* [Non-finite floats in a STAC record](./stac-non-finite-values.md) - inf/nan rejected by the STAC API; sanitised since 3e88ee6. auto_fix.
* [Catalog queue starved](./catalog-queue-starved.md) - Catalog jobs queued, none started; several variables behind at once. escalate.
* [STAC write rejected with HTTP 200](./stac-write-rejected-http-200.md) - Catalog job completes, nothing written; the submitter's token secret. escalate (gated).
* [MAAP API timeouts from the NAT hairpin](./maap-api-timeout-nat-hairpin.md) - Fixed by the private MAAP API URL. deprecated.
