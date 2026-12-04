#!/usr/bin/env python3
"""Conformance checker for Open Knowledge Format (OKF) v0.2 bundles.

Spec rules (errors):
  1. every non-reserved .md file has parseable YAML frontmatter
  2. every frontmatter block has a non-empty `type`
  3. index.md / log.md follow their structures when present
Additional checks (warnings, or errors with --strict):
  * broken bundle-relative links in bodies (spec tolerates them)
  * `relations[].target` (bundle extension) must resolve
  * Attested Computation concepts declare runtime/computation/attester and the files exist
  * status in {draft, stable, deprecated}; stale_after in the past
With --trust: a coverage table of each Agent Role's `trust:` block against the
TRUST-17 norms in tools/trust_norms.yaml, proportionate to the role's `trust_tier`
(personal / shared / operational). A missing required norm is a warning printed with its
interview question. A `trust` answer that is a bundle-relative path must resolve.
Exit 0 = conformant, 1 = not.
"""
import argparse
import datetime
import os
import re
import sys

import yaml

RESERVED = {"index.md", "log.md"}
NORMS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trust_norms.yaml")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
INDEX_ITEM_RE = re.compile(r"^\s*[*-] \[[^\]]+\]\([^)]+\)( - .+)?\s*$")
LOG_DATE_RE = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*$")


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        return None, text
    head = parts[0][3:]
    body = parts[1].split("\n", 1)[1] if "\n" in parts[1] else ""
    return head, body


def resolve(bundle, current_rel, href):
    href = href.split("#", 1)[0]
    if not href or re.match(r"^[a-z][a-z0-9+.-]*:", href):
        return None  # external URL or pure anchor
    if href.startswith("/"):
        return os.path.normpath(href.lstrip("/"))
    return os.path.normpath(os.path.join(os.path.dirname(current_rel), href))


def load_bundle(bundle):
    docs = {}
    for root, _, files in os.walk(bundle):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, bundle)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            head, body = split_frontmatter(text)
            meta, err = None, None
            if head is not None:
                try:
                    meta = yaml.safe_load(head) or {}
                    if not isinstance(meta, dict):
                        meta, err = None, "frontmatter is not a mapping"
                except yaml.YAMLError as exc:
                    err = f"YAML error: {exc}"
            docs[rel] = {"meta": meta, "body": body, "text": text, "error": err, "has_fm": head is not None}
    return docs


def check(bundle, strict=False):
    docs = load_bundle(bundle)
    errors, warnings = [], []
    now = datetime.datetime.now(datetime.timezone.utc)

    for rel, doc in sorted(docs.items()):
        name = os.path.basename(rel)
        meta = doc["meta"]
        if name not in RESERVED:
            if not doc["has_fm"]:
                errors.append(f"{rel}: missing YAML frontmatter")
                continue
            if doc["error"]:
                errors.append(f"{rel}: {doc['error']}")
                continue
            if not str(meta.get("type") or "").strip():
                errors.append(f"{rel}: frontmatter has no non-empty `type`")
        elif doc["error"]:
            errors.append(f"{rel}: {doc['error']}")

        if name == "index.md":
            for line in doc["body"].splitlines():
                if line.lstrip().startswith(("* ", "- ")) and not INDEX_ITEM_RE.match(line):
                    errors.append(f"{rel}: index entry not of form '* [Title](path) - description': {line.strip()}")
        if name == "log.md":
            dates = [m.group(1) for m in map(LOG_DATE_RE.match, doc["body"].splitlines()) if m]
            if dates != sorted(dates, reverse=True):
                errors.append(f"{rel}: log dates must be newest first")

        meta = meta or {}
        status = meta.get("status")
        if status is not None and status not in ("draft", "stable", "deprecated"):
            warnings.append(f"{rel}: unknown status '{status}'")
        stale = meta.get("stale_after")
        if stale:
            stale_dt = stale if isinstance(stale, datetime.datetime) else None
            if stale_dt is None:
                try:
                    stale_dt = datetime.datetime.fromisoformat(str(stale).replace("Z", "+00:00"))
                except ValueError:
                    warnings.append(f"{rel}: stale_after is not ISO 8601: {stale}")
            if stale_dt is not None:
                if stale_dt.tzinfo is None:
                    stale_dt = stale_dt.replace(tzinfo=datetime.timezone.utc)
                if stale_dt < now:
                    warnings.append(f"{rel}: stale since {stale}")

        for href in LINK_RE.findall(doc["body"]):
            target = resolve(bundle, rel, href)
            if target and not os.path.exists(os.path.join(bundle, target)):
                (errors if strict else warnings).append(f"{rel}: broken link {href}")

        for relation in meta.get("relations") or []:
            target = resolve(bundle, rel, str(relation.get("target", "")))
            if not relation.get("predicate") or not target:
                errors.append(f"{rel}: relation needs predicate and target: {relation}")
            elif not os.path.exists(os.path.join(bundle, target)):
                (errors if strict else warnings).append(f"{rel}: relation target missing {relation['target']}")

        if meta.get("type") == "Attested Computation":
            for key in ("runtime", "computation", "attester"):
                if key not in meta:
                    errors.append(f"{rel}: Attested Computation missing `{key}`")
            for key, val in (("computation", meta.get("computation")),
                             ("attester", (meta.get("attester") or {}).get("resource")),
                             ("executor", (meta.get("executor") or {}).get("resource"))):
                target = resolve(bundle, rel, str(val)) if val else None
                if target and not os.path.exists(os.path.join(bundle, target)):
                    errors.append(f"{rel}: {key} file not found: {val}")

    return docs, errors, warnings


