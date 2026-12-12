#!/usr/bin/env python3
"""Graph RAG retrieval: hybrid search, then local expansion through the knowledge graph.

1. Hybrid search (rag_common.search) ranks the chunks; the top `seed_k` are the seeds.
2. Seed entities are the entities mentioned in the seed chunks (weight 1/rank) and the entities
   whose label occurs in the question (weight 1).
3. The weights spread along the graph edges for up to `hops` hops, halving at every hop.
4. A chunk's graph score comes from the entities it mentions. Final score = normalised hybrid
   score + `weight` * normalised graph score, so chunks the search missed can enter the top k.
5. Output: the top k chunks, plus the graph facts that connect the entities involved, each with its
   evidence quote and raw file.
"""

from __future__ import annotations

import argparse
import sys

import graph_common as gc
import rag_common as rc
from rag_query import describe

# Labels too generic to count as a mention in a question.
GENERIC_LABELS = {"file", "view", "tree", "folder", "data pane"}
HOPS, DECAY, WEIGHT, SEED_K, DEPTH = 2, 0.5, 0.25, 5, 50


def load_graph() -> dict:
    if not gc.GRAPH_JSON.is_file():
        raise SystemExit("No graph found. Run graph_extract.py and graph_build.py first.")
    return gc.read_json(gc.GRAPH_JSON)


def edge_visible(edge: dict, interface: str | None) -> bool:
    if not interface:
        return True
    return any(p["source"] == "taxonomy" or p.get("interface") == interface for p in edge["provenance"])


def spread(seeds: dict[str, float], adjacency: dict[str, list[str]], hops: int, decay: float) -> dict[str, float]:
    score = dict(seeds)
    frontier = dict(seeds)
    for _ in range(hops):
        nxt: dict[str, float] = {}
        for node, value in frontier.items():
            for other in adjacency.get(node, ()):
                new = value * decay
                if new > score.get(other, 0.0):
                    score[other] = new
                    nxt[other] = new
        frontier = nxt
    return score


def graph_search(
    questions: list[str], top_k: int, interface: str | None = None,
    hops: int = HOPS, decay: float = DECAY, weight: float = WEIGHT, seed_k: int = SEED_K,
) -> tuple[list[dict], dict]:
    graph = load_graph()
    chunks = {c.id: c for path in rc.raw_files() for c in rc.chunk_file(path)}
    base, info = rc.search(questions, DEPTH, "hybrid", interface)

    entities = graph["entities"]
    label_to_id = {}
    for eid, e in entities.items():
        for label in [e["label"], *e["aliases"]]:
            if label.lower() not in GENERIC_LABELS:
                label_to_id[label] = eid
    chunk_entities: dict[str, list[str]] = {}
    for eid, cids in graph["mentions"].items():
        for cid in cids:
            chunk_entities.setdefault(cid, []).append(eid)

    adjacency: dict[str, list[str]] = {}
    visible = [e for e in graph["edges"] if edge_visible(e, interface)]
    for e in visible:
        adjacency.setdefault(e["s"], []).append(e["o"])
        adjacency.setdefault(e["o"], []).append(e["s"])

    outputs = []
    for question, hits in zip(questions, base):
        base_score = {h["id"]: h["score"] for h in hits}
        top = max(base_score.values(), default=1.0)

        seeds: dict[str, float] = {}
        for rank, hit in enumerate(hits[:seed_k], 1):
            for eid in chunk_entities.get(hit["id"], ()):
                seeds[eid] = max(seeds.get(eid, 0.0), 1.0 / rank)
        for eid in gc.find_labels(question, label_to_id):
            seeds[eid] = 1.0
        reach = spread(seeds, adjacency, hops, decay)

        graph_score: dict[str, float] = {}
        for cid, eids in chunk_entities.items():
            if interface and chunks[cid].metadata.get("interface") != interface:
                continue
            values = sorted((reach[e] for e in eids if e in reach), reverse=True)
            if values:
                graph_score[cid] = values[0] + 0.1 * sum(values[1:])
        gtop = max(graph_score.values(), default=1.0)

        final = {
            cid: base_score.get(cid, 0.0) / top + weight * graph_score.get(cid, 0.0) / gtop
            for cid in set(base_score) | set(graph_score)
        }
        ranked = sorted(final, key=lambda cid: -final[cid])[:top_k]
        selected = {cid: chunks[cid] for cid in ranked}

        involved = {e for cid in ranked for e in chunk_entities.get(cid, ()) if e in reach}
        involved |= set(seeds)
        facts = [
            e for e in visible
            if e["s"] in involved and e["o"] in involved and (reach.get(e["s"], 0) > 0 and reach.get(e["o"], 0) > 0)
        ]
        facts.sort(key=lambda e: (-(reach[e["s"]] + reach[e["o"]]), e["p"] == "relatedTo"))
        triples = []
        for e in facts:
            raw = [p for p in e["provenance"] if p["source"] == "raw"]
            prov = raw[0] if raw else e["provenance"][0]
            triples.append({
                "subject": entities[e["s"]]["label"], "predicate": e["p"], "object": entities[e["o"]]["label"],
                "path": prov["path"], "evidence": prov.get("evidence", "taxonomy"),
                "scope": ", ".join(f"{k}={prov[k]}" for k in ("interface", "status", "version", "date") if k in prov),
            })

        top_seeds = {h["id"] for h in hits[:top_k]}
        outputs.append({
            "hits": [
                {
                    "id": cid, "text": c.text, "metadata": c.metadata, "score": final[cid],
                    "via": "seed" if cid in top_seeds else "graph",
                }
                for cid, c in selected.items()
            ],
            "triples": triples,
            "seed_entities": sorted(entities[e]["label"] for e in seeds),
        })
    return outputs, {**info, "graph_raw_commit": graph["raw_commit"], "graph_built_at": graph["built_at"]}


def main() -> int:
    parser = argparse.ArgumentParser(description="Graph RAG query over raw/ (hybrid search + graph expansion)")
    parser.add_argument("question")
    parser.add_argument("-k", "--top-k", type=int, default=5)
    parser.add_argument("--interface", choices=["new", "old", "mixed"], help="only use chunks and facts with this interface")
    parser.add_argument("--hops", type=int, default=HOPS)
    parser.add_argument("--max-facts", type=int, default=12)
    args = parser.parse_args()

    out, info = graph_search([args.question], args.top_k, args.interface, hops=args.hops)
    result = out[0]
    if not result["hits"]:
        print("No passages retrieved.")
        return 0
    for i, hit in enumerate(result["hits"], 1):
        print(f"[{i}] {describe(hit['metadata'])}  (score {hit['score']:.4f}, {hit['via']})")
        print(hit["text"].rstrip())
        print()
    if result["triples"]:
        print("Graph facts (each cites its raw file):")
        for t in result["triples"][:args.max_facts]:
            scope = f" [{t['scope']}]" if t["scope"] else ""
            print(f"  - {t['subject']} --{t['predicate']}--> {t['object']}  ({t['path']}{scope}: \"{t['evidence']}\")")
    print(f"\nIndex: raw@{info['raw_commit']}, graph built {info['graph_built_at']}, mode=graph", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
