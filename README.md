# SolidOS Knowledge Base aka LLM Wiki

This repository is the working knowledge base for the SolidOS project. It captures source material, concept definitions, project decisions, and queries in a format that is easy for humans and LLMs to maintain. It is based on [Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) but with some improvements, and the overall design is documented in [design.md](./docs/design.md).

The goal is to keep a durable, reviewable record of:
- project concepts and terminology
- source material and provenance
- decisions and rationale
- known issues and recurring questions
- analysis outputs that can be reused by future agents

## Repository structure

```text
solidos-wiki/
├── README.md
├── LICENSE
├── AGENTS.md
├── config/
│   ├── taxonomy.ttl
│   ├── sources.ttl
│   ├── shapes.ttl
│   └── vocab.ttl
├── raw/
│   ├── docs/
│   ├── user-guide-legacy/
│   ├── meetings/
│   ├── chat/
│   └── issues/
├── wiki/
│   ├── index.md
│   ├── log.md
│   ├── concepts/
│   ├── decisions/
│   ├── known-issues.md
│   ├── faq.md
│   ├── glossary.md
│   └── analyses/
├── scripts/
│   ├── fetch_meetings.*
│   ├── frontmatter_to_rdf.*
│   └── validate.*
├── reports/
│   └── lint-latest.md
├── docs/
│   └── maintaining.md
└── .github/
    ├── workflows/
    │   ├── validate.yml
    │   ├── ingest.yml
    │   └── lint.yml
    ├── ISSUE_TEMPLATE/
    │   ├── add-source.yml
    │   ├── wrong-or-outdated.yml
    │   └── propose-concept.yml
    └── pull_request_template.md
```

## Operating principles

- Raw sources remain immutable and public.
- Wiki content is curated and maintained by humans and LLM-assisted workflows.
- Concept definitions derive from RDF/TTL and must be reflected in the wiki catalog.
- Every ingest, query, or lint action is logged in `wiki/log.md`.
- PRs must validate Turtle, SHACL, and link integrity before merge.

## How to work in this repo

1. Read `wiki/index.md` before answering questions or editing knowledge bases.
2. Concepts are updated in `config/taxonomy.ttl`. Files under `config/` are maintained by humans only; AI agents must not edit them and should propose changes in a PR description or an issue instead.
3. Preserve raw source artifacts in `raw/` and keep provenance intact.
4. Add new analyses to `wiki/analyses/` with a clear question and answer summary.
5. Record operational action in `wiki/log.md`.

## Maintainer workflow

See `docs/maintaining.md` for the ingestion and validation workflow.

## Licensing

This project is licensed under the MIT License. See `LICENSE` for details.
