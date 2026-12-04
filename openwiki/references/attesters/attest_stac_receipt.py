#!/usr/bin/env python3
"""Attester for verify-stac-publication receipts.

Deterministic checks (no network): catalog hash matches, expected ids equal the
items actually in catalog.json, counts and ok flag are internally consistent.
Exit 0 = attested, 1 = rejected.
"""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "computations"))


def attest(receipt, catalog_json):
    from verify_stac_publication import expected_items  # needs pystac

    with open(catalog_json, "rb") as fh:
        if hashlib.sha256(fh.read()).hexdigest() != receipt.get("catalog_sha256"):
            return False, "catalog hash mismatch"
    ids = [f"{c}/{i}" for c, i, _ in expected_items(catalog_json)]
    if ids != receipt.get("expected_ids"):
        return False, "expected_ids do not match catalog.json contents"
    if receipt.get("checked") != len(ids):
        return False, "checked count does not match number of items"
    ok = bool(ids) and not receipt.get("missing") and not receipt.get("mismatched")
    if receipt.get("ok") != ok:
        return False, "ok flag inconsistent with missing/mismatched"
    return True, "attested"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--catalog-json", required=True)
    args = ap.parse_args(argv)
    with open(args.receipt) as fh:
        receipt = json.load(fh)
    ok, reason = attest(receipt, args.catalog_json)
    print(json.dumps({"attested": ok, "reason": reason}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
