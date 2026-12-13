#!/usr/bin/env python3
"""Prepare and check entity/relation extraction for the Graph RAG variant.

The extraction itself is done by the agent session, not by a script (no API key needed):

  1. `prepare`  writes .graph-index/guide.md (rules and taxonomy) and
                .graph-index/batches/batch-NN.json (chunks still to extract).
  2. The agent reads the guide and a batch and writes .graph-index/extractions/batch-NN.json:
     one record per chunk, in the format described in the guide.
  3. `check`    validates the records against the current chunks and the schema.

Records are keyed by chunk id and text hash, so unchanged chunks are never extracted twice.
"""

from __future__ import annotations

import argparse
import sys

import graph_common as gc
import rag_common as rc

BATCH_SIZE = 8

GUIDE = """# Extraction guide

Extract the entities and relations stated in each chunk. Write one record per chunk to
`.graph-index/extractions/<batch file name>` as a JSON list, in the order of the batch.

## Record format

```json
{{
  "chunk_id": "raw/docs/source-pane/README.md#0",
  "sha": "<sha from the batch>",
  "entities": [
    {{"label": "Source pane", "taxonomy": "SourcePane", "kind": "pane"}},
    {{"label": "Vite", "taxonomy": null, "kind": "technology"}}
  ],
  "relations": [
    {{"subject": "Source pane", "predicate": "uses", "object": "Vite",
      "evidence": "exact words copied from the chunk"}}
  ]
}}
```

## Rules

1. Use only what the chunk says. No model knowledge, no inference beyond the text.
2. `evidence` is a short passage (about 5 to 25 words) copied from the chunk text. It must
   be present in the chunk, ignoring case and punctuation. A relation without evidence is not allowed.
3. `taxonomy` is the local name of an existing concept below when the entity is that concept
   or one of its aliases; otherwise `null`. Never invent a taxonomy name.
4. Entities not in the taxonomy are still extracted when they carry facts (a package, a
   content type, a technology, a role, a release, a decision). Use the name as the chunk words it.
   Skip generic words and one-off details with no relation to anything else.
5. `subject` and `object` of a relation must be labels from the same record's `entities`.
6. `predicate` is one of the relations below. Use `relatedTo` only when nothing else fits.
7. Keep negations: "does not render X" is `doesNotRender`, never `renders`.
8. Do not copy handles or names of people. Roles only.
9. A chunk with nothing to extract gets empty lists.
10. Old-interface chunks (`interface: old`) are extracted like any other. The scope is
    attached to the facts by the build step, so do not mention it in the labels.

## Kinds

{kinds}

## Relations

{relations}

## Taxonomy concepts (local name: label; aliases)

{taxonomy}
"""


def all_chunks() -> list[rc.Chunk]:
    return [c for path in rc.raw_files() for c in rc.chunk_file(path)]


def load_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    for path in sorted(gc.EXTRACT_DIR.glob("*.json")):
        for record in gc.read_json(path):
            records[record["chunk_id"]] = {**record, "_file": path.name}
    return records


def validate_record(record: dict, chunk: rc.Chunk, taxonomy: dict) -> list[str]:
    problems = []
    if record.get("sha") != gc.chunk_sha(chunk.text):
        problems.append("stale: chunk text changed")
    labels = {}
    for entity in record.get("entities", []):
        label = entity.get("label", "").strip()
        if not label:
            problems.append("entity without label")
            continue
        labels[label.lower()] = label
        if entity.get("kind") not in gc.KINDS:
            problems.append(f"entity {label!r}: unknown kind {entity.get('kind')!r}")
        tax = entity.get("taxonomy")
        if tax is not None and tax not in taxonomy:
            problems.append(f"entity {label!r}: taxonomy {tax!r} does not exist")
    text = gc.norm(chunk.text)
    for rel in record.get("relations", []):
        name = f"{rel.get('subject')} {rel.get('predicate')} {rel.get('object')}"
        if rel.get("predicate") not in gc.RELATIONS:
            problems.append(f"relation {name!r}: unknown predicate")
        for end in ("subject", "object"):
            if str(rel.get(end, "")).lower() not in labels:
                problems.append(f"relation {name!r}: {end} is not in the entities")
        evidence = gc.norm(rel.get("evidence", ""))
        if not evidence or evidence not in text:
            problems.append(f"relation {name!r}: evidence not found in the chunk")
    return problems


def cmd_prepare(args: argparse.Namespace) -> int:
    taxonomy = gc.load_taxonomy()
    chunks = all_chunks()
    done = {} if args.all else {
        cid: r for cid, r in load_records().items()
    }
    pending = [
        c for c in chunks
        if not (c.id in done and done[c.id].get("sha") == gc.chunk_sha(c.text))
    ]

    gc.GRAPH_DIR.mkdir(exist_ok=True)
    (gc.GRAPH_DIR / "guide.md").write_text(GUIDE.format(
        kinds=", ".join(gc.KINDS),
        relations="\n".join(f"- `{k}`: {v}" for k, v in gc.RELATIONS.items()),
        taxonomy="\n".join(
            f"- {name}: {c['label']}" + (f"; {', '.join(c['aliases'])}" if c["aliases"] else "")
            for name, c in sorted(taxonomy.items())
        ),
    ), encoding="utf-8")

    for old in gc.BATCH_DIR.glob("batch-*.json"):
        old.unlink()
    gc.BATCH_DIR.mkdir(parents=True, exist_ok=True)
    batches: list[list[rc.Chunk]] = []
    for chunk in pending:
        if not batches or len(batches[-1]) >= BATCH_SIZE or batches[-1][0].path != chunk.path:
            batches.append([])
        batches[-1].append(chunk)
    for n, batch in enumerate(batches, 1):
        gc.write_json(gc.BATCH_DIR / f"batch-{n:02d}.json", [
            {
                "chunk_id": c.id,
                "sha": gc.chunk_sha(c.text),
                "path": c.path,
                "heading": c.heading,
                "interface": c.metadata.get("interface", "not documented"),
                "text": c.text,
            }
            for c in batch
        ])
    print(f"{len(chunks)} chunks, {len(chunks) - len(pending)} already extracted, "
          f"{len(pending)} pending in {len(batches)} batches ({gc.BATCH_DIR}).")
    return 0


def cmd_check(_: argparse.Namespace) -> int:
    taxonomy = gc.load_taxonomy()
    chunks = {c.id: c for c in all_chunks()}
    records = load_records()
    bad = 0
    for cid, record in sorted(records.items()):
        if cid not in chunks:
            print(f"{record['_file']}: {cid}: chunk no longer exists")
            bad += 1
            continue
        for problem in validate_record(record, chunks[cid], taxonomy):
            print(f"{record['_file']}: {cid}: {problem}")
            bad += 1
    missing = [cid for cid in chunks if cid not in records]
    entities = sum(len(r.get("entities", [])) for r in records.values())
    relations = sum(len(r.get("relations", [])) for r in records.values())
    print(f"\n{len(records)}/{len(chunks)} chunks extracted ({entities} entities, {relations} relations), "
          f"{len(missing)} missing, {bad} problems.")
    return 1 if bad or missing else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    prepare = sub.add_parser("prepare", help="write the guide and the batches still to extract")
    prepare.add_argument("--all", action="store_true", help="ignore existing extractions")
    prepare.set_defaults(func=cmd_prepare)
    sub.add_parser("check", help="validate the extraction records").set_defaults(func=cmd_check)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
