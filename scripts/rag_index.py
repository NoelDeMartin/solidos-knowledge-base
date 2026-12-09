#!/usr/bin/env python3
"""Build the plain-RAG index over raw/ (see docs/comparison-protocol.md, section 4).

The index is written to .rag-index/ (gitignored) and rebuilt from scratch on each run.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone

import chromadb
from sentence_transformers import SentenceTransformer

import rag_common as rc


def main() -> int:
    parser = argparse.ArgumentParser(description="Index raw/ for the plain-RAG baseline")
    parser.add_argument("--model", default=rc.DEFAULT_EMBEDDING_MODEL, help="sentence-transformers model name")
    parser.add_argument("--dry-run", action="store_true", help="chunk only; print stats and skip embedding")
    args = parser.parse_args()

    chunks = []
    for path in rc.raw_files():
        file_chunks = rc.chunk_file(path)
        chunks.extend(file_chunks)
        print(f"{path.relative_to(rc.REPO_ROOT)}: {len(file_chunks)} chunks")
    if not chunks:
        print("No chunks found under raw/.", file=sys.stderr)
        return 1
    print(f"Total: {len(chunks)} chunks from {len(rc.raw_files())} files")
    if args.dry_run:
        return 0

    model = SentenceTransformer(args.model)
    embeddings = model.encode(
        [rc.embed_text(c) for c in chunks], normalize_embeddings=True, show_progress_bar=True
    ).tolist()

    rc.INDEX_DIR.mkdir(exist_ok=True)
    client = chromadb.PersistentClient(path=str(rc.INDEX_DIR))
    try:
        client.delete_collection(rc.COLLECTION)
    except Exception:
        pass
    collection = client.create_collection(rc.COLLECTION, metadata={"hnsw:space": "cosine"})
    collection.add(
        ids=[c.id for c in chunks],
        documents=[c.text for c in chunks],
        embeddings=embeddings,
        metadatas=[c.metadata for c in chunks],
    )

    info = {
        "raw_commit": rc.raw_commit(),
        "embedding_model": args.model,
        "chunk_words": rc.CHUNK_WORDS,
        "overlap_words": rc.OVERLAP_WORDS,
        "chunks": len(chunks),
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    (rc.INDEX_DIR / "info.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    print(f"Index written to {rc.INDEX_DIR.relative_to(rc.REPO_ROOT)}/ ({info['raw_commit']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
