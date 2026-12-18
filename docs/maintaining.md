# Maintaining the SolidOS Knowledge Base

## Overview

This knowledge base follows a simple, durable pattern:

- raw source material stays in `raw/`
- RDF metadata and schema live in `config/`
- curated project knowledge lives in `wiki/`
- automation lives in `scripts/` and GitHub workflows

## Common tasks

### Add a source

1. Place an immutable copy or pointer under `raw/`.
2. Add RDF metadata to `config/sources.ttl`.
3. Update `wiki/index.md` if the source is important to queries.
4. Log the change in `wiki/log.md`.

### Add a concept

1. Update `config/taxonomy.ttl` with a SKOS concept.
2. Add a matching page under `wiki/concepts/`.
3. Link the concept from `wiki/index.md` when relevant.

### Run validation

From the repo root:

```bash
bash scripts/validate.sh
```

### Trigger CI

Push to a branch or open a pull request. The GitHub workflows validate the repository structure and metadata.

### Takedown and Git history

Consider removing content from Git history only if a user raises a data privacy concern about a resource, data, or other information in the repository. Removing a file from the current version does not remove it from earlier commits; a maintainer should assess the concern and decide whether history removal is warranted.

## Workflows

- [workflow-maintainers.md](workflow-maintainers.md): the pull requests and decisions that belong to maintainers.
- [workflow-sketch.md](workflow-sketch.md): the automated wiki generation, from raw sources to a pull request, and what is automated today.

## Maintainer web app (GitHub Pages)

`site/` is a static web app with four sections: Vocabulary, Taxonomy (tree, findings from `reports/proposals/`, glossary), Sources and LLM wiki (counts of raw resources and wiki pages by type, `wiki/known-issues.md` and `wiki/log.md`; AI-generated, as the footer of every page says). The header links to this guide and to the two workflow documents. It is read-only. A schedule change in the Sources view opens a pre-filled GitHub issue (`.github/ISSUE_TEMPLATE/change-update-schedule.yml`); a maintainer edits `config/sources.ttl` by hand.

- `scripts/build_site_data.py` reads `config/*.ttl` (rdflib), `wiki/` (frontmatter, glossary, known issues, log), `raw/` (file counts) and `reports/proposals/*.md`, and writes `site/data/*.json` (not committed).
- `.github/workflows/pages.yml` runs that script and deploys `site/` on every push to `main` that touches its inputs. In the repository settings, set Pages "Source" to "GitHub Actions" once.
- Local preview: `python scripts/build_site_data.py && python -m http.server -d site 8000`.

### Deploying the site

URL: <https://solidos.github.io/knowledge-base/>.

**One-time setup:** in the repository settings, Pages, set "Source" to "GitHub Actions". Without it the deploy step fails. If the `github-pages` environment has branch protection, allow `main`.

**It deploys automatically** (`.github/workflows/pages.yml`) when a push to `main` changes any of these paths, which includes merging a PR:

- `site/**` (the app itself)
- `config/**` (taxonomy, sources, vocabulary, shapes)
- `wiki/**` (pages, known issues, log, glossary)
- `raw/**` (file counts on the LLM wiki tab)
- `reports/proposals/**` (the Findings tab)
- `scripts/build_site_data.py` and the workflow file

**It does not deploy** on pull requests, on pushes to other branches, or on pushes that touch only other paths (for example `docs/` or `AGENTS.md`). There is no schedule. Changes only appear on the site after they are merged to `main`.

**Deploy by hand:** Actions tab, "Deploy maintainer site", "Run workflow" (branch `main`). Use it for the first deploy after enabling Pages, or to refresh the data without a content change.

**What a deploy does:** it installs `rdflib`, runs `scripts/build_site_data.py` to generate `site/data/*.json` from the files above, and publishes `site/`. The JSON is generated on every run and is not in Git. A deploy takes about a minute; the run shows the live URL.

**If the site looks stale or empty:** check the latest run of "Deploy maintainer site" in the Actions tab, and that the change reached `main`. Run the build locally with the local preview command above; a parse error in a `.ttl` file stops the build and nothing is published.
