# SolidOS Wiki: Additions to Karpathy's LLM Wiki

## Baseline (Karpathy, April 2026)

- Three layers: immutable raw sources, an LLM-maintained wiki, a schema file (CLAUDE.md / AGENTS.md)
- Three operations: ingest, query, lint
- `index.md` (catalog) and `log.md` (chronological record)
- Good query answers filed back into the wiki
- Plain Markdown in git, with frontmatter

Everything below is added on top of that.

## Sources and raw material

- **Source authority order.** Conflicts are recorded inline with both claims, sources and scopes, not silently merged. A source that contradicts a taxonomy definition, a word that belongs in an `altLabel` and a missing concept each open their own proposal PR (labels `wiki-dispute` and `propose-concept`); the affected page is `draft` (and `x-solidos-status: disputed` for a dispute) only while that PR is open.
- **Per-source handling.** Matrix chats are grouped into threads, issues are hand-picked, meeting notes carry their date.
- **Reference-or-snapshot rules.** Git docs are referenced by commit hash, pod notes by URL and date, hand-picked material is saved as a text snapshot.
- **Legacy guide handling.** The old user guide describes the old interface. On concept pages its claims are labeled `old interface` inline; non-concept pages derived from it are marked `interface: old` in `x-solidos-scope`. For a new-interface question it is used only as the answer-scope rule below allows: when nothing documents the new interface, its answer is given and clearly labelled as old-interface.
- **Issue header format.** URL, state, closing PR, version, date, why included.
- **Watermark per source.** Records how far each source has been ingested. A check also looks for files missing from the log, not just files newer than the watermark.

## Data model

- **RDF layer in `config/`.** SKOS concept list, sources and schedule config, SHACL shapes, and a small vocabulary of own terms.
- **Human-owned concepts with stable IRIs.** The agent proposes concepts but never invents them. Pages link to them through an `x-solidos-concept` frontmatter key.
- **OKF v0.3 bundle.** The bundle root is `wiki/`, and `wiki/index.md` pins `okf_version: "0.3"`. Pages use the OKF fields `type`, `sources`, `generated`, `verified`, `status` and `stale_after`. SolidOS-specific keys are extension keys named `x-solidos-<name>` (`x-solidos-concept`, and `x-solidos-scope` on non-concept pages only).
- **Status mapping.** OKF only knows `draft`, `stable` and `deprecated`. Only the OKF `status` is used. Concept pages with a recorded conflict stay `stable`; `draft` is only for non-concept analysis pages that cannot reconcile sources. Legacy-guide material is marked as old interface (inline on concept pages, `x-solidos-scope` elsewhere) and the page stays `stable`, and superseded pages are `deprecated` with `superseded_by`.

## Governance

- **PR-only changes.** The agent never pushes to `main`. `config/` is read-only for it. CI rejects edits to existing raw files.
- **Human sign-off.** Agent-written pages are never marked `verified`.
- **Maintainers first, other audiences later.** Issue templates for adding a source, reporting a wrong page and proposing a concept.
- **Takedown runbook.** Removing a source also removes the claims derived from it, since the repo is public.
- **No handles or names from chats** in wiki prose. An explicit license for the repo.

## Quality rules

- **A citation for every factual claim.** Exact details are answered by following the citation to the raw file.
- **Scoped contradictions.** Version, period and interface are stated on each claim on concept pages, and in `x-solidos-scope` on non-concept pages. Only same-scope conflicts count as errors, and the most specific scope wins.
- **Interface scope.** Each claim on a concept page says whether it describes the new interface or the old one; non-concept pages record it in `x-solidos-scope`. The new interface is released, but some panes are not updated yet, so this is tracked per pane.
- **Answer scope.** Every model, in every query mode (wiki, plain RAG, Graph RAG), follows one rule. If the sources answer a question for the new interface, only that answer is given. If only old-interface material answers it, the answer says so explicitly and still gives it, even if it may no longer be correct. "Not documented" is used only when no source answers it for either interface. Old-interface material is never presented as new-interface behaviour. Rule text: `AGENTS.md` section 9; it is part of the prompt of every system in the comparison.
- **Separate roles.** Fast router, stronger writer, read-only query agent, linter.
- **Stability test.** Ingest the same sources three times and diff the results.
- **Two kinds of lint.** Scripted mechanical checks versus AI judgment checks.

