# AGENTS.md — SolidOS Wiki

Instructions for any AI agent working in this repository. Humans: see `docs/maintaining.md`.
## 1. Purpose

This repo holds a public, LLM-maintained wiki about SolidOS, built from public sources. The wiki is a **map and synthesis layer**. It does not replace the official documentation or the raw sources. Exact details (commands, versions, configuration values) must always be traceable to a raw source.

## 2. Layers and who may write where

| Path | Content | Agent may |
|---|---|---|
| `raw/` | Source snapshots, immutable | **Read only.** Add new files only during ingest; never edit or delete existing ones |
| `wiki/` | Compiled knowledge (OKF-compatible Markdown) | Read and write, **via pull request only** |
| `config/` | RDF: concepts, vocabulary, sources, SHACL shapes | **Read only.** Propose changes as a PR or issue; never edit directly |
| `AGENTS.md`, `docs/`, `.github/` | Rules and tooling | Read only |
| `reports/` | Lint output | Write |

Never push to `main`. Every change goes through a PR that a human reviews.

## 3. Roles (keep them separate)

- **Router:** fast, low-cost model. Decides which concepts and pages a source touches. Does not write wiki prose.
- **Writer:** model with sufficient reasoning and context for source synthesis and accurate, cited page updates from the router's plan.
- **Query agent:** read-only. Answers questions from the wiki and cited raw sources; never maintains the wiki during a query.
- **Linter:** use deterministic scripts for mechanical checks; use a model only for judgment checks such as contradictions and source support.

Copilot Fusion selects the model for each task at runtime; do not hard-code model names or add per-role model settings. Preserve the role boundaries and choose the least costly model that meets the task's needs:

1. Identify the role and keep its permissions and responsibilities unchanged.
2. Assess the work's complexity, required reasoning, amount of context, and need for speed.
3. Use a fast, low-cost model for bounded routing or straightforward checks. Use a more capable model when synthesis, nuanced source comparison, or substantial context is needed.
4. For linting, run available mechanical validators first; reserve model judgment for checks that require interpretation.
5. If the task exceeds the selected model's context or capability, use an appropriate more capable model or split the work along genuine task boundaries without weakening the role restrictions.

## 4. Source authority

Ranks are defined in `config/sources.ttl`. Default order:

- **For "how does it work now":** current technical docs > merged PRs and changelog > closed issues with a linked fix > meeting decisions > legacy user guide > chat.
- **For "why was it decided":** meeting decisions > issues > chat > docs.

If sources conflict, **do not silently merge**. Record both claims with their sources and scopes (section 9) and flag the page as disputed (`status: draft`, `x-solidos-status: disputed`; see section 5).

## 5. Page format (OKF-compatible)

The wiki is an OKF v0.3 bundle. Its bundle root is `wiki/`, and `wiki/index.md` pins `okf_version: "0.3"`. Field names follow the OKF v0.3 spec (`references/spec-v03.md` in the `okf-open-knowledge-format` skill). Keys that OKF does not define are extension keys named `x-solidos-<name>`.

```yaml
---
type: concept            # required by OKF; free-form, use a value from config/vocab.ttl (e.g. concept, decision, faq, known-issue)
title: Data browser
description: One-sentence summary.
sources:                 # raw files this page rests on; each entry needs `resource`
  - resource: ../../raw/issues/123.md      # path relative to this page (raw/ is outside the bundle root)
    id: issue-123                          # optional stable key
  - resource: ../../raw/meetings/2026-03-12.md
generated:
  by: agent/<name>       # who wrote it: agent/<name>
  at: "2026-12-08T10:00:00Z"   # last meaningful change, RFC 3339 with offset
# verified: omitted until a human adds [{ by: "human:<handle>", at: "<RFC 3339 timestamp>" }]
status: stable           # OKF lifecycle: draft | stable | deprecated (see mapping below)
# superseded_by: ../concepts/new-page.md   # only with status: deprecated
stale_after: 2027-06-01  # RFC 3339 date or date-time
x-solidos-concept: <IRI from config/taxonomy.ttl>   # links the page to its SKOS concept
x-solidos-status: current    # current | disputed | legacy
x-solidos-scope:
  versions: ">=2.0 <3.0"      # which SolidOS versions this describes
  period: 2025-01/2026-11     # optional date range
  interface: new              # new | old | mixed (see section 9)
---
```

Status mapping. OKF treats any `status` other than `stable` as not current, so the wiki states are split in two:

| Wiki state | `status` | `x-solidos-status` | Other |
|---|---|---|---|
| Current | `stable` | `current` | |
| Disputed (section 4) | `draft` | `disputed` | list both claims with sources and scopes |
| Legacy (section 9) | `stable` | `legacy` | `interface: old` in `x-solidos-scope` |
| Superseded (section 9) | `deprecated` | omit | `superseded_by` points to the replacement page |

Rules:

