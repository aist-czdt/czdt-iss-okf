#!/usr/bin/env python3
"""verify-stac-publication attested computation.

For each item in a local STAC catalog.json (as written by zarr2cog), GET
<mmgis_host>/stac/collections/<cid>/items/<item_id> and compare asset hrefs
after the same s3:// normalisation the catalog job applies.
Exit 0 when ok, 3 when not. Receipt JSON on stdout. Token read from env only.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

import pystac
import requests

PATH_STYLE = re.compile(r"https?://s3\.(?:[a-z0-9-]+\.)?amazonaws\.com/([^/]+)/(.*)")
VHOST_STYLE = re.compile(r"https?://([^.]+)\.s3\.(?:[a-z0-9-]+\.)?amazonaws\.com/(.*)")


def normalise(href):
    for pattern in (PATH_STYLE, VHOST_STYLE):
        m = pattern.match(href or "")
        if m:
            return f"s3://{m.group(1)}/{m.group(2)}"
    return href


def expected_items(catalog_path):
    catalog = pystac.Catalog.from_file(catalog_path)
    catalog.make_all_asset_hrefs_absolute()
    out = []
    for collection in catalog.get_collections():
        for item in collection.get_items():
            assets = {k: normalise(a.href) for k, a in item.assets.items()}
            out.append((collection.id, item.id, assets))
    return sorted(out, key=lambda x: (x[0], x[1]))


def verify(catalog_path, mmgis_host, token, session=None):
    session = session or requests.Session()
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    expected = expected_items(catalog_path)
    missing, mismatched = [], []
    for cid, item_id, assets in expected:
        url = f"{mmgis_host.rstrip('/')}/stac/collections/{cid}/items/{item_id}"
        resp = session.get(url, headers=headers, timeout=30)
        if resp.status_code != 200:
            missing.append({"collection": cid, "item": item_id, "status": resp.status_code})
            continue
        remote = {k: normalise(v.get("href")) for k, v in resp.json().get("assets", {}).items()}
        diff = sorted(k for k in assets if remote.get(k) != assets[k])
        if diff:
            mismatched.append({"collection": cid, "item": item_id, "assets": diff})
    return {
        "expected_ids": [f"{c}/{i}" for c, i, _ in expected],
        "checked": len(expected),
        "missing": missing,
        "mismatched": mismatched,
        "ok": bool(expected) and not missing and not mismatched,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--catalog-json", required=True)
    ap.add_argument("--mmgis-host", required=True)
    ap.add_argument("--token-env", default="CZDT_STAC_TOKEN")
    args = ap.parse_args(argv)
    with open(args.catalog_json, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    result = verify(args.catalog_json, args.mmgis_host, os.environ.get(args.token_env))
    receipt = {
        "computation": "verify-stac-publication",
        "catalog_sha256": digest,
        "mmgis_host": args.mmgis_host,
        "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        **result,
    }
    json.dump(receipt, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["ok"] else 3


if __name__ == "__main__":
    sys.exit(main())
