#!/usr/bin/env python3
"""Answer-quality run for hybrid RAG, Graph RAG and the wiki (see docs/comparison-protocol.md, sections 6 to 9).

  prepare       Retrieve once per question for the two RAG systems and write the frozen inputs:
                reports/answer-runs/freeze.json and inputs/<system>-<batch>.md
  prepare-wiki  Write the wiki task files (inputs/wiki-<batch>.md) and record the wiki checkout
                (a git worktree of the wiki branch) in freeze.json.
  collect       Validate the answer files written by the answering sessions, then write the blind
                list (blind-answers.md) and, separately, the label key (key.json).

The RAG sessions get one input file each and nothing else: the prompt, the questions and the
retrieved passages (plus graph facts for Graph RAG). The wiki sessions get the questions and read the
wiki checkout as AGENTS.md section 7.2 says. No session sees the expected answers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
from datetime import datetime, timezone

import graph_common as gc
import graph_query as gq
import rag_common as rc
import rag_query
import rag_recall

RUN_DIR = rc.REPO_ROOT / "reports" / "answer-runs"
SYSTEMS = ("hybrid", "graph")
BLIND_SYSTEMS = (*SYSTEMS, "wiki")
LABELS = "ABC"
WIKI_BRANCH = "ingest3"
ANSWERING_MODEL = "claude-sonnet-5.5"  # every answering session is started with this model explicitly
WIKI_ROOT = rc.REPO_ROOT.parent / f"{rc.REPO_ROOT.name}-{WIKI_BRANCH}"  # git worktree of the wiki branch
BATCH = 5
TOP_K = 5
MAX_FACTS = 12
MAX_WORDS = 250

SCOPE_RULE = (
    " Answer scope: if the passages answer the question for the new interface, give only that answer and "
    "leave out the old-interface one. If only old-interface material answers it, say so explicitly (for "
    "example 'Only the old interface is documented; not confirmed for the new interface') and still give "
    "that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage "
    "answers it for either interface. Never present old-interface material as new-interface behaviour."
)
PROMPT_HYBRID = rag_query.PROMPT + SCOPE_RULE
PROMPT_GRAPH = (
    rag_query.PROMPT
    + " You also get graph facts. Each fact cites a raw file and an evidence quote; cite the raw file, "
    "never the graph. A fact whose source is config/taxonomy.ttl is a link between concepts, not a claim "
    "from a source: do not use it as evidence."
    + SCOPE_RULE
)
FORMAT = (
    f"Format: a short answer (at most {MAX_WORDS} words), then a line 'Sources:' with the raw file paths "
    "you used, or the single word 'Not documented' when no passage answers the question for either interface."
)


WIKI_TASK = """# Answering task (wiki)

You are the query agent of AGENTS.md section 7.2, working in the wiki checkout at {root}.
Read {root}/AGENTS.md sections 7.2 and 9 first, then answer with the procedure there: read
wiki/index.md first, then the relevant pages, and follow the pages' citations into raw/ for exact details.

Rules:
- Read-only. Do not edit, create or delete any file in the checkout. Do not use git.
- You may read only: AGENTS.md, wiki/, raw/ and config/taxonomy.ttl (for alternative labels). Do not open
  reports/, docs/, scripts/, .github/, any other directory, or any workbook or answer file.
- Use only what the wiki pages and raw files say. No outside knowledge about SolidOS.
- Answer every question independently.

{scope}

