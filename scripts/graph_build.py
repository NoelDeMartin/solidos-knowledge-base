#!/usr/bin/env python3
"""Build the knowledge graph from the validated extractions (see docs/graph-rag.md).

Writes .graph-index/graph.json (used by graph_query.py) and .graph-index/graph.ttl (an RDF export).
Nodes are the taxonomy concepts plus the entities extracted from raw/ that the taxonomy does not
have yet (marked "proposed"; they are suggestions for a human, never taxonomy concepts).
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from datetime import datetime, timezone

import graph_common as gc
import graph_extract as ge
import rag_common as rc


def build(taxonomy_edges: bool = True) -> tuple[dict, list[str]]:
    taxonomy = gc.load_taxonomy()
    chunks = {c.id: c for c in ge.all_chunks()}
    records = ge.load_records()

    entities: dict[str, dict] = {}
    label_to_id: dict[str, str] = {}
    for name, concept in taxonomy.items():
        entities[concept["id"]] = {
            "label": concept["label"], "aliases": concept["aliases"], "kind": "concept",
            "taxonomy": True, "proposed": False,
        }
        for label in [concept["label"], *concept["aliases"]]:
            label_to_id[label.lower()] = concept["id"]

    warnings: list[str] = []
    mentions: dict[str, set[str]] = {}
    edges: dict[tuple[str, str, str], dict] = {}

    def entity_id(entity: dict) -> str:
        label = entity["label"].strip()
        if entity.get("taxonomy"):
            return taxonomy[entity["taxonomy"]]["id"]
        if label.lower() in label_to_id:
            return label_to_id[label.lower()]
        eid = f"kb:{gc.slug(label)}"
        if eid not in entities:
            entities[eid] = {"label": label, "aliases": [], "kind": entity["kind"], "taxonomy": False, "proposed": True}
        elif label != entities[eid]["label"] and label not in entities[eid]["aliases"]:
            entities[eid]["aliases"].append(label)
        label_to_id[label.lower()] = eid
        return eid

    for cid, record in sorted(records.items()):
        chunk = chunks.get(cid)
        if chunk is None:
            continue
        problems = ge.validate_record(record, chunk, taxonomy)
        if problems:
            warnings.append(f"skipped {cid}: {problems[0]}" + (f" (+{len(problems) - 1} more)" if len(problems) > 1 else ""))
            continue
        scope = {k: chunk.metadata[k] for k in ("interface", "status", "version", "date") if k in chunk.metadata}
        ids = {e["label"].strip().lower(): entity_id(e) for e in record["entities"]}
        for eid in ids.values():
            mentions.setdefault(eid, set()).add(cid)
        for rel in record["relations"]:
            key = (ids[rel["subject"].strip().lower()], rel["predicate"], ids[rel["object"].strip().lower()])
            if key[0] == key[2]:
                continue
            edge = edges.setdefault(key, {"s": key[0], "p": key[1], "o": key[2], "provenance": []})
            edge["provenance"].append({
                "source": "raw", "chunk_id": cid, "path": chunk.path,
                "evidence": rel["evidence"].strip(), **scope,
            })

    if taxonomy_edges:
        for concept in taxonomy.values():
            for parent in concept["broader"]:
                key = (concept["id"], "partOf", taxonomy[parent]["id"])
                edges.setdefault(key, {"s": key[0], "p": key[1], "o": key[2], "provenance": []})["provenance"].append(
                    {"source": "taxonomy", "path": "config/taxonomy.ttl"})
            for other in concept["related"]:
                key = (concept["id"], "relatedTo", taxonomy[other]["id"])
                edges.setdefault(key, {"s": key[0], "p": key[1], "o": key[2], "provenance": []})["provenance"].append(
                    {"source": "taxonomy", "path": "config/taxonomy.ttl"})

    graph = {
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "raw_commit": rc.raw_commit(),
        "entities": entities,
        "edges": list(edges.values()),
        "mentions": {eid: sorted(cs) for eid, cs in mentions.items()},
        "chunks": {
            cid: {"path": c.path, "heading": c.heading, "interface": c.metadata.get("interface", "not documented")}
            for cid, c in chunks.items()
        },
    }
    return graph, warnings


def export_ttl(graph: dict) -> None:
    from urllib.parse import quote

    from rdflib import RDF, Graph, Literal, Namespace, URIRef
    from rdflib.namespace import SKOS, XSD

    tax, kb = Namespace(gc.TAX_NS), Namespace(gc.KB_NS)
    g = Graph()
    g.bind("tax", tax)
    g.bind("kb", kb)
    g.bind("skos", SKOS)

    def node(eid: str) -> URIRef:
        prefix, name = eid.split(":", 1)
        return (tax if prefix == "tax" else kb)[name]

    def chunk_node(cid: str) -> URIRef:
        return URIRef(f"urn:solidos-kb:chunk:{quote(cid, safe='')}")

    for eid, entity in graph["entities"].items():
        if entity["proposed"]:
            g.add((node(eid), RDF.type, kb.ProposedEntity))
            g.add((node(eid), SKOS.prefLabel, Literal(entity["label"], lang="en")))
            g.add((node(eid), kb.kind, Literal(entity["kind"])))
            for alias in entity["aliases"]:
                g.add((node(eid), SKOS.altLabel, Literal(alias, lang="en")))
    for cid, chunk in graph["chunks"].items():
        g.add((chunk_node(cid), RDF.type, kb.Chunk))
        g.add((chunk_node(cid), kb.path, Literal(chunk["path"])))
        g.add((chunk_node(cid), kb.interface, Literal(chunk["interface"])))
    for eid, cids in graph["mentions"].items():
        for cid in cids:
            g.add((node(eid), kb.mentionedIn, chunk_node(cid)))
    for n, edge in enumerate(graph["edges"]):
        g.add((node(edge["s"]), kb[edge["p"]], node(edge["o"])))
        for m, prov in enumerate(edge["provenance"]):
            statement = kb[f"statement-{n}-{m}"]
            g.add((statement, RDF.type, kb.Statement))
            g.add((statement, RDF.subject, node(edge["s"])))
            g.add((statement, RDF.predicate, kb[edge["p"]]))
            g.add((statement, RDF.object, node(edge["o"])))
            g.add((statement, kb.source, Literal(prov["path"])))
            if "chunk_id" in prov:
                g.add((statement, kb.sourceChunk, chunk_node(prov["chunk_id"])))
                g.add((statement, kb.evidence, Literal(prov["evidence"])))
    g.serialize(destination=gc.GRAPH_TTL, format="turtle")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the knowledge graph from the extractions")
    parser.add_argument("--no-taxonomy-edges", action="store_true", help="do not seed broader/related links from taxonomy.ttl")
    args = parser.parse_args()

    graph, warnings = build(not args.no_taxonomy_edges)
    gc.write_json(gc.GRAPH_JSON, graph)
    export_ttl(graph)

    entities, edges = graph["entities"], graph["edges"]
    degree: Counter = Counter()
    for e in edges:
        degree[e["s"]] += 1
        degree[e["o"]] += 1
    covered = {cid for cids in graph["mentions"].values() for cid in cids}
    proposed = sorted(e["label"] for e in entities.values() if e["proposed"])
    raw_edges = [e for e in edges if any(p["source"] == "raw" for p in e["provenance"])]
    print(f"entities {len(entities)} ({len(proposed)} proposed), edges {len(edges)} ({len(raw_edges)} from raw/)")
    print(f"chunks with entities {len(covered)}/{len(graph['chunks'])}")
    print("most connected:", ", ".join(f"{entities[i]['label']} ({n})" for i, n in degree.most_common(8)))
    print(f"entities without edges: {sum(1 for i in entities if i not in degree)}")
    for w in warnings:
        print("warning:", w)
    (gc.GRAPH_DIR / "proposed-entities.txt").write_text("\n".join(proposed) + "\n", encoding="utf-8")
    print(f"wrote {gc.GRAPH_JSON.name}, {gc.GRAPH_TTL.name}, proposed-entities.txt in {gc.GRAPH_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
