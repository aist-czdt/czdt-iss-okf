#!/usr/bin/env python3
"""Bundle manifest for an OKF marketplace: okf.bundle.json, generated, never hand-edited.

    python tools/okf_manifest.py                 # write okf.bundle.json
    python tools/okf_manifest.py --check         # exit 1 if the file on disk is out of date

A marketplace index reads this file instead of crawling every concept. Every number in it
is computed from bundle/<id>/, and `content_sha256` hashes every file in the bundle. A
consumer that clones the pinned commit can recompute it and know the manifest describes
exactly what it got. That answers "which is the source of truth": the bundle is, and the
manifest is a checked projection of it.

Only the `MAINTAINED` block below is written by hand (who owns the bundle and who
verifies it).
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "okf.bundle.json")

MAINTAINED = {
    "maintainers": [{"name": "CZDT Team", "org": "NASA JPL", "role": "author"}],
    "verifiers": [{"role": "CZDT ingest maintainer", "status": "not yet assigned"}],
    "license": "Apache-2.0",
    "repository": "https://github.com/aist-czdt/czdt-iss-okf",
    "project": "CZDT (Coastal Zone Digital Twin)",
}


def split_frontmatter(text):
    if not text.startswith("---"):
        return None
    parts = text.split("\n---", 1)
    return yaml.safe_load(parts[0][3:]) if len(parts) == 2 else None


def iso(v):
    if hasattr(v, "isoformat"):
        return v.isoformat().replace("+00:00", "Z")
    return str(v or "")


def bundle_files(bdir):
    for dp, dn, fn in os.walk(bdir):
        dn[:] = sorted(d for d in dn if d not in ("__pycache__", ".git"))
        for f in sorted(fn):
            if f.endswith((".pyc", ".DS_Store")):
                continue
            yield os.path.join(dp, f)


def content_sha256(bdir):
    h = hashlib.sha256()
    for p in bundle_files(bdir):
        rel = os.path.relpath(p, bdir).replace(os.sep, "/")
        with open(p, "rb") as fh:
            data = fh.read()
        h.update(rel.encode() + b"\0" + hashlib.sha256(data).hexdigest().encode() + b"\n")
    return h.hexdigest()


def describe(bid, bdir):
    idx = split_frontmatter(open(os.path.join(bdir, "index.md"), encoding="utf-8").read()) or {}
    types, status = collections.Counter(), collections.Counter()
    verified, computations, evs, proposed, files = 0, [], [], [], 0
    for p in bundle_files(bdir):
        files += 1
        if not p.endswith(".md"):
            continue
        rel = "/" + os.path.relpath(p, bdir).replace(os.sep, "/")
        meta = split_frontmatter(open(p, encoding="utf-8").read()) or {}
        t = meta.get("type")
        if not t:
            continue
        types[t] += 1
        status[meta.get("status") or "unset"] += 1
        if meta.get("verified"):
            verified += 1
        if "proposed" in (meta.get("tags") or []):
            proposed.append(rel)
        if t == "Attested Computation":
            computations.append({"concept": rel, "runtime": meta.get("runtime"),
                                 "computation": meta.get("computation"),
                                 "attester": (meta.get("attester") or {}).get("resource")})
        if t == "Essential Variable":
            evs.append({"concept": rel, "title": meta.get("title"),
                        "layers": len(meta.get("layers") or []),
                        "keepup_window_days": meta.get("keepup_window_days")})
    upstream = idx.get("resource", "")
    m = re.search(r"github\.com/([^/]+/[^/]+)/tree/([0-9a-f]{7,40})", upstream)
    concepts = sum(types.values())
    return {
        "id": bid,
        "path": f"bundle/{bid}",
        "entry": f"bundle/{bid}/index.md",
        "okf_version": str(idx.get("okf_version", "")),
        "title": idx.get("title"),
        "description": idx.get("description"),
        "tags": idx.get("tags") or [],
        "upstream": {"repo": m.group(1), "commit": m.group(2)} if m else {"resource": upstream},
        "stale_after": iso(idx.get("stale_after")),
        "files": files,
        "concepts": concepts,
        "types": dict(sorted(types.items())),
        "status": dict(sorted(status.items())),
        "human_verified": verified,
        "human_verified_share": round(verified / concepts, 3) if concepts else 0.0,
        "proposed": proposed,
        "attested_computations": computations,
        "essential_variables": evs,
        "content_sha256": content_sha256(bdir),
    }


def build():
    bundles = sorted(d for d in os.listdir(os.path.join(ROOT, "bundle"))
                     if os.path.isfile(os.path.join(ROOT, "bundle", d, "index.md")))
    return {
        "manifest_version": "0.1",
        "name": "czdt-iss-okf",
        **MAINTAINED,
        "validate": "python tools/okf_validate.py bundle/<id> --strict",
        "bundles": [describe(b, os.path.join(ROOT, "bundle", b)) for b in bundles],
    }


def render(doc):
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if okf.bundle.json is out of date")
    args = ap.parse_args()
    text = render(build())
    if args.check:
        cur = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if cur != text:
            print("okf.bundle.json is out of date: run python tools/okf_manifest.py", file=sys.stderr)
            return 1
        print("okf.bundle.json is current")
        return 0
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {os.path.relpath(OUT, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