- Agent-written pages are **never** marked `verified`. Omit the `verified` key. Only a human adds a `verified` event.
- Timestamps are RFC 3339. A date-time must have an offset. Quote values that look like numbers or booleans.
- Keep extension keys when you edit an existing page. Do not remove keys you do not know.
- `index.md` and `log.md` are reserved files and are not concepts. `log.md` has no frontmatter. Only the bundle-root `index.md` has bundle frontmatter (`okf_version`, `title`, `description`, `license`).
- Every concept page sets `x-solidos-concept` to an existing concept IRI from `taxonomy.ttl`. Structural and collection pages that are not concepts do not need concept frontmatter. If a knowledge page has no matching taxonomy concept, do not invent an IRI or mark it as a concept; propose the concept for human review and add concept frontmatter only after it is added to the taxonomy (section 8).
- Never write personal handles or names from chats into wiki prose. Refer to "a maintainer" or "a contributor" and cite the raw file.

## 6. Citation rule

**Every factual claim carries a citation** to one or more raw files, inline (for example `[src: raw/issues/123.md]`). A claim without a source is not allowed; remove it or mark it `TODO: unsourced`.

Wiki-only claims (a synthesis across sources) must cite all sources they combine.

## 7. Operations

### 7.1 Ingest

Triggered by a maintainer, or by a schedule once enabled.

1. Read `config/sources.ttl` and `wiki/log.md`. List raw files not yet ingested. Treat anything not in the log as new, not just anything newer than the watermark.
2. **Route** (router model): for each new raw file, output a plan: which existing concepts it touches, which pages need updating, and any concept that is missing. Output the plan as a list; do not write pages yet.
3. **Write** (writer model): update only the pages in the plan. Follow sections 4–6 and 9.
4. Update `wiki/index.md` (one-line summary per page) and append to `wiki/log.md`.
5. Update the source's `ingestedThrough` in the PR description. Do not edit `config/` yourself; the maintainer applies it.
6. Open a PR. In the description list: files ingested, pages changed, conflicts found, concepts proposed.

**Stability check (pilot phase):** the maintainer may ask for the same sources to be ingested three times. Report which entities, page names and claims differ between runs. Differences mean the rules are too loose, so say which rule is ambiguous.

### 7.2 Query

- Read `wiki/index.md` first, then relevant pages.
- For exact details (versions, commands, settings), **follow the page's citations to the raw file** and answer from there.
- **Search for spelling variants before saying "not documented".** Search `raw/` and `wiki/` case-insensitively for variants of every key term in the question, not only its exact wording:
  - hyphen, space, joined and underscore forms: "context-free", "context free", "contextfree", "context_free";
  - singular and plural, British and American spelling ("colour", "color"), camelCase and kebab-case file names;
  - the `skos:altLabel` values in `taxonomy.ttl` and old names (for example "Your storage" and "Storage", "Databrowser" and "SolidOS");
  - the corrected spelling, if the question contains a typo.

  A pattern such as `context[-_ ]?free` covers the first group in one search. If a match is found, answer from it and cite it. Say "Not documented" only when the variant search finds nothing for either interface, and name the variants you tried.
- Answer with citations. Say which scope (version, period and interface: new, old or mixed) the answer applies to.
- Apply the answer scope rule of section 9: if a source answers for the new interface, give only that answer; if only old-interface material answers, say so and still give it. "Not documented" is the answer only when neither interface has one.
- Do not modify files during a query. If the answer is worth keeping, propose it as a new page in `wiki/analyses/` via a PR.

### 7.3 Lint

Mechanical checks (scripts, no AI judgment): broken links, missing required fields, invalid Turtle, SHACL violations, raw files modified, claims without citations, pages past `stale_after`, and terms found in `raw/` (headings, bold text, hyphenated or multi-word terms) that appear nowhere in `wiki/` or `taxonomy.ttl` under any spelling variant. List those terms as candidate concepts or alternative labels.

Judgment checks (agent): contradictions **within the same scope**, claims supported only by chat, closed issues described as open, newer sources that overturn a page, concepts mentioned repeatedly without a page.

Output: update `reports/lint-latest.md`. Open or update GitHub issues labeled `wiki-lint` for items needing a human decision.

### 7.4 Query (plain RAG mode)

Used only when a maintainer asks for a plain-RAG answer, for example for the comparison in `docs/comparison-protocol.md`. It replaces 7.2 for that question: do not read `wiki/`, and do not use model knowledge beyond the passages.

1. Retrieve with `.venv/bin/python scripts/rag_query.py "<question>"` (run from `scripts/` as `../.venv/bin/python rag_query.py`). Use `-k` for the number of passages (default 5) and `--interface new|old|mixed` only if the question names an interface. Retrieval is hybrid by default (embeddings plus BM25 keyword search); `--mode dense` uses embeddings only. If `.rag-index/` is missing, build it first with `rag_index.py`; setup is in `scripts/rag_requirements.txt`.
2. Run retrieval once per question. Do not tune, re-query with reworded text or add passages by hand, unless the maintainer asks for the decomposition variant.
3. Answer using only the retrieved passages. Give the file paths used. If the passages do not answer the question, say "Not documented".
4. State the scope (interface, version, status) of the passages used. Passages from `raw/user-guide-legacy/` describe the old interface (section 9).
5. Do not run `rag_query.py` with `--answer`; you are the answering model.

