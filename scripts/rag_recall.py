#!/usr/bin/env python3
"""Retrieval check for the plain-RAG baseline: does a chunk holding the expected
evidence appear in the top k, and is that evidence visible in what `rag_query.py` prints?

Gold chunks are chunks whose text matches the evidence regex for a question. The regexes
are a human-judgement mapping from the pilot question set's expected answers to raw/ text.
Questions with no evidence in raw/ have gold=None and are reported as corpus gaps.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

import chromadb
from sentence_transformers import SentenceTransformer

import rag_common as rc

PRINT_CHARS = 600  # what rag_query.py printed before the full-text fix; kept to measure the truncation effect

# (question, evidence regex, optional path substring the gold chunk must be in)
CASES = [
    ("In the current release, from the Databrowser, how do I get to the files and folders in my pod?", None, None),
    ("Does the current mashlib version display all my storages?", None, None),
    ("How do I display more of my own storages in SolidOS?", r"space:storage", None),
    ("How can I view a private resource?", r"data to which you have permission to access, you must log in", None),
    ("Why can I not access someone's resource in their storage?", r"control who can access", "sharing"),
    ("Why can it happen that I do not see a specific view for a given type of resource?", r"options presented to you when viewing data can be customised", None),
    ("Can SolidOS display docx files now?", r"dedicated office pane|separate branch", None),
    ("Why is human readable pane not rendering videos?", r"only \*\*text content types\*\*", None),
    ("What does the source-pane do?", r"source code editor", None),
    ("What bundler does SolidOS stack use?", r"- Vite|migrate all repos to vite", None),
    ("Why would an error message appear if I try to save a HTML page?", r"error message", "source"),
    ("How can I view a Turtle file?", r"can be viewed and edited via the Source view", None),
    ("Can I see JSON in a color coded syntax in SolidOS next release?", r"colour-coded", None),
    ("What text content types can human readable pane render?", r"iframe", "meetings"),
    ("What text content types does human readable pane not render?", None, None),
    ("What new content types can SolidOS display?", r"PDF redesign|Word \(\.docx\) support", None),
    ("Is there a chat functionality in the file explorer?", r"\[Chat\]\(\./views/chat", None),
    ("Why do I need access to a reyource?", r"control who can access", "sharing"),
    ("How do I delete a resource?", r"hover your mouse cursor to the left of the", "underthehood"),
    ("Why do I need context free functionality?", r"even if you have navigated to a different Pod", None),
    ("How does SolidOS decide which pane to show for a selected item?", r"well-known type|MIME metadata", None),
    ("Why is there a tree file structure shown on the left side of the file explorer?", None, None),
    ("Can I switch to a different pane for the same resource?", None, None),
    ("Which mashlib release will contain the docx release?", r"dedicated office pane|separate branch", None),
    ("Why do some files open automatically and some not?", r"well-known type", None),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Recall check for the plain-RAG index")
    parser.add_argument("--depth", type=int, default=30, help="how many ranks to retrieve per question")
    parser.add_argument("--json", help="write full per-question results to this file")
    args = parser.parse_args()

    info = json.loads((rc.INDEX_DIR / "info.json").read_text(encoding="utf-8"))
    chunks = {c.id: c for path in rc.raw_files() for c in rc.chunk_file(path)}
    model = SentenceTransformer(info["embedding_model"])
    collection = chromadb.PersistentClient(path=str(rc.INDEX_DIR)).get_collection(rc.COLLECTION)

    questions = [q for q, _, _ in CASES]
    result = collection.query(
        query_embeddings=model.encode(questions, normalize_embeddings=True).tolist(),
        n_results=args.depth,
    )

    rows = []
    for i, (question, pattern, path_part) in enumerate(CASES):
        ranked = result["ids"][i]
        gold = []
        if pattern:
            gold = [
                cid for cid, c in chunks.items()
                if re.search(pattern, c.text, re.I) and (not path_part or path_part in c.path)
            ]
        ranks = [ranked.index(g) + 1 for g in gold if g in ranked]
        best = min(ranks) if ranks else None
        best_id = ranked[best - 1] if best else None
        visible = None
        if best_id:
            visible = bool(re.search(pattern, chunks[best_id].text[:PRINT_CHARS], re.I))
        rows.append({
            "n": i + 1, "question": question, "gold": gold, "best_rank": best,
            "best_chunk": best_id, "evidence_in_printed_text": visible,
            "top8": ranked[:8],
        })

    print(f"{'Q':>2} {'gold':>4} {'rank':>5}  top5 top8  visible  note")
    for r in rows:
        if not r["gold"]:
            note = "no evidence in raw/ (corpus gap)"
            print(f"{r['n']:>2} {'-':>4} {'-':>5}   -    -      -      {note}")
            continue
        rk = r["best_rank"]
        print(
            f"{r['n']:>2} {len(r['gold']):>4} {rk if rk else '>'+str(args.depth):>5}   "
            f"{'Y' if rk and rk <= 5 else 'n'}    {'Y' if rk and rk <= 8 else 'n'}      "
            f"{'Y' if r['evidence_in_printed_text'] else ('n' if r['evidence_in_printed_text'] is False else '-')}"
            f"      {r['best_chunk'] or ''}"
        )
    scored = [r for r in rows if r["gold"]]
    print(f"\nQuestions with evidence in raw/: {len(scored)} of {len(rows)}")
    for k in (5, 8, 10, 15, 30):
        hit = sum(1 for r in scored if r["best_rank"] and r["best_rank"] <= k)
        print(f"  recall@{k}: {hit}/{len(scored)}")
    shown = sum(1 for r in scored if r["best_rank"] and r["best_rank"] <= 8 and r["evidence_in_printed_text"])
    print(f"  in top 8 AND visible in the {PRINT_CHARS}-char printout: {shown}/{len(scored)}")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
