# SolidOS user view (faceted search)

The landing page of the site, `https://solidos.github.io/knowledge-base/`, is a read-only search for people who use or build on SolidOS. It sits next to the maintainer view in the same app; the header switch "For users | For maintainers" moves between them. Maintainer pages live under `#/maintainer/...`, with the same header and a navbar for Taxonomy (the default), Vocabulary, Sources, Wiki and a Docs dropdown (see [maintaining.md](maintaining.md)); old links such as `#/sources` redirect there.

All content is written by AI agents from public sources and has not been checked by a human. The footer of every user-view page says so, and each claim links to its raw source file.

## What a visitor can do

- **Search.** Matches page titles, descriptions and text, and every taxonomy label: `prefLabel` and `altLabel`. Hyphen, space and joined spellings are equal (`context-free`, `context free`, `contextfree`), and old names find the current concept ("Your storage" finds the Storage menu item). A match on a concept's own label ranks first.
- **Start from a topic or a common question.** The landing page has two columns: topic tiles (the top concepts of `config/taxonomy.ttl`) and the FAQ questions. Results include all kinds of page by default; the kind filter narrows them.
- **Filter results.** Facets with live counts:

| Facet | Comes from |
|---|---|
| Topic | the taxonomy tree; picking a concept includes its narrower concepts |
| Kind of page | concept, FAQ, overview (analysis), meeting digest |
| Caveats | conflict recorded (a "Conflicts" section), open items, thinly sourced (two or fewer source files) |
| Source type | the folder of the raw files a page cites: docs, meetings, blog, releases, legacy guide |
| Period | `x-solidos-scope.period` (overviews and digests only) |
| mashlib line | mashlib major versions named in `x-solidos-scope.versions` (overviews and digests only) |

- **Read a page.** The page body with citations as small "src" links, the concept's other names, what it is part of and includes (taxonomy), what it links to and is linked from (wiki links), related FAQ questions, and its sources grouped by type.

## Old and new interface

The new interface is the default, as `AGENTS.md` section 9 requires.

- Pages that are only about the old interface (for example the legacy user guide overview) are hidden from results until the visitor ticks "Also show old interface". The result list says how many are hidden.
- Inside a page, sections headed "Old interface" and bullets or paragraphs that mention only the old interface are collapsed behind "Show N old-interface statements".
- This is text-based: a statement is treated as old-interface only when it says "old interface" and does not say "new interface". Old-interface statements worded differently stay visible.

## Limits

- "Open items" on a concept page are matched from `wiki/known-issues.md` by the concept's labels, not by a stored relation. They are labelled "may be related" and can include unrelated items.
- Known-issue items and the glossary are not separate search results; they show up inside concept pages.
- Period and mashlib facets do not apply to concept pages, which carry no period.
- The taxonomy is a product hierarchy, not a task list. "How do I..." questions work through search and the FAQ.
- Only the first 100 results are listed.

## How it is built

`scripts/build_site_data.py` (rdflib and the Markdown files) writes two files for this view into `site/data/`: `user.json`, the page index with facets, relations and search text, and `bodies.json`, the page bodies, which are loaded only when a page is opened. Neither file is committed; the Pages workflow generates them on each deploy. The code is in `site/app.js` (functions `viewLanding`, `viewResults`, `viewItem`) and `site/style.css`.

The index covers the concept pages, the analyses and digests, and the FAQ items in `wiki/faq.md`. It excludes `index.md`, `log.md`, `known-issues.md`, `glossary.md`, the READMEs and the decisions.

Local preview: `python scripts/build_site_data.py && python -m http.server -d site 8000`.
