# SolidOS knowledge base workflow sketch

This sketch shows the intended flow of source material into the wiki, how people query it, and where human review is required. It also distinguishes working pieces from scaffolding that is not implemented yet.

```mermaid
flowchart TD
    sources[Public docs, issues, meetings, chats]
    maintainer[Human maintainer]
    raw[raw/ - immutable source snapshots]
    config[config/ - human-owned RDF]
    ingest[Ingest: compare raw/ with sources.ttl and wiki/log.md]
    router[Router: plan pages and concepts; write no prose]
    writer[Writer: synthesize with citations and scope]
    concept{Taxonomy concept exists?}
    proposal[Propose concept for human review]
    wiki[wiki/ - OKF v0.3 knowledge pages]
    index[Update wiki/index.md and wiki/log.md]
    pr[Open pull request]
    ci[CI: OKF shell validation and Turtle parsing]
    review[Human review and merge]
    query[Query agent: read index, pages, and cited raw sources]
    answer[Answer with citations and applicable scope]
    lint[Lint: mechanical checks plus judgment checks]
    report[reports/lint-latest.md and issues for human decisions]
    privacy[User raises a data privacy concern]
    takedown[Remove source and dependent claims in a PR]
    history[Maintainer assesses whether Git history removal is warranted]

    sources -->|snapshot or reference| raw
    maintainer -->|adds source metadata| config
    raw --> ingest
    config --> ingest
    ingest --> router
    router --> writer
    config -->|read-only for agents| writer
    writer --> concept
    concept -->|yes| wiki
    concept -->|no| proposal
    proposal --> maintainer
    writer --> index
    wiki --> index
    index --> pr
    pr --> ci
    ci --> review
    review -->|merge approved changes| wiki
    wiki --> query
    raw -->|follow citations for exact details| query
    query --> answer
    wiki --> lint
    raw --> lint
    config --> lint
    lint --> report
    report --> maintainer
    privacy --> takedown
    raw --> takedown
    takedown --> pr
    takedown --> history
    history --> maintainer
```

## Rules that apply across the flow

- Agents may add new source snapshots during ingest, but do not edit or delete existing files under `raw/`. Agents do not edit `config/`; missing concepts are proposed for a human to add to the taxonomy.
- Wiki changes go through a pull request. Every factual claim cites raw evidence. If sources disagree, preserve the claims with their scopes rather than silently merging them.
- Concept pages use OKF frontmatter and link to an existing taxonomy IRI. Structural files such as the bundle `index.md` and `log.md`, and collection pages that are not concepts, do not need concept metadata.
- Copilot Fusion chooses models at runtime based on task needs. The Router, Writer, Query agent, and Linter retain separate responsibilities regardless of model choice.
- Record each ingest, query, or lint operation in `wiki/log.md`, including files touched and the actual model name and role used. Use `model: none` when no model was involved.
- The Query agent is read-only. Exact details come from following wiki citations to raw sources, and answers state the relevant version, period, and interface scope. If only old-interface material answers a question, the answer says so and still gives it (`AGENTS.md` section 9).
- For a takedown, remove claims that depend on the source and record the change without repeating removed content. Consider history removal only after a user raises a data privacy concern; a maintainer decides whether it is warranted.

## Current implementation status

- **Working:** CI runs the bundled OKF v0.3 shell validator on `wiki/` and parses Turtle files. The validator reports permitted warnings for Markdown files without concept frontmatter; it does not parse YAML or execute SHACL.
- **Not implemented:** `.github/workflows/ingest.yml` is a placeholder, and `scripts/fetch_meetings.sh` does not fetch sources.
- **Not implemented:** `.github/workflows/lint.yml` is a placeholder; mechanical link, citation, freshness, and SHACL checks and judgment lint reporting are not automated.
- **Human work pending:** taxonomy proposals and any frontmatter that depends on those new concepts must be reviewed before assigning IRIs.
- **Guidance aligned:** `AGENTS.md` requires `x-solidos-concept` only on concept pages with an existing taxonomy match; missing concepts must be proposed for human review.
