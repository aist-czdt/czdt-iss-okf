#!/usr/bin/env python3
"""Write each page's review state into its body, so every reader shows it.

Review state lives in front matter: `verified`, `status`, `generated` and `stale_after`. Some readers
do not return front matter to an agent (OpenWiki's MCP tools return page sections only). This tool
copies the state into a generated `## Review state` section at the end of each page, between markers,
so a person or an agent reading the page sees whether anyone has reviewed it.

It never changes front matter, and it writes nothing that depends on today's date, so the same bundle
always gives the same output.

Usage:
  python tools/okf_review.py bundle/czdt-ingest            rewrite the sections
  python tools/okf_review.py bundle/czdt-ingest --check    exit 1 if a section is missing or out of date

Run it after any change to a page's front matter, and after `ev_scaffold.py`.
"""
import argparse
import datetime
import os
import re
import sys

import yaml

RESERVED = {"index.md", "log.md"}
BEGIN, END = "<!-- review:generated -->", "<!-- /review:generated -->"
HEADING = "## Review state"
BLOCK_RE = re.compile(r"\n*" + re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n*", re.S)
HEAD_RE = re.compile(r"^---\n.*?\n---[ \t]*\n", re.S)


def day(value):
    """A date, datetime or ISO string as YYYY-MM-DD; None when it cannot be read."""
    if isinstance(value, datetime.datetime):
        return value.date().isoformat()
    if isinstance(value, datetime.date):
        return value.isoformat()
    m = re.match(r"\d{4}-\d{2}-\d{2}", str(value or ""))
    return m.group(0) if m else None


def reviews(meta):
    """The page's `verified` entries as (who, day) pairs, oldest first."""
    raw = meta.get("verified")
    if not raw:
        return []
    entries = raw if isinstance(raw, list) else [raw]
    out = []
    for entry in entries:
        if isinstance(entry, dict):
            who = re.sub(r"^human:", "", str(entry.get("by") or "").strip()) or "a person"
            out.append((who, day(entry.get("at"))))
        else:
            out.append((str(entry), None))
    return sorted(out, key=lambda pair: pair[1] or "")


def statement(meta):
    """The review state of one page as a short paragraph."""
    generated = meta.get("generated") if isinstance(meta.get("generated"), dict) else {}
    author, written = generated.get("by"), day(generated.get("at"))
    drafted = f"`{author}`" + (f" on {written}" if written else "") if author else None
    status = meta.get("status")
    done = reviews(meta)
    parts = []

    if done:
        who = "; ".join(name + (f" on {when}" if when else "") for name, when in done)
        parts.append(f"**Reviewed by a person.** Reviewed by {who}.")
        if drafted:
            parts.append(f"Drafted by {drafted}.")
        last = done[-1][1]
        if written and last and written > last:
            parts.append(f"The page was rewritten on {written}, after that review, so the review covers an earlier version.")
    else:
        parts.append("**Not reviewed by a person.**")
        parts.append(f"Drafted by {drafted}; nobody has checked it." if drafted
                     else "Its author is not recorded, and nobody has checked it.")
        if status == "stable":
            parts.append("Its `stable` status was set by the author, not by a reviewer.")

    if status == "deprecated":
        parts.append("The page is deprecated: it describes behavior that has been fixed or replaced.")
    stale = day(meta.get("stale_after"))
    if stale:
        parts.append(f"Check it again after {stale}.")
    return " ".join(parts)


def stamp(text):
    """The page text with a current review section; None when the file is not a knowledge page."""
    head = HEAD_RE.match(text)
    if not head:
        return None
    try:
        meta = yaml.safe_load(head.group(0).strip().strip("-")) or {}
    except yaml.YAMLError:
        return None
    if not isinstance(meta, dict) or not str(meta.get("type") or "").strip():
        return None
    body = BLOCK_RE.sub("\n", text[head.end():]).rstrip("\n")
    block = f"{BEGIN}\n{HEADING}\n\n{statement(meta)}\n{END}\n"
    return head.group(0) + (body + "\n\n" if body.strip() else "\n") + block


def pages(bundle):
    for folder, dirs, files in os.walk(bundle):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            if name.endswith(".md") and name not in RESERVED:
                yield os.path.join(folder, name)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("bundle")
    ap.add_argument("--check", action="store_true", help="change nothing; exit 1 if any page is out of date")
    args = ap.parse_args(argv)

    outdated, written, total = [], 0, 0
    for path in pages(args.bundle):
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        new = stamp(text)
        if new is None:
            continue
        total += 1
        if new == text:
            continue
        outdated.append(os.path.relpath(path, args.bundle))
        if not args.check:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(new)
            written += 1

    if args.check:
        for rel in outdated:
            print(f"review state out of date: {rel}")
        if outdated:
            print(f"{len(outdated)} of {total} pages: run python tools/okf_review.py {args.bundle}")
            return 1
        print(f"review state is current on {total} pages")
        return 0
    print(f"review state written on {written} of {total} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