def load_norms():
    with open(NORMS_FILE, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def trust_coverage(bundle, docs, spec=None):
    """Per Agent Role: dict(rel, tier, required, advisory, missing, trust, errors, warnings).

    `required` / `advisory` / `missing` are lists of norm dicts from trust_norms.yaml.
    Shared by `--trust` and tools/okf_gaps.py.
    """
    spec = spec or load_norms()
    norms = spec["norms"]
    known = {n["id"] for n in norms} | {e["id"] for e in spec.get("extensions") or []}
    out = []
    for rel, doc in sorted(docs.items()):
        meta = doc["meta"] or {}
        if meta.get("type") != "Agent Role":
            continue
        row = {"rel": rel, "meta": meta, "errors": [], "warnings": []}
        tier = meta.get("trust_tier") or spec["default_tier"]
        trust = meta.get("trust") or {}
        if tier not in spec["tiers"]:
            row["errors"].append(f"{rel}: unknown trust_tier '{tier}' (one of {', '.join(spec['tiers'])})")
        elif not isinstance(trust, dict):
            row["errors"].append(f"{rel}: `trust` must be a mapping of norm id -> answer")
        if row["errors"]:
            out.append(row)
            continue
        for key, val in trust.items():
            if key not in known:
                row["warnings"].append(f"{rel}: trust has unknown norm `{key}`")
            if isinstance(val, str) and val.startswith("/") and val.endswith(".md"):
                if not os.path.exists(os.path.join(bundle, val.lstrip("/"))):
                    row["errors"].append(f"{rel}: trust.{key} points to a missing concept {val}")
        has = lambda n, t=trust: bool(str(t.get(n["id"]) or "").strip())
        row.update(
            tier=tier, trust=trust, has=has,
            required=[n for n in norms if n["layer"] in spec["tiers"][tier]["required"]],
            advisory=[n for n in norms if n["layer"] in spec["tiers"][tier]["advisory"]],
        )
        row["missing"] = [n for n in row["required"] if not has(n)]
        out.append(row)
    return out


def trust_report(bundle, docs):
    """TRUST-17 coverage of Agent Role `trust:` blocks, proportionate to `trust_tier`.

    Returns (lines, warnings, errors). A missing norm in a layer the tier requires is a
    warning carrying the norm's interview question; an advisory layer is only counted.
    """
    spec = load_norms()
    lines, warnings, errors = [], [], []
    lines.append(f"  TRUST-17 coverage ({spec.get('version', '')}; tier: required layers, +advisory)")
    for row in trust_coverage(bundle, docs, spec):
        warnings += row["warnings"]
        errors += row["errors"]
        if "tier" not in row:
            continue
        req, adv_norms, missing = row["required"], row["advisory"], row["missing"]
        adv = f"  +{sum(map(row['has'], adv_norms))}/{len(adv_norms)}" if adv_norms else ""
        lines.append(f"    {len(req) - len(missing):2d}/{len(req)}{adv:8s}  {row['tier']:11s}  {row['rel']}")
        for n in missing:
            warnings.append(f"{row['rel']}: TRUST-17 {n['id']} ({n['title']}) missing. Ask: {n['ask']}")
    return lines, warnings, errors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bundle")
    ap.add_argument("--strict", action="store_true", help="treat broken links/relations as errors")
    ap.add_argument("--trust", action="store_true", help="report Agent Role coverage of the TRUST-17 norms")
    args = ap.parse_args(argv)
    docs, errors, warnings = check(args.bundle, args.strict)
    trust_lines = []
    if args.trust:
        trust_lines, t_warn, t_err = trust_report(args.bundle, docs)
        warnings += t_warn
        errors += t_err
    types = {}
    for doc in docs.values():
        t = (doc["meta"] or {}).get("type", "(reserved/no type)")
        types[t] = types.get(t, 0) + 1
    print(f"OKF bundle: {args.bundle}")
    print(f"  files: {len(docs)}  types: {len(types)}")
    for t, n in sorted(types.items(), key=lambda x: (-x[1], x[0])):
        print(f"    {n:3d}  {t}")
    for line in trust_lines:
        print(line)
    for w in warnings:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  ERROR {e}")
    print("CONFORMANT" if not errors else f"NOT CONFORMANT ({len(errors)} errors)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