## Process

- **Pilot one topic** with 20 to 30 real questions. Compare the wiki against plain RAG and the LLM alone. Measure cost as well as quality.
- **Build order.** Run ingest manually first, add `validate.yml`, automate only afterwards.

## Graph RAG (experimental variant)

A third way for knowledge to reach the model, next to the wiki and plain RAG. It is built on its own branch, `rag2-graph`, which is never merged: `main` only records what each branch did and the evaluation of all of them. The implementation details are in `docs/graph-rag.md` on that branch.

- **Same sources as plain RAG.** The graph is built from `raw/` only, with the same chunks as the plain-RAG index, so the comparison differs in one thing: how knowledge reaches the model. The wiki is not a source.
- **Seeded with the taxonomy.** Every concept in `config/taxonomy.ttl` is a node, with its labels, `broader` and `related` links. The taxonomy stays read-only; entities found in `raw/` that it lacks are marked *proposed* and are suggestions for a human (`AGENTS.md` section 8), never concepts and never given an IRI.
- **Fixed relation list.** `partOf`, `uses`, `registeredIn`, `renders`, `doesNotRender`, `requires`, `replaces`, `plannedFor`, `relatedTo`. Extraction may not use others.
- **Every raw-sourced edge carries provenance:** the chunk, the raw file, a verbatim evidence quote and the chunk's scope (interface, status, version, date). A script rejects any relation whose quote is not in the chunk. Edges from the taxonomy are links, not claims, and are never used as evidence.
- **Extraction by the agent session.** No API key and no extraction script that calls a model. A script prepares the chunks and validates the result; the records are keyed by chunk hash, so unchanged chunks are not extracted again. The extraction records are the costly artifact and are tracked in git; the graph is rebuilt from them.
- **Store without a server.** rdflib and NetworkX: `graph.json` for retrieval and `graph.ttl` as an RDF export, both generated into a gitignored folder.
- **Local expansion, not community summaries.** Hybrid search finds the best chunks, their entities are expanded for up to two hops along the graph, and chunks that mention the reached entities are added to the ranking. The model receives the raw passages plus the connecting facts, each citing its raw file. Community summaries (Microsoft GraphRAG style) were rejected: they add an LLM-written layer that overlaps with the wiki and answers from summaries instead of raw text, which conflicts with the rule that exact details trace to raw.
- **Frozen before scoring.** Settings (two hops, 0.5 decay per hop, graph weight 0.25, five seed chunks) were calibrated once on five practice questions that are not in the pilot set, then fixed.
- **Same answer rules.** The answer-scope rule (`AGENTS.md` section 9) is part of its prompt, like every other system's.
- **Status (2026-12-13).** Retrieval check on the 25 pilot questions: graph recall is not clearly better than hybrid (better at top 8, worse at top 5). Blind human scoring of the answers: Graph RAG had 13 useful and 3 harmful answers out of 25, the same as hybrid RAG (13 and 3) and below the wiki (17 and 1). See `reports/final-evaluation.md`.

## Later or optional

- Drift check: compare merged PRs against the docs.
- Rendered GitHub Pages site.
- MCP server over the repo.
- Search (e.g. qmd) once the index file is no longer enough.

## Decided

- Pilot topic: the file explorer (storage, tree on the left, panes on the right).
- IRI base: the maintainer's pod (`taxonomy.ttl` and `knowledgebasevocabulary.ttl`).

## Resolved

- Field names verified against the OKF v0.3 spec.
- `log.md` is newest date first, as in OKF.
- how the usage of models is selected is decided in AGENTS.md
- added maintainer documentation of when to use Git history removal
- The bundled OKF v0.3 shell validator runs in CI and is documented in the maintainer guide.
- `wiki/concepts/solidos.md` has OKF frontmatter linked to the existing `SolidOS` taxonomy concept and is scoped to the legacy interface.