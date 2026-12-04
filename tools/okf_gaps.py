#!/usr/bin/env python3
"""Interview queue for an OKF bundle: what is still unknown, and whom to ask.

Gaps, each turned into a one-sentence question tagged with its AKD CARE phase:
  open       an open question in an Interview Record not yet marked **Answered**
             (records live in the private evidence repository; pass --evidence)
  trust      a TRUST-17 norm an Agent Role's tier requires but its `trust:` block lacks
  stale      a concept whose `stale_after` has passed
  orphan     a concept with no typed relation in or out, and no body link in or out
             (indexes and the log do not count)
  unverified a `status: draft` concept with no `verified` entry (listed per person only
             with --drafts, otherwise counted, as there are many)

Whom to ask, in this order (never guessed):
  1. the concept's `owners:` list, if it has one
  2. the people an Interview Record's `attribution` names for the concept
  3. the participants of an Interview Record that produced or updated it
  4. otherwise "unassigned" (the bundle maintainer triages)
An open question names its own person ("**Alex:** ...", "**Alex or Sam:** ...").
First names are matched to full names from the Interview Records' participants.

Interview Records name people, so they are kept out of the bundle, in the private
evidence repository. --evidence points at its records folder. Without it the tool sees
no records: there are no open questions and every concept is "unassigned".

Usage:
  EV=../czdt-iss-okf-evidence/records
  python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV                # whole queue, by person
  python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV --expert Alex  # one person's questions
  python tools/okf_gaps.py bundle/czdt-ingest --evidence $EV --json         # for the interviewer / MCP
Exit 0 always: gaps are work to do, not a failure.
"""
import argparse
import datetime
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from okf_graph import build, node_id  # noqa: E402
from okf_validate import RESERVED, load_bundle, load_norms, resolve, trust_coverage  # noqa: E402

UNASSIGNED = "unassigned"
RECORD_TYPE = "Interview Record"
QUESTION_RE = re.compile(r"^\s*\d+\.\s+\*\*(?P<who>[^*]+?):\*\*\s+(?P<text>.+)$")
PHASE_RE = re.compile(r"^#{2,4}\s+CARE phase\s+(\d)", re.I)
SOURCE_PEOPLE_RE = re.compile(r"\(([^()]+)\)\s*$")
TIMESTAMP_RE = re.compile(r"^\[?\d+:\d{2}")

# CARE phase a concept's verification question belongs to, by bundle folder.
PHASE_BY_GROUP = {
    "agents": 1,
    "services": 2, "datasets": 2, "formats": 2, "algorithms": 2, "libraries": 2,
    "system": 2, "essential-variables": 2, "pipelines": 2, "steps": 2,
    "playbooks": 3, "failures": 3, "parameters": 3, "risks": 3, "computations": 5,
}
PHASE_NAME = {1: "scope", 2: "key information", 3: "reasoning and guardrails", 4: "implementation", 5: "benchmarking"}


class People:
    """Full names from Interview Record participants; resolves first names to them."""

    def __init__(self, records):
        self.full = {}
        for _label, _rel, doc in records:
            for p in (doc["meta"] or {}).get("participants") or []:
                name = str(p.get("name", "")).strip()
                if name:
                    self.full[name.lower()] = name

    def canon(self, name):
        name = name.strip().strip(".")
        if not name:
            return None
        if name.lower() in self.full:
            return self.full[name.lower()]
        hits = [f for f in self.full.values() if f.split()[0].lower() == name.lower()]
        return hits[0] if len(hits) == 1 else name

    def split(self, who):
        parts = re.split(r"\s*(?:,|/|\bor\b|\band\b|&)\s*", who)
        return [c for c in (self.canon(p) for p in parts) if c]


def load_records(bundle, docs, evidence=None):
    """Interview Records as (label, rel, doc). `rel` is the record's path inside the bundle,
    or None for a record read from the evidence folder, which is labelled by its `id`."""
    records = [(node_id(rel), rel, doc) for rel, doc in sorted(docs.items())
               if (doc["meta"] or {}).get("type") == RECORD_TYPE]
    if evidence:
        for rel, doc in sorted(load_bundle(evidence).items()):
            meta = doc["meta"] or {}
            if meta.get("type") == RECORD_TYPE:
                records.append((str(meta.get("id") or "evidence:" + rel), None, doc))
    return records


