#!/usr/bin/env python3
"""select-algorithm attested computation.

Mirrors, at czdt-iss-ingest-job@0aae10b:
  * .maap/localized-pipeline/run-localized-pipeline.sh  (script routing by zarr_config_url)
  * src/common_utils.py ConfigUtils.detect_input_type   (input type)
  * src/localized_pipeline.py get_enabled_steps          (default steps)
"""
import argparse
import hashlib
import json
import sys

ABSENT = (None, "", "none")

DEFAULT_STEPS = {
    "daac": ["stage", "netcdf2zarr", "zarr2cog", "catalog"],
    "netcdf": ["netcdf2zarr", "zarr2cog", "catalog"],
    "s3_netcdf": ["netcdf2zarr", "zarr2cog", "catalog"],
    "s3_zarr": ["zarr2cog", "catalog"],
    "s3_gpkg": ["catalog"],
    "s3_folder": None,  # localized_pipeline returns None -> TypeError
}


def present(value):
    return value not in ABSENT


def detect_input_type(params):
    if present(params.get("input_netcdf")):
        return "netcdf"
    if present(params.get("granule_id")):
        return "daac"
    input_s3 = params.get("input_s3") or ""
    if not input_s3:
        return None
    if input_s3.endswith((".nc", ".nc4")):
        return "s3_netcdf"
    if input_s3.endswith((".zarr", ".zarr/")):
        return "s3_zarr"
    if input_s3.endswith(".gpkg"):
        return "s3_gpkg"
    if input_s3.endswith("/"):
        return "s3_folder"
    return "unsupported"


def select_script(zarr_config_url):
    url = zarr_config_url or ""
    if url.endswith("pace_cfg.yaml") or url.endswith("swot_cfg.yaml"):
        return "src/preprocess_gridding_pipeline.py"
    if url.endswith("cbefs_cfg.yaml"):
        return "src/preprocess_cbefs_pipeline.py"
    return "src/localized_pipeline.py"


SCRIPT_BY_ALGORITHM = {
    "czdt-iss-preprocess-lis": "src/preprocess_lis_pipeline.py",
    "czdt-iss-preprocess-gridding": "src/preprocess_gridding_pipeline.py",
    "czdt-iss-preprocess-cbefs": "src/preprocess_cbefs_pipeline.py",
    "czdt-iss-catalog-job": "src/catalog_job.py",
    "czdt-iss-product-ingest": "src/pipeline_generic.py",
    "czdt-iss-ingest": "src/stage_from_daac.py",
    "czdt-ftp-ingest": "src/stage_from_ftp.py",
}


def select(params, algorithm="czdt-iss-localized-pipeline"):
    input_type = detect_input_type(params)
    if algorithm == "czdt-iss-localized-pipeline":
        script = select_script(params.get("zarr_config_url"))
    else:
        script = SCRIPT_BY_ALGORITHM.get(algorithm, "unknown")

    steps_arg = params.get("steps") or "all"
    if steps_arg == "all":
        steps = DEFAULT_STEPS.get(input_type) if script == "src/localized_pipeline.py" else "delegated"
    else:
        steps = [s.strip() for s in steps_arg.split(",")]

    return {
        "algorithm": algorithm,
        "input_type": input_type,
        "script": script,
        "steps": steps,
        "concat_will_run": isinstance(steps, list)
        and "concat" in steps
        and str(params.get("enable_concat", "false")).lower() == "true",
    }


def load_params(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    doc = json.loads(raw)
    return doc.get("params", doc), hashlib.sha256(raw).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--job-json", required=True)
    ap.add_argument("--algorithm", default="czdt-iss-localized-pipeline")
    args = ap.parse_args(argv)
    params, digest = load_params(args.job_json)
    receipt = {
        "computation": "select-algorithm",
        "input_sha256": digest,
        "result": select(params, args.algorithm),
    }
    json.dump(receipt, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