### 7.5 Query (Graph RAG mode)

Used only when a maintainer asks for a Graph RAG answer, for the comparison in `docs/comparison-protocol.md`. Like 7.4 it replaces 7.2 for that question: do not read `wiki/`, and do not use model knowledge beyond the passages and graph facts. Design and limits: `docs/graph-rag.md`.

1. Retrieve with `../.venv/bin/python graph_query.py "<question>"` (run from `scripts/`). Use `-k` for the number of passages (default 5) and `--interface new|old|mixed` only if the question names an interface. If `.graph-index/` is missing, build it first: `graph_extract.py prepare`, extraction as described in `docs/graph-rag.md`, `graph_extract.py check`, then `graph_build.py`.
2. Run retrieval once per question. Do not tune, re-query with reworded text or add passages by hand.
3. Answer using only the retrieved passages and graph facts. Every graph fact cites a raw file and an evidence quote; cite the raw file, never the graph. A fact with source `config/taxonomy.ttl` is a taxonomy link, not a claim from a source: do not use it as evidence for a factual answer.
4. Give the file paths used. If the passages and facts do not answer the question, say "Not documented".
5. State the scope (interface, version, status) of what you used. Passages and facts from `raw/user-guide-legacy/` describe the old interface (section 9).
6. Entities the graph marks as proposed are not taxonomy concepts. Propose them as in section 8; never treat them as concepts.

## 8. Concepts

`config/taxonomy.ttl` is maintained by humans. If you find a topic with no concept, a synonym that should be an `altLabel`, or a concept that should be split or merged, **propose it** in the PR description or an issue labeled `propose-concept`. Do not invent concept IRIs. When proposing a concept, also propose its spelling variants (hyphenated, spaced, joined) as `skos:altLabel` values, so that search and routing find it under any form.

## 9. Scoped contradictions

Differing statements are **not an error** if their scopes differ.

- Two claims conflict only if they overlap in scope (same version range and period) and say incompatible things.
- Different scopes: keep both, each labeled with its scope. Where one replaces the other, set `status: deprecated` on the old one and point `superseded_by` to the new one.
- Most specific scope wins when answering. If scopes are equal, authority order (section 4) decides, and the page notes the disagreement.
- The new interface is released, but some panes (for certain content types) have not been updated to it yet. Every page about a pane records `x-solidos-scope.interface` as `new`, `old` or `mixed`. Never assume a pane has been updated; if the sources do not say, write "not documented" for the new interface and apply the answer scope rule below.
- The legacy user guide describes the old interface. Mark every page derived from it `x-solidos-status: legacy` and `interface: old` (in `x-solidos-scope`), with the version it describes. Use it for questions about the old interface or for panes that are still old, and say so in the answer. For a question about the new interface, use it only as the answer scope rule below allows.
- **Answer scope (every query mode).** If the sources answer a question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example "Only the old interface is documented; not confirmed for the new interface") and still give that answer, even if you are not sure it is still correct. Write "not documented" only when no source answers it for either interface. Never present old-interface material as new-interface behaviour.
- Names changed between the interfaces (for example "Your storage" is now "Storage"). Keep both labels and say which interface each belongs to.

## 10. Takedown and deletion

Someone may ask to remove content (for example a chat excerpt). When a maintainer instructs you to remove a raw file:

1. Find every wiki page that cites it (search the citations).
2. Remove or rewrite each claim that depends only on that source.
3. Note the change in `wiki/log.md` without repeating the removed content.
4. Open a PR. A maintainer assesses whether Git history removal is warranted, following `docs/maintaining.md`.

## 11. Raw file headers

Issues:

```yaml
---
type: issue
url: https://github.com/<org>/<repo>/issues/<n>
state: closed            # open | closed
closed_by: <PR url or null>
version: <release or date>
date: YYYY-MM-DD
why_included: <one line>
---
```

Meetings: `type: meeting`, `url`, `date`, `attendees` (roles only if possible), source pod URL.
Chats: `type: chat`, `room`, `date range`, `url` if available. Handles are stripped before the file is added.
Docs and guides: `type: doc`, `url`, `commit`, `interface: old | new | mixed`.

## 12. Log format

`wiki/log.md` follows OKF: no frontmatter, one `## YYYY-MM-DD` heading per date, **newest date first** (add new dates at the top). One entry per operation: `ingest | query | lint`, files touched, PR link, and the model used for each task. Identify the model by its actual name and role (for example, `router: <model>; writer: <model>`); if a task used no model, record `model: none` (for example, a deterministic lint run).

## 13. When unsure

Do not guess. Ask in the PR description or open an issue. A flagged gap is better than a confident wrong page.