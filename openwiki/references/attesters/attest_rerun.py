#!/usr/bin/env python3
"""Attester for pure computations (validate-job-params, select-algorithm).

Re-runs the computation on the same input and requires a byte-identical result
and matching input hash. Exit 0 = attested, 1 = rejected.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "computations"))

from select_algorithm import load_params, select  # noqa: E402
from validate_job_params import validate  # noqa: E402


def attest(receipt, job_json):
    params, digest = load_params(job_json)
    if receipt.get("input_sha256") != digest:
        return False, "input hash mismatch: receipt was produced from a different _job.json"
    name = receipt.get("computation")
    if name == "select-algorithm":
        expected = select(params, receipt["result"]["algorithm"])
    elif name == "validate-job-params":
        expected = validate(params, receipt["algorithm"])
        if expected["valid"] != (not expected["errors"]):
            return False, "internal inconsistency: valid flag vs errors"
    else:
        return False, f"unknown computation {name}"
    if json.dumps(expected, sort_keys=True) != json.dumps(receipt["result"], sort_keys=True):
        return False, "result differs from deterministic re-run"
    return True, "attested"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--job-json", required=True)
    args = ap.parse_args(argv)
    with open(args.receipt) as fh:
        receipt = json.load(fh)
    ok, reason = attest(receipt, args.job_json)
    print(json.dumps({"attested": ok, "reason": reason}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
