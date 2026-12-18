# SolidOS Knowledge Base aka LLM Wiki

This repository is the working knowledge base for the SolidOS project. It captures source material, concept definitions, project decisions, and queries in a format that is easy for humans and LLMs to maintain. It is based on [Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) but with some improvements, and the overall design is documented in [design.md](./docs/design.md).

**Maintainer site:** <https://solidos.github.io/knowledge-base/> (vocabulary, taxonomy, sources and an overview of the wiki; marked as AI-generated). The landing page is a faceted search for SolidOS users, see [docs/user-view.md](./docs/user-view.md); the maintainer view is described in [docs/maintaining.md](./docs/maintaining.md).

## Goal
The incipient goal was learning - how to create an improved LLM wiki and a RAG and throw a basic comparison to select what makes more sense for SolidOS.

### Setup

Raw files:
* [Old SolidOS user guide](https://github.com/SolidOS/userguide/blob/main/views/source/userguide.md) at a dedicated commit in time
* [Source pane Readme](https://github.com/SolidOS/source-pane/blob/main/README.md) 
* [Team meeting notes from 2026 Nov 25](https://solidos.solidcommunity.net/public/SolidOS%20team%20meetings/2026/2026_11_25.md)
See the `raw` forlder.

#### What was done

##### LLM Wiki
* see branch: `ingest3`
* I tried LLM wiki setup in 3 ways with a lower level model only, with a more powerful one and a combination of two. Details in [`reports/ingest-comaprison.md`](/reports/ingest-comparison.md). The combined one is better also according to research.

##### RAG
* see branch `rag1`
* I ended up using a hybrid approach which also uses the usual cosine distance and keyword search (BM25) merged with RRG (reciprocal rank fusion) because the results were slightly better and costs seemsed to be the same. (probably not the case in production?!)

##### Graph RAG
* see branch `rag2-graph`
* The graph is created by having the LLM read each chunk of the raw/ files and extract entities and relations from a fixed list, each with a verbatim evidence quote that a script checks against the chunk, and then merging them with the concepts from taxonomy.ttl into one graph.

### Conclusion
To make a good enough evaluation I had 26 questions to answer.

| Category | LLM wiki | Hybrid RAG | Graph RAG | LLM alone |
|---|---|---|---|---|
| **Useful** (Correct + Correctly not documented) | **17 (68%)** | **13 (52%)** | **13 (52%)** | **9** |
| **Harmful** (Wrong + Outdated + Invented) | **1 (4%)** | **3 (12%)** | **3 (12%)** | **4** |

See [`reports/final-evaluation.md`](/reports/final-evaluation.md) and full list of question in [`reports/SolidOS_wiki_pilot_questions_and_answers_scored.xls`](/reports/SolidOS_wiki_pilot_questions_and_answers_scored.xlsx)

Cost (from `answering-question-comparison.md`): wiki ingest was about 112 credits (88.3 + 23.4). RAG was 109.3 credits, or 82.2 for the hybrid. The cost is about the same, so quality and safety should decide.

The things is: LLM wki requires a lot of upfront processing and less token usage upon query which might fit our needs better since we do not have a SolidOS AI subscription so what we will implement has to be a bring your own model/subscription. And it should work and give good result also when used with a low model. 
Also, the SolidOS documentation is a finite stack of resources (we shall see about integrating chat or not) so maybe it will not grow out of proportions and have performance issues.

## Onto the Context Engineering task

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