def concept_people(rel, meta, people, touched_by, attributed=None):
    owners = meta.get("owners") or []
    if isinstance(owners, str):
        owners = [owners]
    if owners:
        return [people.canon(o) for o in owners], "owners"
    if attributed and attributed.get(rel):
        return attributed[rel], "evidence record"
    named = []
    for src in meta.get("sources") or []:
        title = str((src or {}).get("title", "")) if isinstance(src, dict) else str(src)
        m = SOURCE_PEOPLE_RE.search(title)
        if m and not TIMESTAMP_RE.match(m.group(1)):
            named += people.split(m.group(1))
    if named:
        return list(dict.fromkeys(named)), "sources"
    if touched_by.get(rel):
        return touched_by[rel], "interview participants"
    return [UNASSIGNED], None


def collect(bundle, include_drafts=False, evidence=None):
    docs = load_bundle(bundle)
    records = load_records(bundle, docs, evidence)
    people = People(records)
    now = datetime.datetime.now(datetime.timezone.utc)
    gaps = []

    # Concepts an interview touched -> that interview's participants (lowest-priority owner),
    # and concepts a record attributes to named people (asked before the participants).
    touched_by = defaultdict(list)
    attributed = defaultdict(list)
    for _label, rel, doc in records:
        meta = doc["meta"] or {}
        for a in meta.get("attribution") or []:
            t = resolve(bundle, rel or "", str(a.get("concept", "")))
            who = [people.canon(str(n)) for n in a.get("people") or []]
            if t and who:
                attributed[t] = list(dict.fromkeys(attributed[t] + [w for w in who if w]))
        names = [people.canon(p.get("name", "")) for p in meta.get("participants") or []]
        roles = {people.canon(p.get("name", "")): str(p.get("role", "")) for p in meta.get("participants") or []}
        names = [n for n in names if n and "chair" not in roles.get(n, "") and "OKF" not in roles.get(n, "")]
        for r in meta.get("relations") or []:
            if r.get("predicate") in ("produced", "updated"):
                t = resolve(bundle, rel or "", str(r.get("target", "")))
                if t:
                    touched_by[t] = list(dict.fromkeys(touched_by[t] + names))

    # 1. Open questions in Interview Records.
    for label, rel, doc in records:
        phase, in_open = None, False
        for line in doc["body"].splitlines():
            if line.startswith("## "):
                in_open = line[3:].strip().lower().startswith("open question")
                phase = None
                continue
            m = PHASE_RE.match(line)
            if m:
                phase = int(m.group(1))
                continue
            q = QUESTION_RE.match(line) if in_open else None
            if not q or "**Answered" in q.group("text"):
                continue
            ask = people.split(q.group("who"))
            gaps.append({"kind": "open", "phase": phase, "ask": ask, "shared": len(ask) > 1,
                         "question": q.group("text").strip(), "concept": label, "via": "named in record"})

    # 2. TRUST-17 norms missing for the Agent Role's tier.
    spec = load_norms()
    for row in trust_coverage(bundle, docs, spec):
        if "missing" not in row or not row["missing"]:
            continue
        ask, via = concept_people(row["rel"], row["meta"], people, touched_by, attributed)
        steward = str(row["trust"].get("N12") or "")
        named_steward = [f for f in people.full.values() if f in steward]
        if named_steward:
            ask, via = named_steward, "TRUST-17 N12 steward"
        for n in row["missing"]:
            gaps.append({"kind": "trust", "phase": n.get("care", 1), "ask": ask, "shared": len(ask) > 1,
                         "question": f"[{row['meta'].get('title', row['rel'])}] TRUST-17 {n['id']} ({n['title']}): {n['ask']}",
                         "concept": node_id(row["rel"]), "via": via, "norm": n["id"]})

    # 3. Stale, orphan and unverified concepts.
    nodes, links = build(bundle)
    degree = defaultdict(int)
    for link in links:
        degree[link["source"]] += 1
        degree[link["target"]] += 1
    for rel, doc in sorted(docs.items()):
        meta = doc["meta"] or {}
        if os.path.basename(rel) in RESERVED or meta.get("type") == RECORD_TYPE or not meta:
            continue
        if meta.get("status") == "deprecated":
            continue
        group = rel.split(os.sep, 1)[0] if os.sep in rel else "root"
        phase = PHASE_BY_GROUP.get(group, 2)
        title = meta.get("title", rel)
        ask, via = concept_people(rel, meta, people, touched_by, attributed)
        base = {"phase": phase, "ask": ask, "shared": len(ask) > 1, "concept": node_id(rel), "via": via}
        stale = meta.get("stale_after")
        if stale:
            try:
                dt = stale if isinstance(stale, datetime.datetime) else datetime.datetime.fromisoformat(str(stale).replace("Z", "+00:00"))
                dt = dt if dt.tzinfo else dt.replace(tzinfo=datetime.timezone.utc)
                if dt < now:
                    gaps.append({**base, "kind": "stale",
                                 "question": f"[{title}] was due for review on {str(stale)[:10]}. Is it still right? What changed?"})
            except ValueError:
                pass
        if degree[node_id(rel)] == 0 and group not in ("references",):
            gaps.append({**base, "kind": "orphan",
                         "question": f"[{title}] is linked to nothing. Which agent, playbook or service uses it, and what does it depend on?"})
        if meta.get("status") == "draft" and not meta.get("verified"):
            gaps.append({**base, "kind": "unverified", "listed": include_drafts or ask != [UNASSIGNED],
                         "question": f"[{title}] is an unreviewed draft. Is it right as written? Confirm, correct, or name its owner."})
    return gaps


