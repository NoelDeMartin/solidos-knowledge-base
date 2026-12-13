"""Shared helpers for the Graph RAG variant (see docs/graph-rag.md).

The graph is built from the same chunks as the plain-RAG index (rag_common.chunk_file),
seeded with the concepts in config/taxonomy.ttl.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from rag_common import REPO_ROOT

GRAPH_DIR = REPO_ROOT / ".graph-index"
EXTRACT_DIR = GRAPH_DIR / "extractions"
BATCH_DIR = GRAPH_DIR / "batches"
GRAPH_JSON = GRAPH_DIR / "graph.json"
GRAPH_TTL = GRAPH_DIR / "graph.ttl"
TAXONOMY_TTL = REPO_ROOT / "config" / "taxonomy.ttl"

TAX_NS = "https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#"
KB_NS = "urn:solidos-kb:graph#"  # entities found in raw/ that the taxonomy does not have yet

# Fixed relation vocabulary. The extraction may not use anything else.
RELATIONS = {
    "partOf": "subject is a part, member or sub-type of object",
    "uses": "subject uses or depends on object (a technology, package or component)",
    "registeredIn": "subject is registered in or loaded by object",
    "renders": "subject displays or handles object (a pane and a content type)",
    "doesNotRender": "subject explicitly does not display or handle object",
    "requires": "subject needs object (a permission, a login, a condition)",
    "replaces": "subject replaces or has been renamed to object",
    "plannedFor": "subject is planned, decided or announced for object (a release or a later work item)",
    "relatedTo": "a stated link that fits none of the above",
}
KINDS = (
    "pane", "package", "feature", "content-type", "technology", "role",
    "action", "decision", "release", "concept", "other",
)

STOPWORDS = frozenset(
    "a an and are as at be but by can do does for from how i if in is it its me my of on or "
    "so that the their there this to was what when where which who why will with you your".split()
)


def slug(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def chunk_sha(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def norm(text: str) -> str:
    """Lowercase and collapse everything except letters and digits, for quote checks."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def load_taxonomy() -> dict[str, dict]:
    """Taxonomy concepts keyed by local name (e.g. 'Pane')."""
    from rdflib import Graph, Namespace
    from rdflib.namespace import SKOS

    g = Graph()
    g.parse(TAXONOMY_TTL, format="turtle")
    tax = Namespace(TAX_NS)

    def local(iri) -> str:
        return str(iri)[len(TAX_NS):]

    concepts: dict[str, dict] = {}
    for concept in g.subjects(SKOS.prefLabel, None):
        if not str(concept).startswith(TAX_NS) or concept == tax.SolidOSTaxonomy:
            continue
        pref = next(iter(g.objects(concept, SKOS.prefLabel)))
        concepts[local(concept)] = {
            "id": f"tax:{local(concept)}",
            "label": str(pref),
            "aliases": [str(a) for a in g.objects(concept, SKOS.altLabel)],
            "definition": next((str(d) for d in g.objects(concept, SKOS.definition)), ""),
            "broader": [local(b) for b in g.objects(concept, SKOS.broader)],
            "related": [local(r) for r in g.objects(concept, SKOS.related)],
        }
    return concepts


def label_regex(label: str) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(label) + r"(?![A-Za-z0-9])", re.I)


def find_labels(text: str, labels: dict[str, str]) -> set[str]:
    """Ids of entities whose label occurs in `text`. `labels` maps label -> entity id."""
    return {eid for label, eid in labels.items() if len(label) > 2 and label_regex(label).search(text)}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
