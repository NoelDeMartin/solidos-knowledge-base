# SolidOS Wiki: Additions to Karpathy's LLM Wiki

## Baseline (Karpathy, April 2026)

- Three layers: immutable raw sources, an LLM-maintained wiki, a schema file (CLAUDE.md / AGENTS.md)
- Three operations: ingest, query, lint
- `index.md` (catalog) and `log.md` (chronological record)
- Good query answers filed back into the wiki
- Plain Markdown in git, with frontmatter

Everything below is added on top of that.

## Sources and raw material

- **Source authority order.** Conflicts are flagged as disputed, not silently merged.
- **Per-source handling.** Matrix chats are grouped into threads, issues are hand-picked, meeting notes carry their date.
- **Reference-or-snapshot rules.** Git docs are referenced by commit hash, pod notes by URL and date, hand-picked material is saved as a text snapshot.
- **Legacy guide handling.** The old user guide describes the old interface. Its pages are marked `x-solidos-status: legacy` and never used to answer questions about the new interface.
- **Issue header format.** URL, state, closing PR, version, date, why included.
- **Watermark per source.** Records how far each source has been ingested. A check also looks for files missing from the log, not just files newer than the watermark.

## Data model

- **RDF layer in `config/`.** SKOS concept list, sources and schedule config, SHACL shapes, and a small vocabulary of own terms.
- **Human-owned concepts with stable IRIs.** The agent proposes concepts but never invents them. Pages link to them through an `x-solidos-concept` frontmatter key.
- **OKF v0.3 bundle.** The bundle root is `wiki/`, and `wiki/index.md` pins `okf_version: "0.3"`. Pages use the OKF fields `type`, `sources`, `generated`, `verified`, `status` and `stale_after`. SolidOS-specific keys are extension keys named `x-solidos-<name>` (`x-solidos-concept`, `x-solidos-status`, `x-solidos-scope`).
- **Status mapping.** OKF only knows `draft`, `stable` and `deprecated`. Disputed pages are `draft` and legacy pages are `stable`, each with an `x-solidos-status`. Superseded pages are `deprecated` with `superseded_by`.

## Governance

- **PR-only changes.** The agent never pushes to `main`. `config/` is read-only for it. CI rejects edits to existing raw files.
- **Human sign-off.** Agent-written pages are never marked `verified`.
- **Maintainers first, other audiences later.** Issue templates for adding a source, reporting a wrong page and proposing a concept.
- **Takedown runbook.** Removing a source also removes the claims derived from it, since the repo is public.
- **No handles or names from chats** in wiki prose. An explicit license for the repo.

## Quality rules

- **A citation for every factual claim.** Exact details are answered by following the citation to the raw file.
- **Scoped contradictions.** Version and period fields (`x-solidos-scope`). Only same-scope conflicts count as errors, and the most specific scope wins.
- **Interface scope.** Pages record whether they describe the new interface, the old one, or a mix. The new interface is released, but some panes are not updated yet, so this is tracked per pane.
- **Answer scope.** If the sources answer a question for the new interface, only that answer is given. If only old-interface material answers it, the answer says so explicitly and still gives it, even if it may no longer be correct. "Not documented" is used only when no source answers it for either interface. Rule text: `AGENTS.md` section 9.
- **Separate roles.** Fast router, stronger writer, read-only query agent, linter.
- **Stability test.** Ingest the same sources three times and diff the results.
- **Two kinds of lint.** Scripted mechanical checks versus AI judgment checks.

## Process

- **Pilot one topic** with 20 to 30 real questions. Compare the wiki against plain RAG and the LLM alone. Measure cost as well as quality.
- **Build order.** Run ingest manually first, add `validate.yml`, automate only afterwards.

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