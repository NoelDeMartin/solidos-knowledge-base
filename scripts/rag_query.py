#!/usr/bin/env python3
"""Query the plain-RAG index (see docs/comparison-protocol.md, section 4).

Without --answer, prints the retrieved passages only. With --answer, sends them to an
OpenAI-compatible chat endpoint (OpenAI, Ollama, LM Studio, ...). Configure it with
OPENAI_API_KEY, OPENAI_BASE_URL (optional) and RAG_LLM_MODEL (or --llm-model).
"""

from __future__ import annotations

import argparse
import os
import sys

import rag_common as rc

PROMPT = (
    "Answer using only the passages below. Give the file paths you used. "
    "If the passages do not answer the question, say 'Not documented'. "
    "Each passage lists its scope (interface, version, status); say which scope the answer applies to."
)


def retrieve(question: str, top_k: int, interface: str | None, mode: str) -> tuple[list[dict], dict]:
    results, info = rc.search([question], top_k, mode, interface)
    return results[0], info


def describe(meta: dict) -> str:
    scope = ", ".join(f"{k}={meta[k]}" for k in ("interface", "status", "date", "version") if k in meta)
    heading = f" > {meta['heading']}" if meta.get("heading") else ""
    return f"{meta['path']}{heading} [{scope or 'scope not documented'}]"


def answer(question: str, hits: list[dict], llm_model: str) -> str:
    from openai import OpenAI

    passages = "\n\n".join(
        f"[{i}] {describe(h['metadata'])}\n{h['text']}" for i, h in enumerate(hits, 1)
    )
    response = OpenAI().chat.completions.create(
        model=llm_model,
        temperature=0,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"Passages:\n\n{passages}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content


def main() -> int:
    parser = argparse.ArgumentParser(description="Query the plain-RAG index over raw/")
    parser.add_argument("question")
    parser.add_argument("-k", "--top-k", type=int, default=5)
    parser.add_argument("--mode", choices=["hybrid", "dense"], default="hybrid", help="hybrid = embeddings + BM25 keyword search")
    parser.add_argument("--interface", choices=["new", "old", "mixed"], help="only retrieve chunks with this interface")
    parser.add_argument("--answer", action="store_true", help="generate an answer with an LLM")
    parser.add_argument("--llm-model", default=os.environ.get("RAG_LLM_MODEL"))
    args = parser.parse_args()

    if args.answer and not args.llm_model:
        sys.exit("Set RAG_LLM_MODEL or pass --llm-model to use --answer.")

    hits, info = retrieve(args.question, args.top_k, args.interface, args.mode)
    if not hits:
        print("No passages retrieved.")
        return 0

    if args.answer:
        print(answer(args.question, hits, args.llm_model))
        print("\nPassages used:")
        for i, hit in enumerate(hits, 1):
            print(f"  [{i}] {describe(hit['metadata'])}")
    else:
        for i, hit in enumerate(hits, 1):
            print(f"[{i}] {describe(hit['metadata'])}  (score {hit['score']:.4f})")
            print(hit["text"].rstrip())
            print()
    print(f"\nIndex: raw@{info['raw_commit']}, {info['embedding_model']}, mode={args.mode}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
