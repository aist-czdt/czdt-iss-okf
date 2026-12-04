#!/usr/bin/env python3
"""validate-job-params attested computation.

Encodes /parameters/job-parameters.md and the silent-failure traps in /failures/.
Exit 0 = valid, 2 = invalid. Receipt JSON on stdout.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from select_algorithm import load_params, present, select  # noqa: E402

COMMON = ["s3_bucket", "role_arn", "cmss_logger_host", "mmgis_host", "titiler_token_secret_name"]

REQUIRED = {
    "czdt-iss-localized-pipeline": COMMON + ["zarr_config_url"],
    "czdt-iss-preprocess-lis": COMMON + ["input_s3", "collection_id", "zarr_config_url"],
    # zarr_config_url is not declared in the gridding YAML but the Python downloads it unconditionally.
    "czdt-iss-preprocess-gridding": COMMON + ["collection_id", "gridding_config_url", "zarr_config_url"],
    "czdt-iss-preprocess-cbefs": COMMON + ["input_s3", "collection_id", "zarr_config_url"],
    "czdt-iss-catalog-job": ["parent_job_id", "mmgis_host", "titiler_token_secret_name",
                             "cmss_logger_host", "collection_id"],
    "czdt-iss-product-ingest": COMMON + ["zarr_config_url"],
}

BLOCKED = {
    "czdt-ftp-ingest": "czdt-ftp-ingest only downloads; it never uploads or catalogs (/pipelines/ftp-staging.md)",
}

SUBSEL_RE = re.compile(r"^[^:,]+:[^:,]+:[^:,]+(:(nearest|pad|ffill|backfill|bfill|isel))?$")


def _float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def validate(params, algorithm):
    errors, warnings = [], []

    if algorithm in BLOCKED:
        errors.append(BLOCKED[algorithm])
    if algorithm not in REQUIRED and algorithm not in BLOCKED:
        warnings.append(f"algorithm '{algorithm}' has no validation rules in this bundle")

    for key in REQUIRED.get(algorithm, []):
        if not present(params.get(key)):
            errors.append(f"missing required param: {key}")

    routing = select(params, algorithm)
    input_type = routing["input_type"]

    if algorithm != "czdt-iss-catalog-job":
        inputs = [k for k in ("granule_id", "input_s3", "input_netcdf") if present(params.get(k))]
        if algorithm == "czdt-iss-localized-pipeline" and len(inputs) != 1:
            errors.append(f"exactly one of granule_id/input_s3/input_netcdf required, got {inputs or 'none'}")
        elif not inputs:
            errors.append("no input given (granule_id or input_s3)")

        if present(params.get("granule_id")) and not present(params.get("collection_id")):
            errors.append("collection_id is required when granule_id is set")

        input_s3 = params.get("input_s3")
        if present(input_s3) and not str(input_s3).startswith("s3://"):
            errors.append(f"input_s3 must start with s3://: {input_s3}")
        if input_type == "unsupported":
            errors.append(f"unsupported input_s3 suffix: {input_s3} (expected .nc/.nc4/.zarr/.gpkg or folder /)")

        if input_type == "s3_folder" and routing["script"] == "src/localized_pipeline.py":
            errors.append("folder input crashes localized_pipeline.py (/failures/s3-folder-steps-none.md)")
        if input_type == "s3_gpkg" and algorithm == "czdt-iss-localized-pipeline" \
                and not present(params.get("geoserver_host")):
            errors.append("geoserver_host is required for GeoPackage input")

    if str(params.get("enable_concat", "false")).lower() == "true" and not routing["concat_will_run"]:
        warnings.append("enable_concat=true has no effect unless steps explicitly includes concat "
                        "(/failures/enable-concat-ignored.md)")

    if routing["script"] == "src/preprocess_cbefs_pipeline.py":
        warnings.append("CBEFS overrides collection_id with chesroms_ECB_HR_avg-{surface,bottom}-{nowcast,forecast}")
    if str(params.get("upsert", "false")).lower() == "true":
        warnings.append("upsert=true replaces existing STAC items: requires human approval")

    # Gridding grid definition
    res, gx, gy = params.get("grid_resolution"), params.get("grid_size_lon"), params.get("grid_size_lat")
    if present(res) and (present(gx) or present(gy)):
        errors.append("grid_resolution is mutually exclusive with grid_size_lon/grid_size_lat")
    if present(gx) != present(gy):
        errors.append("grid_size_lon and grid_size_lat must be set together")
    if present(res) and (_float(res) is None or _float(res) <= 0):
        errors.append(f"grid_resolution must be a positive number: {res}")

    extent = params.get("output_extent")
    if present(extent):
        parts = re.split(r"[,\s]+", str(extent).strip())
        nums = [_float(p) for p in parts]
        if len(parts) != 4 or None in nums:
            errors.append(f"output_extent must be 4 numbers min_lon,min_lat,max_lon,max_lat: {extent}")
        else:
            min_lon, min_lat, max_lon, max_lat = nums
            if not (-180 <= min_lon < max_lon <= 180 and -90 <= min_lat < max_lat <= 90):
                errors.append(f"output_extent out of range or min>=max: {extent}")

    if present(params.get("format")) and params["format"] not in ("netcdf", "zarr"):
        errors.append(f"format must be netcdf or zarr: {params['format']}")
    if present(params.get("zarr_version")) and str(params["zarr_version"]) not in ("2", "3"):
        errors.append(f"zarr_version must be 2 or 3: {params['zarr_version']}")
    if present(params.get("combine")) and params["combine"] not in ("sum", "mean", "median", "min", "max"):
        errors.append(f"combine must be one of sum/mean/median/min/max: {params['combine']}")

    subsel = params.get("variable_subselections")
    if present(subsel):
        for sel in str(subsel).split(","):
            if not SUBSEL_RE.match(sel.strip()):
                errors.append(f"bad variable_subselections entry: '{sel}' (/parameters/variable-subselection.md)")

    steps = params.get("steps")
    if present(steps) and steps != "all":
        valid = {"stage", "netcdf2zarr", "concat", "zarr2cog", "catalog"}
        bad = [s for s in (x.strip() for x in steps.split(",")) if s not in valid]
        if bad:
            errors.append(f"invalid steps {bad}; valid: {sorted(valid)}")

    variables = params.get("variables")
    if present(variables) and " " in str(variables).strip() and "," not in str(variables):
        warnings.append("variables looks space-separated; localized pipeline splits on commas")

    return {"valid": not errors, "errors": errors, "warnings": warnings, "routing": routing}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--job-json", required=True)
    ap.add_argument("--algorithm", required=True)
    args = ap.parse_args(argv)
    params, digest = load_params(args.job_json)
    result = validate(params, args.algorithm)
    receipt = {"computation": "validate-job-params", "input_sha256": digest,
               "algorithm": args.algorithm, "result": result}
    json.dump(receipt, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    sys.exit(main())
