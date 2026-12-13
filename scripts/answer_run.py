#!/usr/bin/env python3
"""Answer-quality run for dense vs hybrid plain RAG (see docs/comparison-protocol.md, sections 6 to 9).

  prepare  Retrieve once per question for both modes and write the frozen inputs:
           reports/answer-runs/freeze.json and inputs/<mode>-<batch>.md
  collect  Validate the answer files written by the answering sessions, then write the blind
           list (blind-answers.md) and, separately, the label key (key.json).

The answering sessions get one input file each and nothing else: the prompt, the questions and the
retrieved passages. They never see the expected answers. Add the blind sheet to the pilot workbook
with scripts/answers_to_xlsx.py.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
from datetime import datetime, timezone

import rag_common as rc
import rag_query
import rag_recall

RUN_DIR = rc.REPO_ROOT / "reports" / "answer-runs"
SYSTEMS = ("dense", "hybrid")
LABELS = "AB"
BATCH = 5
TOP_K = 5
MAX_WORDS = 250

SCOPE_RULE = (
    " Answer scope: if the passages answer the question for the new interface, give only that answer and "
    "leave out the old-interface one. If only old-interface material answers it, say so explicitly (for "
    "example 'Only the old interface is documented; not confirmed for the new interface') and still give "
    "that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage "
    "answers it for either interface. Never present old-interface material as new-interface behaviour."
)
PROMPT = rag_query.PROMPT + SCOPE_RULE
FORMAT = (
    f"Format: a short answer (at most {MAX_WORDS} words), then a line 'Sources:' with the raw file paths "
    "you used, or the single word 'Not documented' when no passage answers the question for either interface."
)


def passages_block(hits: list[dict]) -> str:
    return "\n\n".join(f"[{i}] {rag_query.describe(h['metadata'])}\n{h['text'].rstrip()}" for i, h in enumerate(hits, 1))


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(rc.REPO_ROOT), *args], capture_output=True, text=True).stdout.strip()


def write_json(path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cmd_prepare(_: argparse.Namespace) -> int:
    questions = [q for q, _, _ in rag_recall.CASES]
    retrieved, info = {}, {}
    for system in SYSTEMS:
        hits, info = rc.search(questions, TOP_K, system)
        retrieved[system] = [{"passages": passages_block(h), "paths": [x["metadata"]["path"] for x in h]} for h in hits]

    (RUN_DIR / "inputs").mkdir(parents=True, exist_ok=True)
    for system in SYSTEMS:
        for start in range(0, len(questions), BATCH):
            parts = [
                f"# Answering task\n\n{PROMPT}\n\n{FORMAT}\n\n"
                "Use only the text of this file. Do not open any other file, do not search the repository, "
                "and do not use outside knowledge about SolidOS. Answer every question independently.\n"
            ]
            for n in range(start, min(start + BATCH, len(questions))):
                parts.append(f"\n---\n\n## Question {n + 1}\n\n{questions[n]}\n\n### Passages\n\n{retrieved[system][n]['passages']}\n")
            (RUN_DIR / "inputs" / f"{system}-{start // BATCH + 1}.md").write_text("".join(parts), encoding="utf-8")

    write_json(RUN_DIR / "freeze.json", {
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "git_head": git("rev-parse", "HEAD"),
        "raw_commit": rc.raw_commit(),
        "embedding_model": info["embedding_model"],
        "top_k": TOP_K,
        "questions_sha": hashlib.sha1("\n".join(questions).encode()).hexdigest()[:12],
        "prompt": PROMPT,
        "format": FORMAT,
        "retrieved_paths": {s: [r["paths"] for r in retrieved[s]] for s in SYSTEMS},
    })
    print(f"{len(questions)} questions, inputs for {', '.join(SYSTEMS)} in {RUN_DIR / 'inputs'}")
    return 0


def cmd_collect(args: argparse.Namespace) -> int:
    questions = [q for q, _, _ in rag_recall.CASES]
    answers: dict[str, dict[int, dict]] = {s: {} for s in SYSTEMS}
    problems = 0
    for system in SYSTEMS:
        for path in sorted((RUN_DIR / "answers").glob(f"{system}-*.json")):
            for item in json.loads(path.read_text(encoding="utf-8")):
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
        order = list(SYSTEMS)
        rng.shuffle(order)
        key[f"Q{n}"] = dict(zip(LABELS, order))
        lines.append(f"\n---\n\n## Q{n}. {question}\n")
        for label, system in zip(LABELS, order):
            item = answers[system][n]
            sources = ", ".join(item.get("sources", [])) or "none"
            lines.append(f"\n**Answer {label}**\n\n{item['answer'].strip()}\n\nSources cited: {sources}\n")
    (RUN_DIR / "blind-answers.md").write_text("".join(lines), encoding="utf-8")
    write_json(RUN_DIR / "key.json", {"seed": args.seed, "key": key})
    write_json(RUN_DIR / "results.json", {s: [answers[s][n] for n in sorted(answers[s])] for s in SYSTEMS})
    print(f"wrote blind-answers.md, key.json, results.json in {RUN_DIR}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prepare").set_defaults(func=cmd_prepare)
    collect = sub.add_parser("collect")
    collect.add_argument("--seed", type=int, default=20261213)
    collect.set_defaults(func=cmd_collect)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
