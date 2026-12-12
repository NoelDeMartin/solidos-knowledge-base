#!/usr/bin/env python3
"""Retrieval check for the plain-RAG baseline: does a chunk holding the expected
evidence appear in the top k, for dense (embeddings only) and hybrid (plus BM25) retrieval?

Gold chunks are chunks whose text matches the evidence regex for a question. The regexes
are a human-judgement mapping from the pilot question set's expected answers to raw/ text.
Questions with no evidence in raw/ have gold=None and are reported as corpus gaps.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

import rag_common as rc

KS = (5, 8, 10, 15, 30)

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

# Practice set for one-off calibration. Not part of the pilot set; never score the pilot against settings tuned here.
PRACTICE_CASES = [
    ("What does the Your stuff view display?", r"Private things", "user-guide-legacy/README"),
    ("Why would `solid-ui-error-state` appear?", r"lazy-loaded editor fails to start", None),
    ("How do we usually build our repos?", r"npm run build", None),
    ("When will SolidOS get dynamic panes?", r"dynamic loading panes \*\*next year before the Solid Symposium", None),
    ("Does SolidOS have as a focus new features?", r"not adding (new )?features", None),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Recall check for the plain-RAG index")
    parser.add_argument("--practice", action="store_true", help="use the practice questions instead of the pilot set")
    parser.add_argument("--json", help="write full per-question results to this file")
    parser.add_argument("--graph", action="store_true", help="also test Graph RAG retrieval (needs graph_build.py output)")
    args = parser.parse_args()

    cases = PRACTICE_CASES if args.practice else CASES
    chunks = {c.id: c for path in rc.raw_files() for c in rc.chunk_file(path)}
    questions = [q for q, _, _ in cases]
    depth = max(KS)
    ranked = {
        mode: [[h["id"] for h in hits] for hits in rc.search(questions, depth, mode)[0]]
        for mode in ("dense", "hybrid")
    }
    if args.graph:
        import graph_query

        results, _ = graph_query.graph_search(questions, depth)
        ranked["graph"] = [[h["id"] for h in r["hits"]] for r in results]
    modes = list(ranked)

    rows = []
    for i, (question, pattern, path_part) in enumerate(cases):
        gold = []
        if pattern:
            gold = [
                cid for cid, c in chunks.items()
                if re.search(pattern, c.text, re.I) and (not path_part or path_part in c.path)
            ]
        row = {"n": i + 1, "question": question, "gold": gold}
        for mode, per_question in ranked.items():
            ids = per_question[i]
            found = [ids.index(g) + 1 for g in gold if g in ids]
            row[mode] = min(found) if found else None
            row[f"{mode}_top8"] = ids[:8]
        rows.append(row)

    def cell(rank):
        return f"{rank:>5}" if rank else f"{'>' + str(depth):>5}"

    print(f"{'Q':>2} {'gold':>4} " + " ".join(f"{m:>6}" for m in modes) + "  note")
    for r in rows:
        if not r["gold"]:
            print(f"{r['n']:>2} {'-':>4} " + " ".join(f"{'-':>6}" for _ in modes) + "  no evidence in raw/ (corpus gap)")
        else:
            print(f"{r['n']:>2} {len(r['gold']):>4} " + " ".join(f"{cell(r[m]):>6}" for m in modes))
    scored = [r for r in rows if r["gold"]]
    print(f"\nQuestions with evidence in raw/: {len(scored)} of {len(rows)}")
    for k in KS:
        counts = {m: sum(1 for r in scored if r[m] and r[m] <= k) for m in modes}
        print(f"  recall@{k:<2}  " + "   ".join(f"{m} {counts[m]}/{len(scored)}" for m in modes))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
