# Wiki log

Operational log for this repository. Newest date first.

## 2026-12-15

- Ingest (SolidOS GitHub docs: all sources in `config/sources.ttl` except issues and the Pod-hosted pages), working tree only. PR: not opened. Nothing committed. Model: not identified by the runtime; router and writer roles were performed by one Copilot agent session (`generated.by: agent/copilot`).
  - **Raw added** (32 files, provenance headers with per-file last-change commit; per-file SHA-256 in `raw/docs/_manifest.csv`): `raw/docs/solidos/` (README, RELEASE-HOWTO, `documentation/` 3 docs and 4 guidelines), the READMEs of activitystreams-pane, chat-pane, contacts-pane, folder-pane, issue-pane, markdown-pane, mashlib, meeting-pane, pane-registry, solid-logic, solid-panes, solid-ui, profile-pane, plus `issue-pane/docs/Configuration.md`, three `profile-pane/docs/*.md`, `solid-panes/docs/` (conventions, navigation-design, VisualLanguage.html) and `solid-ui/docs/` (FormsReadme, forms-intro, form-ecosystem, talks/FormsTalk). `raw/docs/source-pane/README.md` was already present and was not changed.
  - **Not ingested:** images, diagrams (SVG, epgz, drawio), CSS and JS assets, Turtle sample data and HTML form examples under `solid-ui/docs` and `solid-ui/examples`, `issue-pane/docs/Configuration.html` (duplicate of the `.md`), `solid-panes/docs/images`. The Pod-hosted sources (SolidOS old vision, North Star, hot topics Chat and solid-ui, blog posts, other team meetings) could not be fetched because requests to `solidos.solidcommunity.net` were blocked by the session's network policy. GitHub issues were excluded by decision.
  - **Pages changed:** new non-concept pages `wiki/analyses/{repositories,release-process,contributing-guidelines,authentication-and-fetching,data-conventions,navigation,forms-and-visual-language}.md`; updated concept pages `solidos`, `mashlib` (now defined by the mashlib README, scope mixed), `pane`, `pane-selection`, `pod` and `storage` (scope changed from old to mixed), `storage-menu-item`, `container`, `resource`, `content-type`, `access-control`, `sharing-pane`, `source-pane`, `file-explorer`, `file-explorer-provider`; plus `index.md`, `faq.md`, `glossary.md`, `known-issues.md`.
  - **Conflicts:** none within one scope. Scope note: the solid-panes and mashlib docs do not state which interface they describe, so the raw headers and pages use `interface: mixed`. The 2022 release checklist and the 2026 release how-to describe different mechanisms; both are recorded without picking one.
  - **Concepts proposed for human review** (not added to `config/`): solid-ui, solid-panes, solid-logic, pane registry, Databrowser flavours (Frontend, Webapp, Data-Kitchen), navbar, account menu, profile heading, WebID, Forms (UI ontology), release orchestrator, authentication (authn, authSession), fetcher, data conventions, issue tracker (`wf:Tracker`), type index, staging branch. Suggested alternative labels: "data browser" and "Databrowser" for SolidOS.
  - **Correction 2026-12-16:** a maintainer stated that the new-interface Storage menu item is called "Storage" and replaces "Your storage" everywhere; `storage-menu-item.md`, `storage.md`, `index.md`, `faq.md`, `glossary.md` and `known-issues.md` were corrected and mark the claim `TODO: unsourced` until a raw source supports it. The earlier statement that the solid-panes docs leave the relationship open is superseded.
  - **Suggested `ingestedThrough`** for the maintainer: the commit hashes in `raw/docs/_manifest.csv`; each repository README was read at the per-file commit listed there.

## 2026-12-09

- Ingest (full raw set: `raw/meetings/2026_11_25.md`, `raw/docs/source-pane/README.md`, `raw/user-guide-legacy/**`), run in three parts. PR: not opened. Branch: `ingest3`.
  - **Part 1, router and concept skeletons** (model: gpt-6-luna). Created 19 concept pages in `wiki/concepts/` for the taxonomy concepts (all 20 now have pages) and linked each to the raw files that mention it, with a source map and a routing plan. Duration: about 5 min 05 s (305 s). Credits: 4.54 AIU (18 calls, 1.22M input and 43k output tokens).
  - **Part 2, writer of concept definitions** (model: claude-sonnet-5.5). Replaced the placeholder definitions and descriptions on all 20 concept pages with cited definitions; corrected `solidos.md` to scope mixed (it was legacy only), added missing source links on `image-pane.md` and `pane-selection.md`, and fixed source-map sentences. Duration: about 4 min 36 s (276 s). Credits: 83.79 AIU (19 calls, 1.55M input and 40k output tokens).
  - **Part 3, index, FAQ, glossary, known issues and log** (model: claude-sonnet-5.5, coordinator). Updated `wiki/index.md` (one line per concept page with scope), `wiki/faq.md` (11 cited answers), `wiki/glossary.md`, `wiki/known-issues.md`, and this log. Duration: about 1.5 min. Credits: about 34.04 AIU (14 calls, measured before this entry was written).
  - Coordinator orientation and delegation overhead (claude-sonnet-5.5): 18.32 AIU. Run total: about 140.7 AIU.
  - Credit figures are the `total_nano_aiu` values from session usage telemetry divided by 1e9 (AIU, AI units); conversion to billing credits is not documented in this repository. Durations are wall-clock times of each part.
  - Conflicts: none unresolved within one scope. The meeting records docx as a dedicated office pane (key decisions) and as a proposal needing more discussion (detailed notes); both are recorded on `wiki/concepts/human-readable-pane.md`.
  - Concepts proposed for human review (not added to `config/`): dynamic panes, preference pane, default branch / staging, NLnet grant, type index (tool index), office pane. Alternative labels in `taxonomy.ttl` with no raw support: Data pane, Personal Online Data, code pane, code viewer, Resource tree, Sharing tool, "Storage" as the new-interface label.
  - Validation: `bash scripts/validate.sh` passed (OKF v0.3 conformant, 8 permitted non-concept warnings).

## 2026-12-08

- Ingest: added OKF frontmatter to the SolidOS concept page and aligned its definition with the legacy guide; updated the index summary and design tracking. Files: `wiki/concepts/solidos.md`, `wiki/index.md`, `docs/design.md`. PR: not opened. Model: writer: gpt-6-luna.

## 2026-12-07

- Ingest: initialized repository skeleton for the SolidOS LLM wiki.
- Query: created canonical index, glossary, FAQ, and issue tracking scaffold.
- Lint: configured RDF, SHACL, and workflow scaffolding.
