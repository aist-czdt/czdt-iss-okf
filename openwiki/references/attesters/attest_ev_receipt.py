#!/usr/bin/env python3
"""Attester for verify-ev-onboarded receipts.

Deterministic, no network: the EV concept hash matches; the collections checked are the
EV's keep-up pgSTAC layers (or exactly the --collection selection recorded); every
per-check verdict follows from the numbers recorded beside it; every per-collection and
overall `ok` follows from the verdicts. Exit 0 = attested, 1 = rejected.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "computations"))

HARD = ("exists", "current", "window", "extent", "assets", "draws")


def attest(receipt, ev_path):
    from verify_ev_onboarded import keepup_collections, load_ev  # needs PyYAML

    meta, sha = load_ev(ev_path)
    if sha != receipt.get("ev_sha256"):
        return False, "EV concept hash mismatch"
    expected = sorted(L.get("collection") or L["id"] for L in keepup_collections(meta))
    if receipt.get("selected"):
        expected = sorted(receipt["selected"])
    got = sorted(c["collection"] for c in receipt.get("collections", []))
    if got != expected:
        return False, f"collections checked {got} != expected {expected}"
    today = dt.date.fromisoformat(receipt["today"])
    start = (today - dt.timedelta(days=receipt["window_days"])).isoformat()
    for c in receipt["collections"]:
        k = c["checks"]
        cur, win = k.get("current"), k.get("window")
        if cur and "lag_days" in cur:
            if (today - dt.date.fromisoformat(cur["newest_item"])).days != cur["lag_days"]:
                return False, f"{c['collection']}: lag_days does not follow from newest_item"
            if cur["ok"] != (cur["lag_days"] <= cur["max_lag_days"]):
                return False, f"{c['collection']}: current.ok inconsistent"
        if win and "days_with_items" in win:
            if win["window_start"] != start or win["min_days"] != receipt["min_days"]:
                return False, f"{c['collection']}: window bounds differ from the receipt's"
            if win["ok"] != (win["days_with_items"] >= win["min_days"]):
                return False, f"{c['collection']}: window.ok inconsistent"
        ast = k.get("assets")
        if ast and "keys" in ast and ast["ok"] != ({"asset", "zarr"} <= set(ast["keys"])):
            return False, f"{c['collection']}: assets.ok inconsistent"
        if c["ok"] != all(k.get(h, {}).get("ok") for h in HARD):
            return False, f"{c['collection']}: ok flag inconsistent with checks"
    failed = sorted(c["collection"] for c in receipt["collections"] if not c["ok"])
    if sorted(receipt.get("failed", [])) != failed:
        return False, "failed list inconsistent"
    sdap = receipt.get("sdap")
    ok = bool(receipt["collections"]) and not failed and (sdap is None or bool(sdap.get("ok")))
    if receipt.get("ok") != ok:
        return False, "overall ok inconsistent"
    return True, "attested"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--ev", required=True)
    args = ap.parse_args(argv)
    with open(args.receipt) as fh:
        receipt = json.load(fh)
    ok, reason = attest(receipt, args.ev)
    print(json.dumps({"attested": ok, "reason": reason}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