def by_person(gaps, expert=None):
    out = defaultdict(list)
    for g in gaps:
        for who in g["ask"]:
            if expert and expert.lower() not in who.lower():
                continue
            out[who].append(g)
    return out


ORDER = {"open": 0, "trust": 1, "stale": 2, "orphan": 3, "unverified": 4}


def render(gaps, expert=None, include_drafts=False):
    lines = []
    groups = by_person(gaps, expert)
    counts = defaultdict(int)
    for g in gaps:
        counts[g["kind"]] += 1
    lines.append("# Interview queue")
    lines.append("")
    lines.append("Bundle gaps, all people: " + ", ".join(f"{k} {counts[k]}" for k in ORDER if counts[k]))
    for who in sorted(groups, key=lambda w: (w == UNASSIGNED, w)):
        items = groups[who]
        shown = [g for g in items if g["kind"] != "unverified" or g.get("listed")]
        hidden = len(items) - len(shown)
        lines.append("")
        lines.append(f"## {who} ({len(items)})")
        for phase in sorted({g["phase"] or 0 for g in shown}):
            lines.append("")
            lines.append(f"### CARE phase {phase}: {PHASE_NAME.get(phase, 'unspecified')}" if phase else "### Phase unspecified")
            for g in sorted((g for g in shown if (g["phase"] or 0) == phase), key=lambda g: (ORDER[g["kind"]], g["concept"])):
                also = " (shared)" if g["shared"] else ""
                lines.append(f"* `{g['kind']}`{also} {g['question']}  ({g['concept']})")
        if hidden:
            lines.append("")
            lines.append(f"* {hidden} unreviewed drafts not listed (--drafts to list them).")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bundle")
    ap.add_argument("--evidence", metavar="DIR",
                    help="records folder of the private evidence repository (Interview Records live there)")
    ap.add_argument("--expert", help="only this person's questions (first name or full name)")
    ap.add_argument("--kind", action="append", choices=list(ORDER), help="only these gap kinds (repeatable)")
    ap.add_argument("--drafts", action="store_true", help="list unreviewed drafts with no owner too")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = ap.parse_args(argv)
    gaps = collect(args.bundle, args.drafts, args.evidence)
    if args.kind:
        gaps = [g for g in gaps if g["kind"] in args.kind]
    if args.json:
        groups = by_person(gaps, args.expert)
        print(json.dumps({who: [{k: v for k, v in g.items() if k != "listed"} for g in items]
                          for who, items in sorted(groups.items())}, indent=2))
    else:
        sys.stdout.write(render(gaps, args.expert, args.drafts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
