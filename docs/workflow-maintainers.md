# Maintainer workflow: pull requests and human decisions

For people who maintain the knowledge base. The agents write only `wiki/` (and `reports/`); everything else, and every merge, is yours. For the automated part see [workflow-sketch.md](workflow-sketch.md). General tasks are in [maintaining.md](maintaining.md).

## What you own

| Path | Owner | Notes |
|---|---|---|
| `config/` (taxonomy, sources, vocabulary, shapes) | maintainers | Agents never edit it, not even on a branch. They propose. |
| `raw/` | agents add, nobody edits | Existing raw files are immutable. |
| `wiki/` | agents, via PR | Every page is AI-written and unverified until a human adds a `verified` event. |
| `AGENTS.md`, `docs/`, `.github/` | maintainers | Rules and tooling. |

Nothing goes to `main` without a pull request that a human reviews.

## The pull requests you will see

```mermaid
flowchart TD
    ingest[Ingest PR from the agent: wiki pages, index, log, known issues]
    concept[propose-concept PR: new concept as Turtle plus draft pages]
    dispute[wiki-dispute PR: altLabel or contradicted definition plus draft page]
    issue[Issue: add source, wrong or outdated, change update schedule]
    review{Maintainer review}
    taxonomy[Edit config/taxonomy.ttl by hand]
    sources[Edit config/sources.ttl by hand]
    check[Run scripts/validate.sh]
    merge[Merge to main]
    followup[Next ingest or lint run: draft pages become stable, concept IRI added]
    site[Pages workflow rebuilds the maintainer site]

    ingest --> review
    concept --> review
    dispute --> review
    issue --> review
    review -->|accept concept or altLabel| taxonomy
    review -->|source or schedule change| sources
    review -->|reject| close[Close with a reason]
    taxonomy --> check
    sources --> check
    check --> merge
    review -->|ingest PR is fine| merge
    merge --> followup
    merge --> site
```

### 1. Ingest PR

Opened by the agent after an ingest. The description lists files ingested, pages changed, conflicts found, uncertain shared-label choices, links to proposal PRs, and the `ingestedThrough` and `wiki:lastIngested` values to apply (`AGENTS.md` section 7.1).

Review checklist:

- [ ] CI is green (`validate.yml`: OKF bundle, Turtle parse, taxonomy checks).
- [ ] No file under `raw/` was modified or deleted; new raw files carry the header of `AGENTS.md` section 11.
- [ ] Nothing under `config/` changed.
- [ ] Spot-check a few claims: follow the `[src: raw/...]` citation and read the passage.
- [ ] No personal names or handles in page prose.
- [ ] Conflicts are recorded on the page with both sources and scopes, not merged silently.
- [ ] `wiki/known-issues.md` gained the new open items and closed items name the closing source.
- [ ] `wiki/log.md` has a new entry (newest date first) with the model names.
- [ ] After merge, apply the reported `wiki:lastIngested` dates and `ingestedThrough` values in `config/sources.ttl` by hand.

### 2. Proposal PRs (one per proposal)

The agent opens these from `.github/PULL_REQUEST_TEMPLATE/`:

- **`propose-concept`**: a topic with no concept, or a concept to split or merge. The PR has the Turtle snippet with a `tax:TODO-<Name>` placeholder IRI, the evidence table, and the affected pages as `status: draft` without `x-solidos-concept`.
- **`wiki-dispute`**: a word that should be an `altLabel` of an existing concept, or a source that contradicts a definition. The affected page is `status: draft` with `x-solidos-status: disputed` until the PR is resolved.

Your steps for an accepted proposal:

1. Assign the real IRI and add the Turtle to `config/taxonomy.ttl` (adjust labels, definition and parent). Keep the language tag outside the quotes, as in `"text"@en`.
2. Run `bash scripts/validate.sh`. It runs `scripts/check_taxonomy.py`: parse, dangling parents, cycles, shared labels (an error unless both concepts have a `Disambiguation` scope note) and the SHACL shapes.
3. Merge. The next ingest or lint run sets the draft pages to `stable`, adds `x-solidos-concept` and removes `x-solidos-status`.

If you reject a proposal, close the PR with a reason. The agent reverts or removes the draft page in the PR that closes it.

Before an agent has opened a PR, its raw proposals are in `reports/proposals/` and shown on the maintainer site under Taxonomy, Findings.

### 3. Issues from the maintainer site

The site is read-only. Changing a source's update schedule in the Sources view opens a pre-filled issue from `.github/ISSUE_TEMPLATE/change-update-schedule.yml`. A maintainer edits `wiki:updateSchedule` in `config/sources.ttl` and opens a PR. The other templates are `add-source`, `propose-concept` and `wrong-or-outdated`.

### 4. Takedown requests

When someone asks to remove content, instruct the agent to remove the raw file. It finds every page citing it, removes or rewrites the dependent claims, logs the change without repeating the content, and opens a PR. You then decide whether Git history removal is warranted (`maintaining.md`).

## Routine tasks

| Task | How |
|---|---|
| Add a source | Add its metadata to `config/sources.ttl` (all `wiki:Source` properties, a `wiki:updateSchedule`), then ask for an ingest. Raw snapshots are added only during ingest. |
| Correct a taxonomy definition | Edit `config/taxonomy.ttl`, run `scripts/validate.sh`. Pages that cite the old wording go stale: ask for a lint or targeted update. |
| Rename or delete a concept IRI | Update every `x-solidos-concept` that points at it in the same PR. The maintainer site Taxonomy tab shows each concept's wiki page. |
| Check the state of the wiki | Maintainer site: LLM wiki tab (counts, known issues, log), Taxonomy tab (findings, glossary), Sources tab (last ingested). |
| Verify a page | Add `verified: [{ by: "human:<handle>", at: "<RFC 3339 timestamp>" }]` to its frontmatter after checking the citations. Agents never do this. |

## Labels and settings to create once

- Repository labels `propose-concept` and `wiki-dispute` (used by the proposal PR templates). They do not exist until you create them.
- Repository settings, Pages, Source: "GitHub Actions" (for the maintainer site).
