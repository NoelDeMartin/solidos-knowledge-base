---
okf_version: "0.3"
title: SolidOS knowledge base
description: LLM-maintained map and synthesis of public SolidOS sources (docs, issues, meetings, legacy user guide). Start here for SolidOS questions, then follow citations to raw sources.
license: MIT
---
# Wiki index

This file is the canonical entry point for knowledge queries. Read it before answering questions or making changes.

## High-level map

- Concepts: see `wiki/concepts/`
- Decisions: see `wiki/decisions/`
- Analyses: see `wiki/analyses/`
- Known issues: `wiki/known-issues.md`
- FAQ: `wiki/faq.md`
- Glossary: `wiki/glossary.md`
- Raw evidence: `raw/`
- RDF metadata: `config/`

## Concepts

- `SolidOS`: the legacy guide's name for the Databrowser frontend and its interface for managing data on Solid Pods. [src: raw/user-guide-legacy/README.md]
- `Knowledge base`: the curated queryable corpus of facts.
- `Source`: an authoritative or semi-authoritative artifact kept with provenance.

## Workflow

- Keep raw public material under `raw/`.
- `config/` is maintained by humans. Propose changes to concepts or sources in a PR description or an issue; do not edit it.
- Write human-readable summaries in the wiki.
- Record ingest and lint actions in `wiki/log.md`.