{format}
List in `sources` the raw/ file paths your answer rests on (not wiki pages); put the wiki pages you used in `wiki_pages`.
"""


def passages_block(hits: list[dict]) -> str:
    return "\n\n".join(f"[{i}] {rag_query.describe(h['metadata'])}\n{h['text'].rstrip()}" for i, h in enumerate(hits, 1))


def facts_block(triples: list[dict]) -> str:
    lines = []
    for t in triples[:MAX_FACTS]:
        if t["path"] == "config/taxonomy.ttl":
            lines.append(f"- {t['subject']} --{t['predicate']}--> {t['object']}  (source: config/taxonomy.ttl, taxonomy link)")
        else:
            scope = f" [{t['scope']}]" if t["scope"] else ""
            lines.append(f"- {t['subject']} --{t['predicate']}--> {t['object']}  (source: {t['path']}{scope}; evidence: \"{t['evidence']}\")")
    return "\n".join(lines) or "(none)"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(rc.REPO_ROOT), *args], capture_output=True, text=True).stdout.strip()


def cmd_prepare(_: argparse.Namespace) -> int:
    questions = [q for q, _, _ in rag_recall.CASES]
    hybrid, info = rc.search(questions, TOP_K, "hybrid")
    graph, ginfo = gq.graph_search(questions, TOP_K)

    retrieved = {
        "hybrid": [{"passages": passages_block(h), "paths": [x["metadata"]["path"] for x in h]} for h in hybrid],
        "graph": [
            {"passages": passages_block(g["hits"]), "facts": facts_block(g["triples"]),
             "paths": [x["metadata"]["path"] for x in g["hits"]]}
            for g in graph
        ],
    }
    (RUN_DIR / "inputs").mkdir(parents=True, exist_ok=True)
    for system in SYSTEMS:
        prompt = PROMPT_GRAPH if system == "graph" else PROMPT_HYBRID
        for start in range(0, len(questions), BATCH):
            parts = [
                f"# Answering task\n\n{prompt}\n\n{FORMAT}\n\n"
                "Use only the text of this file. Do not open any other file, do not search the repository, "
                "and do not use outside knowledge about SolidOS. Answer every question independently.\n"
            ]
            for n in range(start, min(start + BATCH, len(questions))):
                r = retrieved[system][n]
                parts.append(f"\n---\n\n## Question {n + 1}\n\n{questions[n]}\n\n### Passages\n\n{r['passages']}\n")
                if system == "graph":
                    parts.append(f"\n### Graph facts\n\n{r['facts']}\n")
            name = f"{system}-{start // BATCH + 1}"
            (RUN_DIR / "inputs" / f"{name}.md").write_text("".join(parts), encoding="utf-8")

    freeze = {
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "git_head": git("rev-parse", "HEAD"),
        "raw_commit": rc.raw_commit(),
        "embedding_model": info["embedding_model"],
        "graph_built_at": ginfo["graph_built_at"],
        "top_k": TOP_K,
        "answering_model": ANSWERING_MODEL,
        "branches": {b: git("rev-parse", b) for b in ("rag1", "rag2-graph", WIKI_BRANCH)},
        "graph": {"hops": gq.HOPS, "decay": gq.DECAY, "weight": gq.WEIGHT, "seed_k": gq.SEED_K, "max_facts": MAX_FACTS},
        "questions_sha": hashlib.sha1("\n".join(questions).encode()).hexdigest()[:12],
        "prompts": {"hybrid": PROMPT_HYBRID, "graph": PROMPT_GRAPH, "format": FORMAT},
        "retrieved_paths": {s: [r["paths"] for r in retrieved[s]] for s in SYSTEMS},
    }
    gc.write_json(RUN_DIR / "freeze.json", freeze)
    print(f"{len(questions)} questions, inputs for {', '.join(SYSTEMS)} in {RUN_DIR / 'inputs'}")
    return 0


def cmd_prepare_wiki(_: argparse.Namespace) -> int:
    if not WIKI_ROOT.is_dir():
        sys.exit(f"No wiki checkout at {WIKI_ROOT}. Create it with: git worktree add {WIKI_ROOT} {WIKI_BRANCH}")
    questions = [q for q, _, _ in rag_recall.CASES]
    task = WIKI_TASK.format(root=WIKI_ROOT, scope=SCOPE_RULE.strip().replace("passages", "wiki pages and raw files"), format=FORMAT)
    (RUN_DIR / "inputs").mkdir(parents=True, exist_ok=True)
    for start in range(0, len(questions), BATCH):
        parts = [task]
        for n in range(start, min(start + BATCH, len(questions))):
            parts.append(f"\n---\n\n## Question {n + 1}\n\n{questions[n]}\n")
        (RUN_DIR / "inputs" / f"wiki-{start // BATCH + 1}.md").write_text("".join(parts), encoding="utf-8")

    freeze = gc.read_json(RUN_DIR / "freeze.json")
    wiki_git = ["git", "-C", str(WIKI_ROOT)]
    freeze["wiki"] = {
        "branch": WIKI_BRANCH,
        "commit": subprocess.run([*wiki_git, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
        "uncommitted_changes": subprocess.run([*wiki_git, "status", "--porcelain"], capture_output=True, text=True).stdout.split(),
        "task": task,
    }
    gc.write_json(RUN_DIR / "freeze.json", freeze)
    print(f"wiki inputs written, checkout {WIKI_ROOT} at {freeze['wiki']['commit'][:8]}")
    return 0


def cmd_collect(args: argparse.Namespace) -> int:
    questions = [q for q, _, _ in rag_recall.CASES]
    answers: dict[str, dict[int, dict]] = {s: {} for s in BLIND_SYSTEMS}
    problems = 0
    for system in BLIND_SYSTEMS:
        for path in sorted((RUN_DIR / "answers").glob(f"{system}-*.json")):
            for item in gc.read_json(path):
                answers[system][item["n"]] = item
        for n in range(1, len(questions) + 1):
            item = answers[system].get(n)
            if not item or not str(item.get("answer", "")).strip():
                print(f"missing: {system} question {n}")
                problems += 1
            elif item.get("question") != questions[n - 1]:
                print(f"question text differs: {system} question {n}")
                problems += 1
    if problems:
        return 1

    rng = random.Random(args.seed)
    key, lines = {}, ["# Blind answer list\n", "Score each answer with the seven categories of the Scoring sheet. "
                      "The key is in key.json: do not open it until all answers are scored.\n"]
    for n, question in enumerate(questions, 1):
        order = list(BLIND_SYSTEMS)
        rng.shuffle(order)
        key[f"Q{n}"] = {label: system for label, system in zip(LABELS, order)}
        lines.append(f"\n---\n\n## Q{n}. {question}\n")
        for label, system in zip(LABELS, order):
            item = answers[system][n]
            sources = ", ".join(item.get("sources", [])) or "none"
            lines.append(f"\n**Answer {label}**\n\n{item['answer'].strip()}\n\nSources cited: {sources}\n")
    (RUN_DIR / "blind-answers.md").write_text("".join(lines), encoding="utf-8")
    gc.write_json(RUN_DIR / "key.json", {"seed": args.seed, "key": key})
    gc.write_json(RUN_DIR / "results.json", {s: [answers[s][n] for n in sorted(answers[s])] for s in BLIND_SYSTEMS})
    print(f"wrote blind-answers.md, key.json, results.json in {RUN_DIR}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prepare").set_defaults(func=cmd_prepare)
    sub.add_parser("prepare-wiki", help="write the wiki task files (needs the wiki worktree)").set_defaults(func=cmd_prepare_wiki)
    collect = sub.add_parser("collect")
    collect.add_argument("--seed", type=int, default=20261214)
    collect.set_defaults(func=cmd_collect)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
