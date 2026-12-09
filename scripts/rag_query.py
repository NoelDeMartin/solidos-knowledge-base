#!/usr/bin/env python3
"""Query the plain-RAG index (see docs/comparison-protocol.md, section 4).

Without --answer, prints the retrieved passages only. With --answer, sends them to an
OpenAI-compatible chat endpoint (OpenAI, Ollama, LM Studio, ...). Configure it with
OPENAI_API_KEY, OPENAI_BASE_URL (optional) and RAG_LLM_MODEL (or --llm-model).
"""

from __future__ import annotations

import argparse
import json
import os
import sys

import chromadb
from sentence_transformers import SentenceTransformer

import rag_common as rc

PROMPT = (
    "Answer using only the passages below. Give the file paths you used. "
    "If the passages do not answer the question, say 'Not documented'. "
    "Each passage lists its scope (interface, version, status); say which scope the answer applies to."
)


def retrieve(question: str, top_k: int, interface: str | None) -> tuple[list[dict], dict]:
    info_path = rc.INDEX_DIR / "info.json"
    if not info_path.is_file():
        sys.exit("No index found. Run scripts/rag_index.py first.")
    info = json.loads(info_path.read_text(encoding="utf-8"))

    model = SentenceTransformer(info["embedding_model"])
    query = model.encode([question], normalize_embeddings=True).tolist()
    collection = chromadb.PersistentClient(path=str(rc.INDEX_DIR)).get_collection(rc.COLLECTION)
    result = collection.query(
        query_embeddings=query,
        n_results=top_k,
        where={"interface": interface} if interface else None,
    )
    hits = [
        {"text": doc, "metadata": meta, "distance": dist}
        for doc, meta, dist in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0]
        )
    ]
    return hits, info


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
    parser.add_argument("--interface", choices=["new", "old", "mixed"], help="only retrieve chunks with this interface")
    parser.add_argument("--answer", action="store_true", help="generate an answer with an LLM")
    parser.add_argument("--llm-model", default=os.environ.get("RAG_LLM_MODEL"))
    args = parser.parse_args()

    if args.answer and not args.llm_model:
        sys.exit("Set RAG_LLM_MODEL or pass --llm-model to use --answer.")

    hits, info = retrieve(args.question, args.top_k, args.interface)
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
            print(f"[{i}] {describe(hit['metadata'])}  (distance {hit['distance']:.3f})")
            print(hit["text"][:600].rstrip() + ("..." if len(hit["text"]) > 600 else ""))
            print()
    print(f"\nIndex: raw@{info['raw_commit']}, {info['embedding_model']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
