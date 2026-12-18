# Automated wiki generation

How source material becomes wiki pages, how the wiki is queried and linted, and which parts are automated. For the human side (pull requests, reviews, taxonomy edits) see [workflow-maintainers.md](workflow-maintainers.md).

The wiki is written and changed by AI agents only. A human reviews and merges each change; nothing an agent writes is marked `verified`.

```mermaid
flowchart TD
    sources[Public docs, releases, blog posts, meeting notes, specs]
    snapshot[Snapshot with header: url, date, type, interface]
    raw[raw/ - immutable]
    config[config/ - sources, taxonomy, vocabulary, shapes: read-only for agents]
    match[Match matrix: which concept labels occur in which raw files]
    router[Router, fast model: plan which concepts and pages each file touches]
    plan[Plan: pages to write, shared-label choices, missing concepts]
    writers[Writers, parallel: concept pages, meeting digests, analyses]
    findings[Findings per writer: open items, new-concept candidates, disputes, conflicts]
    coord[Coordinator: index, glossary, FAQ, known issues, log]
    checks[Mechanical checks: validate.sh, citations, links, concept IRIs, names]
    proposals[Local proposal drafts or proposal PRs]
    pr[Pull request for human review]
    wiki[wiki/ - OKF v0.3 bundle]
    site[Maintainer site on GitHub Pages]

    sources --> snapshot --> raw
    raw --> match
    config --> match
    match --> router --> plan --> writers
    config -->|labels and scope notes| router
    writers --> wiki
    writers --> findings
    findings --> coord
    findings --> proposals
    coord --> wiki
    wiki --> checks
    checks -->|fix and re-run| writers
    checks --> pr
    proposals --> pr
    pr --> wiki
    wiki --> site
    config --> site
```

## Steps of an ingest

1. **Find new raw files.** Read `config/sources.ttl` and `wiki/log.md`; anything not in the log is new, not only what is newer than the last run. Snapshots are added under `raw/` with a header whose date and type come from the URL before the body is read (`AGENTS.md` section 11.1).
2. **Match.** A script counts where each concept's labels and altLabels (case-insensitive, with hyphen, space and joined spellings) occur in each raw file. This grounds the router.
3. **Route.** A fast, low-cost model turns the matrix into a plan: which concepts each source touches, which pages need writing, which concepts are missing. For a label shared by two concepts (for example "mashlib", "Storage") it applies the `skos:scopeNote` disambiguation and marks unsure choices "uncertain". It writes no prose.
4. **Write.** More capable models write the pages from the plan, in parallel groups that share a link map of page slugs. Rules every writer follows:
   - every factual claim ends with `[src: raw/...]`;
   - claims carry scope inline (version, period, interface `new` or `old`); concept pages have no scope block;
   - conflicting sources are both recorded with their scopes; the page stays `stable`;
   - dates come from the file or URL; a body date that disagrees is marked "(inference)";
   - no personal names or handles; "a maintainer", "a contributor";
   - agent pages are never `verified`; unknown facts are "not documented", not guessed.
5. **Coordinate.** One agent writes the root pages from the writers' findings: `index.md`, `glossary.md`, `faq.md`, `known-issues.md` and the new `log.md` entry (newest date first, with the model names).
6. **Check.** `scripts/validate.sh` (OKF bundle, taxonomy, SHACL) plus a check that every cited raw path and every relative link resolves, every `x-solidos-concept` exists in the taxonomy, concept pages carry no `x-solidos-scope` or `x-solidos-status`, and no `verified` key is present.
7. **Propose.** New-concept candidates and disputes found by the writers become one proposal each, from the PR templates, never edits to `config/`. Until a PR is opened they sit as drafts in `reports/proposals/`.
8. **Open the pull request.** A human reviews it (see the maintainers workflow).

## Roles

| Role | Does | Must not |
|---|---|---|
| Router | plans pages and concept tags | write wiki prose |
| Writer | synthesizes cited pages from the plan | edit `raw/` or `config/`; invent concept IRIs |
| Coordinator | root pages, log, checks, proposal drafts | verify pages |
| Query agent | reads `index.md`, pages and cited raw files, answers with scope | modify any file |
| Linter | scripts for mechanical checks, a model only for judgment checks | change the taxonomy |

Models are chosen at runtime for the least cost that fits the task; the log records the actual model per role.

## Querying

Read `wiki/index.md`, then the relevant pages; for exact versions, commands or settings follow the page citations to the raw file. Before saying "not documented", search `raw/` and `wiki/` for spelling variants (hyphen, space, joined, plural, `altLabel` values, old names). If a source answers for the new interface give only that answer; if only old-interface material answers, say so and still give it.

## Linting

Mechanical (scripts): broken links, missing fields, invalid Turtle, SHACL violations, raw files modified, claims without citations, pages past `stale_after`, terms in `raw/` found nowhere in the wiki or taxonomy. Judgment (agent): contradictions within the same scope, claims supported only by chat, closed issues described as open, newer sources that overturn a page. Output goes to `reports/lint-latest.md` and to issues labelled `wiki-lint`.

## What is automated today

| Part | State |
|---|---|
| CI on pull requests and `main` | working: `validate.yml` validates the OKF bundle, parses Turtle, runs the taxonomy checks and SHACL |
| Maintainer site | working: `pages.yml` builds and deploys `site/` from `config/`, `wiki/`, `raw/` and `reports/proposals/` |
| Ingest | not automated in CI: `ingest.yml` is a placeholder and `scripts/fetch_meetings.sh` fetches nothing. The 2026-12-18 ingest was run interactively by a coordinating agent with router and writer subagents, and was not committed or opened as a PR |
| Lint | not automated: `lint.yml` is a placeholder; the checks above run only when someone invokes them |
| Proposal PRs | templates exist; the agent is instructed to open them, but the first-run proposals are still local drafts |
| Labels `propose-concept`, `wiki-dispute` | not created in the repository yet |

## Rules across the flow

- Agents may add new raw snapshots during ingest but never edit or delete existing ones, and never edit `config/`.
- Wiki changes go through a pull request; every factual claim cites raw evidence.
- Record each ingest, query or lint in `wiki/log.md` with files touched and the actual model name and role (`model: none` when no model was used).
- A takedown removes the claims that depend on a source and records the change without repeating removed content; a maintainer decides about Git history.
