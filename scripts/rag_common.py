"""Shared helpers for the plain-RAG baseline (see docs/comparison-protocol.md)."""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "raw"
INDEX_DIR = REPO_ROOT / ".rag-index"
COLLECTION = "raw"
DEFAULT_EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

# Chunk sizes are in words; roughly 1.3 tokens per word gives the protocol's 500 to 800 tokens.
CHUNK_WORDS = 450
OVERLAP_WORDS = 75

# Metadata copied from raw-file frontmatter onto every chunk.
META_KEYS = ("type", "url", "date", "version", "interface", "status", "commit")

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


@dataclass
class Chunk:
    id: str
    text: str
    path: str
    heading: str
    metadata: dict


def split_frontmatter(text: str) -> tuple[dict, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return {}, text[match.end():]
    return (data if isinstance(data, dict) else {}), text[match.end():]


def folder_defaults(path: Path) -> dict:
    """Metadata from the nearest `_source.md` above `path`, so folder-level facts
    such as `interface: old` reach files that carry no frontmatter of their own."""
    for parent in path.parents:
        source = parent / "_source.md"
        if source.is_file():
            meta, _ = split_frontmatter(source.read_text(encoding="utf-8"))
            return meta
        if parent == RAW_DIR:
            break
    return {}


def clean_meta(meta: dict) -> dict:
    """Chroma accepts only str, int, float and bool values."""
    return {k: str(meta[k]) for k in META_KEYS if meta.get(k) is not None}


def raw_files() -> list[Path]:
    files = []
    for path in sorted(RAW_DIR.rglob("*.md")):
        if path == RAW_DIR / "README.md" or path.name.startswith("_"):
            continue
        files.append(path)
    return files


def split_sections(body: str) -> list[tuple[str, str]]:
    """Split a Markdown body into (heading path, text) sections, ignoring `#` inside code fences."""
    sections: list[tuple[str, str]] = []
    stack: list[tuple[int, str]] = []
    current: list[str] = []
    in_fence = False

    def flush() -> None:
        text = "\n".join(current).strip()
        if text:
            sections.append((" > ".join(h for _, h in stack), text))
        current.clear()

    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
        heading = None if in_fence else HEADING_RE.match(line)
        if heading:
            flush()
            level = len(heading.group(1))
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, heading.group(2)))
        current.append(line)
    flush()
    return sections


def split_words(text: str, size: int, overlap: int) -> list[str]:
    words = text.split()
    if len(words) <= size:
        return [text]
    pieces, step = [], size - overlap
    for start in range(0, len(words), step):
        pieces.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return pieces


def chunk_file(path: Path) -> list[Chunk]:
    rel = path.relative_to(REPO_ROOT).as_posix()
    meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
    merged = clean_meta({**folder_defaults(path), **meta})
    chunks = []
    for heading, text in split_sections(body):
        for piece in split_words(text, CHUNK_WORDS, OVERLAP_WORDS):
            chunks.append(Chunk(
                id=f"{rel}#{len(chunks)}",
                text=piece,
                path=rel,
                heading=heading,
                metadata={**merged, "path": rel, "heading": heading},
            ))
    return chunks


def embed_text(chunk: Chunk) -> str:
    """Text that gets embedded: the heading path gives each chunk its context."""
    title = f"{chunk.path} | {chunk.heading}" if chunk.heading else chunk.path
    return f"{title}\n\n{chunk.text}"


STOPWORDS = frozenset(
    "a an and are as at be but by can do does for from how i if in is it its me my of on or "
    "so that the their there this to was what when where which who why will with you your".split()
)
RRF_K = 60  # reciprocal rank fusion constant


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS]


def search(
    questions: list[str], top_k: int, mode: str = "hybrid", interface: str | None = None, depth: int = 50
) -> tuple[list[list[dict]], dict]:
    """Retrieve for each question. `mode` is "dense" (embeddings only) or "hybrid"
    (embeddings plus BM25 keyword search, merged by reciprocal rank fusion)."""
    import json

    import chromadb
    from rank_bm25 import BM25Okapi
    from sentence_transformers import SentenceTransformer

    info_path = INDEX_DIR / "info.json"
    if not info_path.is_file():
        raise SystemExit("No index found. Run scripts/rag_index.py first.")
    info = json.loads(info_path.read_text(encoding="utf-8"))
    collection = chromadb.PersistentClient(path=str(INDEX_DIR)).get_collection(COLLECTION)
    where = {"interface": interface} if interface else None

    stored = collection.get(where=where, include=["documents", "metadatas"])
    docs = {i: (d, m) for i, d, m in zip(stored["ids"], stored["documents"], stored["metadatas"])}
    depth = min(depth, len(docs))

    model = SentenceTransformer(info["embedding_model"])
    dense = collection.query(
        query_embeddings=model.encode(questions, normalize_embeddings=True).tolist(),
        n_results=depth,
        where=where,
    )

    bm25 = None
    if mode == "hybrid":
        ids = list(docs)
        bm25 = BM25Okapi([tokenize(f"{docs[i][1].get('path', '')} {docs[i][1].get('heading', '')} {docs[i][0]}") for i in ids])

    results = []
    for q, question in enumerate(questions):
        dense_ids = dense["ids"][q]
        scores: dict[str, float] = {}
        for rank, cid in enumerate(dense_ids, 1):
            scores[cid] = scores.get(cid, 0.0) + 1.0 / (RRF_K + rank)
        if bm25:
            keyword = bm25.get_scores(tokenize(question))
            order = sorted(range(len(ids)), key=lambda n: -keyword[n])
            for rank, n in enumerate((n for n in order if keyword[n] > 0), 1):
                if rank > depth:
                    break
                scores[ids[n]] = scores.get(ids[n], 0.0) + 1.0 / (RRF_K + rank)
        ranked = sorted(scores, key=lambda cid: -scores[cid]) if bm25 else dense_ids
        results.append([
            {"id": cid, "text": docs[cid][0], "metadata": docs[cid][1], "score": scores[cid]}
            for cid in ranked[:top_k]
        ])
    return results, info


def raw_commit() -> str:
    """Commit hash of HEAD, plus a marker when `raw/` has uncommitted changes."""
    def git(*args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(REPO_ROOT), *args],
            capture_output=True, text=True, check=False,
        ).stdout.strip()

    commit = git("rev-parse", "HEAD") or "unknown"
    return f"{commit}+dirty" if git("status", "--porcelain", "--", "raw") else commit
