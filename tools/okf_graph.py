#!/usr/bin/env python3
"""Build a knowledge graph from an OKF bundle.

Nodes  = concept files (index.md / log.md excluded unless --include-indexes).
Edges  = typed `relations` frontmatter entries (bundle extension; OKF consumers
         ignore unknown keys) + untyped body links as `links_to`, skipped when a
         typed edge already connects the same pair.

Outputs (in --out):
  graph.json      nodes/links JSON (d3 / networkx node_link_graph compatible)
  graph.jsonld    JSON-LD for RDF stores
  graph.cypher    Neo4j MERGE script
  graph.graphml   GraphML for Gephi / yEd / networkx
"""
import argparse
import json
import os
import sys
from collections import Counter
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from okf_validate import LINK_RE, RESERVED, load_bundle, resolve  # noqa: E402

BASE_IRI = "urn:okf:czdt-ingest:"


def node_id(rel):
    return "/" + rel.replace(os.sep, "/")


def build(bundle, include_indexes=False):
    docs = load_bundle(bundle)
    nodes, links, typed_pairs = {}, [], set()

    def keep(rel):
        return rel in docs and (include_indexes or os.path.basename(rel) not in RESERVED)

    for rel, doc in sorted(docs.items()):
        if not keep(rel):
            continue
        meta = doc["meta"] or {}
        nodes[node_id(rel)] = {
            "id": node_id(rel),
            "type": meta.get("type", ""),
            "title": meta.get("title", os.path.splitext(os.path.basename(rel))[0]),
            "description": meta.get("description", ""),
            "status": meta.get("status", "stable"),
            "tags": meta.get("tags") or [],
            "group": rel.split(os.sep, 1)[0] if os.sep in rel else "root",
            "resource": meta.get("resource", ""),
        }

    for rel, doc in sorted(docs.items()):
        if not keep(rel):
            continue
        src = node_id(rel)
        for relation in (doc["meta"] or {}).get("relations") or []:
            target = resolve(bundle, rel, str(relation.get("target", "")))
            if target and keep(target):
                links.append({"source": src, "target": node_id(target),
                              "predicate": relation["predicate"], "typed": True})
                typed_pairs.add((src, node_id(target)))
        meta = doc["meta"] or {}
        if meta.get("type") == "Attested Computation":
            for predicate, ref in (("executed_with", (meta.get("executor") or {}).get("resource")),
                                   ("attested_by", (meta.get("attester") or {}).get("resource"))):
                target = resolve(bundle, rel, str(ref)) if ref else None
                if target and keep(target):
                    links.append({"source": src, "target": node_id(target), "predicate": predicate, "typed": True})
                    typed_pairs.add((src, node_id(target)))
        seen = set()
        for href in LINK_RE.findall(doc["body"]):
            target = resolve(bundle, rel, href)
            if not target or not keep(target):
                continue
            tgt = node_id(target)
            if tgt == src or (src, tgt) in typed_pairs or (tgt, src) in typed_pairs or tgt in seen:
                continue
            seen.add(tgt)
            links.append({"source": src, "target": tgt, "predicate": "links_to", "typed": False})
    return list(nodes.values()), links


def write_outputs(nodes, links, out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "graph.json"), "w") as fh:
        json.dump({"directed": True, "multigraph": True, "nodes": nodes, "links": links}, fh, indent=2)

    context = {"@vocab": BASE_IRI + "vocab/", "title": "http://purl.org/dc/terms/title",
               "description": "http://purl.org/dc/terms/description"}
    graph = []
    for n in nodes:
        entry = {"@id": BASE_IRI + n["id"], "@type": n["type"].replace(" ", ""), "title": n["title"],
                 "description": n["description"], "status": n["status"], "tags": n["tags"]}
        for link in links:
            if link["source"] == n["id"]:
                entry.setdefault(link["predicate"], []).append({"@id": BASE_IRI + link["target"]})
        graph.append(entry)
    with open(os.path.join(out, "graph.jsonld"), "w") as fh:
        json.dump({"@context": context, "@graph": graph}, fh, indent=2)

    def cy(s):
        return json.dumps(str(s))

    with open(os.path.join(out, "graph.cypher"), "w") as fh:
        fh.write("// Generated from OKF bundle. Load: cypher-shell < graph.cypher\n")
        fh.write("CREATE CONSTRAINT concept_id IF NOT EXISTS FOR (c:Concept) REQUIRE c.id IS UNIQUE;\n")
        for n in nodes:
            label = "".join(ch for ch in n["type"].title() if ch.isalnum()) or "Concept"
            fh.write(f"MERGE (c:Concept {{id: {cy(n['id'])}}}) SET c:{label}, c.title = {cy(n['title'])}, "
                     f"c.type = {cy(n['type'])}, c.status = {cy(n['status'])}, "
                     f"c.description = {cy(n['description'])};\n")
        for link in links:
            rel_type = link["predicate"].upper()
            fh.write(f"MATCH (a:Concept {{id: {cy(link['source'])}}}), (b:Concept {{id: {cy(link['target'])}}}) "
                     f"MERGE (a)-[:{rel_type}]->(b);\n")

    with open(os.path.join(out, "graph.graphml"), "w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">\n'
                 '  <key id="title" for="node" attr.name="title" attr.type="string"/>\n'
                 '  <key id="type" for="node" attr.name="type" attr.type="string"/>\n'
                 '  <key id="status" for="node" attr.name="status" attr.type="string"/>\n'
                 '  <key id="predicate" for="edge" attr.name="predicate" attr.type="string"/>\n'
                 '  <graph edgedefault="directed">\n')
        for n in nodes:
            fh.write(f'    <node id="{escape(n["id"])}"><data key="title">{escape(n["title"])}</data>'
                     f'<data key="type">{escape(n["type"])}</data><data key="status">{escape(n["status"])}</data></node>\n')
        for i, link in enumerate(links):
            fh.write(f'    <edge id="e{i}" source="{escape(link["source"])}" target="{escape(link["target"])}">'
                     f'<data key="predicate">{escape(link["predicate"])}</data></edge>\n')
        fh.write("  </graph>\n</graphml>\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bundle")
    ap.add_argument("--out", default="graph")
    ap.add_argument("--include-indexes", action="store_true")
    args = ap.parse_args(argv)
    nodes, links = build(args.bundle, args.include_indexes)
    write_outputs(nodes, links, args.out)

    degree = Counter()
    for link in links:
        degree[link["source"]] += 1
        degree[link["target"]] += 1
    print(f"nodes={len(nodes)} edges={len(links)} "
          f"typed={sum(l['typed'] for l in links)} untyped={sum(not l['typed'] for l in links)}")
    print("node types:", dict(Counter(n["type"] for n in nodes).most_common()))
    print("predicates:", dict(Counter(l["predicate"] for l in links).most_common()))
    print("top degree:", degree.most_common(8))
    orphans = [n["id"] for n in nodes if degree[n["id"]] == 0]
    print("orphans:", orphans or "none")
    print(f"wrote {args.out}/graph.json, graph.jsonld, graph.cypher, graph.graphml")
    return 0


if __name__ == "__main__":
    sys.exit(main())
