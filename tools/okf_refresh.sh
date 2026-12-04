#!/bin/sh
# Regenerate everything CI compares against the bundle, then validate. Run it after any change to a page.
#   1. the "Review state" section of each page   (tools/okf_review.py)
#   2. okf.bundle.json                           (tools/okf_manifest.py)
#   3. graph/                                    (tools/okf_graph.py)
# Usage: sh tools/okf_refresh.sh        (set PYTHON to use a specific interpreter)
set -eu
cd "$(dirname "$0")/.."
PY=${PYTHON:-python3}
"$PY" tools/okf_review.py bundle/czdt-ingest
"$PY" tools/okf_manifest.py
"$PY" tools/okf_graph.py bundle/czdt-ingest --out graph >/dev/null
"$PY" tools/okf_validate.py bundle/czdt-ingest --strict | tail -1
