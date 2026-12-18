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

If sources conflict, **do not silently merge**. Record both claims on the page, each with its source and scope (section 9). On a concept page the page stays `stable`: the conflict is about a claim, not about the concept, whose meaning is fixed by its human-written definition in `config/taxonomy.ttl`. If a source contradicts that definition, or shows a word that should be an `altLabel` of the concept, do not change the page to fit it; that is a dispute, and it opens its own proposal PR (section 8). Only a non-concept page in `wiki/analyses/` that compares sources and cannot reconcile them may be set to `status: draft`, with both positions stated in its text.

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
# Non-concept pages only (analyses, meeting digests, FAQ). Do NOT put x-solidos-scope on concept pages.
x-solidos-scope:
  versions: ">=2.0 <3.0"      # which SolidOS versions this describes
  period: 2025-01/2026-11     # optional date range
  interface: new              # new | old | mixed (see section 9)
---
```

Status mapping. Concept pages use the OKF `status` field. The only SolidOS status key is `x-solidos-status: disputed`, and it exists only while a dispute PR is open (section 8). OKF treats any `status` other than `stable` as not current, so the wiki states map as follows:

| Wiki state | `status` | Other |
|---|---|---|
| Current | `stable` | a conflicting claim is recorded inline with both sources and scopes (section 4); it does not change the status |
| Legacy (section 9) | `stable` | concept page: the claims taken from the legacy guide are labeled `old interface` inline (section 6). Non-concept page: `interface: old` in `x-solidos-scope` |
| Superseded (section 9) | `deprecated` | `superseded_by` points to the replacement page |
| Proposed concept (proposal PR open, section 8) | `draft` | the page has no `x-solidos-concept` until the concept is in the taxonomy |
| Disputed (dispute PR open, section 8) | `draft` | add `x-solidos-status: disputed` and state the claim or word in dispute with its sources; remove the key when the PR is resolved |
| Unfinished or unreconciled analysis | `draft` | non-concept pages in `wiki/analyses/` only; say in the text why |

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

**Concept pages carry scope on the claim, not on the page.** They have no `x-solidos-scope` frontmatter. Non-concept pages (analyses, meeting digests, FAQ) keep `x-solidos-scope`, and a claim on them that differs from the page scope is still labeled inline. Whenever a claim holds only for some versions, a period or one interface, state that next to the claim, for example `(new interface, mashlib >=3.0, 2026-11)` or `(old interface, legacy guide)`. A claim with no scope label is taken to hold for both interfaces and all versions the source covers; if the source does not say, write "not documented" for the missing part. Resolve dates against the URL date (section 11.1).
## 7. Operations

### 7.1 Ingest

Triggered by a maintainer, or by a schedule once enabled.

1. Read `config/sources.ttl` and `wiki/log.md`. List raw files not yet ingested. Treat anything not in the log as new, not just anything newer than the watermark.
2. **Route** (router model): for each new raw file, output a plan: which existing concepts it touches, which pages need updating, and any concept that is missing. Output the plan as a list; do not write pages yet.
   - **Shared labels.** The same word can be a label of two concepts in `config/taxonomy.ttl` (for example "mashlib" for Mashlib and SolidOS, "Storage" for Pod and Storage menu item). Before tagging a passage with a concept whose label is shared, read the `skos:scopeNote` of every concept that carries that label and choose by what the sentence means, not by the word alone. Do not tag the same mention with both concepts. If the scope notes do not settle it, apply the fallback they state, and list the choice in the plan marked "uncertain" so the PR description can flag it. If a shared label has no scope note, do not guess: list it as a proposal for a human (section 8).
3. **Write** (writer model): update only the pages in the plan. Follow sections 4–6, 9 and 11.1.
4. Update `wiki/index.md` (one-line summary per page) and append to `wiki/log.md`.
   - **Known issues.** Also update `wiki/known-issues.md`. It holds what is open in the sources: unresolved items, areas the sources do not document, and statements that have no raw source (`TODO: unsourced`). It is not the place for taxonomy proposals or disputes; those go to their own PRs (section 8). Add each new open item with a citation, its date and its scope (version, period, interface) stated inline. When a newer source resolves an item, close it: remove it or move it to a "Resolved" line that names the closing source and date. Never delete an item silently. Do not repeat an item that the page already records; update it.
5. Update the source's `ingestedThrough` in the PR description. Also list, for every source whose raw files this ingest read, the `wiki:lastIngested` date (`xsd:date`, the ingest date) that the maintainer should set in `config/sources.ttl`. A source with no raw files ingested keeps no value and shows as never ingested on the maintainer site. Do not edit `config/` yourself; the maintainer applies it.
6. Open a PR. In the description list: files ingested, pages changed, conflicts found, and links to the proposal PRs opened under section 8. Do not put proposals or disputes inside this PR; each one gets its own.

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
- Apply the answer scope rule of section 9: if a source answers for the new interface, give only that answer; if only old-interface material answers, say so and still give it. "Not documehttps://solid.github.io/authorization-panel/acp-specification/nted" is the answer only when neither interface has one.
- Do not modify files during a query. If the answer is worth keeping, propose it as a new page in `wiki/analyses/` via a PR.

### 7.3 Lint

Mechanical checks (scripts, no AI judgment): broken links, missing required fields, invalid Turtle, SHACL violations, raw files modified, claims without citations, pages past `stale_after`, and terms found in `raw/` (headings, bold text, hyphenated or multi-word terms) that appear nowhere in `wiki/` or `taxonomy.ttl` under any spelling variant. List those terms as candidate concepts or alternative labels.

Judgment checks (agent): contradictions **within the same scope**, claims supported only by chat, closed issues described as open, newer sources that overturn a page, concepts mentioned repeatedly without a page.

Output: update `reports/lint-latest.md`. Open or update GitHub issues labeled `wiki-lint` for items needing a human decision.

## 8. Concepts

`config/taxonomy.ttl` is maintained by humans and the agent never edits it, not even on a branch. Whenever you find one of the following, **open a separate PR for that one proposal**, not inside the ingest PR:

- **New concept:** a topic with no concept, or a concept that should be split or merged. Label the PR `propose-concept`.
- **Dispute:** a word that should be an `altLabel` of an existing concept, or a source that contradicts a taxonomy definition. Label the PR `wiki-dispute`.

Open each proposal PR from its template: `.github/PULL_REQUEST_TEMPLATE/propose-concept.md` for a new concept and `.github/PULL_REQUEST_TEMPLATE/wiki-dispute.md` for a dispute (for example `gh pr create --template .github/PULL_REQUEST_TEMPLATE/wiki-dispute.md --label wiki-dispute`). Fill every section; write "none" rather than deleting one. Each proposal PR contains:

1. A description with the proposal as a Turtle snippet (labels, definition, suggested `skos:broader`, and for a new concept its spelling variants as `skos:altLabel` values: hyphenated, spaced, joined), the raw sources with citations, and what the agent assumed. Do not invent concept IRIs: use a placeholder such as `tax:TODO-<name>` and let the maintainer assign the real one.
2. The affected wiki page or pages on the PR branch, with the status markers of section 5: `status: draft` for a proposed concept (no `x-solidos-concept` yet), and `status: draft` with `x-solidos-status: disputed` for a dispute on an existing concept page.

When the maintainer merges the taxonomy change, the next ingest or lint run sets the pages to `status: stable`, adds `x-solidos-concept` and removes `x-solidos-status`. If the maintainer rejects the proposal, the page is reverted to its previous state or removed in the PR that closes it.

## 9. Scoped contradictions

Differing statements are **not an error** if their scopes differ.

- Two claims conflict only if they overlap in scope (same version range and period) and say incompatible things.
- Different scopes: keep both, each labeled with its scope. Where one replaces the other, set `status: deprecated` on the old one and point `superseded_by` to the new one.
- Most specific scope wins when answering. If scopes are equal, authority order (section 4) decides, and the page notes the disagreement.
- The new interface is released, but some panes (for certain content types) have not been updated to it yet. Every claim about a pane states its interface (`new` or `old`) inline, and a non-concept page about a pane also records `x-solidos-scope.interface` as `new`, `old` or `mixed`. Never assume a pane has been updated; if the sources do not say, write "not documented" for the new interface and apply the answer scope rule below.
- The legacy user guide describes the old interface. On a concept page, label every claim taken from it `old interface`, with the guide version it describes. A non-concept page derived from it is marked `interface: old` in `x-solidos-scope`. Either way the page stays `status: stable`, because the claims are still valid for the old interface. Use it for questions about the old interface or for panes that are still old, and say so in the answer. For a question about the new interface, use it only as the answer scope rule below allows.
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

### 11.1 Read the URL before the text

The URL of a raw file (host, path segments, file name, extension, release tag) and its header fields are evidence. Analyse them for **date** and **type** before interpreting the body, and record the result in the raw header (and in the manifest if there is one).

- **Date:** take the year or date from the URL (for example `/2026/2026_12_16.md`, `/2025/Milestone1b.html`, a release tag's publication time) and use it as the document's reference date. Resolve relative wording in the body ("yesterday", "next year", "in May", "next release", "the symposium") against that date, and write the resolved absolute date in the wiki. A recurring event (for example the Solid Symposium, held each May) means its next occurrence after the reference date, unless the text says it already happened.
- **Conflicts between URL date and body:** if the body names a year or date that contradicts the URL or header date, date the document by the URL, treat the body's year as a probable slip, and say so on the page marked "(inference)". Cite both, and cite any further source that confirms the reading. If URL and body cannot be reconciled, apply section 9 and flag the claim; do not pick silently. If the URL carries no date, write "date not stated".
- **Type:** the path and extension indicate the kind of source (meeting notes, blog post, release list, issue, `.md` notes versus `.html` pages versus `.ttl` data versus `.pdf`). Use them to choose the raw header type of section 11 and the source authority of section 4, and to decide what is not ingested (images, binaries, data dumps).
- **Version or scope in the URL** (a tag such as `v3.1.0`, a commit hash, `/old/` or `/new/` folders) sets the scope of the claims taken from that file (section 9).

## 12. Log format

`wiki/log.md` follows OKF: no frontmatter, one `## YYYY-MM-DD` heading per date, **newest date first** (add new dates at the top). One entry per operation: `ingest | query | lint`, files touched, PR link, and the model used for each task. Identify the model by its actual name and role (for example, `router: <model>; writer: <model>`); if a task used no model, record `model: none` (for example, a deterministic lint run).

## 13. When unsure

Do not guess. Ask in the PR description or open an issue. A flagged gap is better than a confident wrong page.