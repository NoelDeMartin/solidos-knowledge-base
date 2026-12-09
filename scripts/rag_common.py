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


def raw_commit() -> str:
    """Commit hash of HEAD, plus a marker when `raw/` has uncommitted changes."""
    def git(*args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(REPO_ROOT), *args],
            capture_output=True, text=True, check=False,
        ).stdout.strip()

    commit = git("rev-parse", "HEAD") or "unknown"
    return f"{commit}+dirty" if git("status", "--porcelain", "--", "raw") else commit
