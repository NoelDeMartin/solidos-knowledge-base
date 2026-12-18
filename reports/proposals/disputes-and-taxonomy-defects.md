# Disputes, altLabel candidates and taxonomy defects from the first-time ingest (2026-12-18)

Local drafts only. No PR was opened and nothing was committed; no page was set to `draft` or `x-solidos-status: disputed`, since no dispute PR is open. Each altLabel or definition item below would be its own `wiki-dispute` PR (`.github/PULL_REQUEST_TEMPLATE/wiki-dispute.md`). Writers recorded claim-level conflicts inline on the pages; those are not disputes about the taxonomy.

## Definitions that sources do not fully support (candidates for `wiki-dispute`)

Decision (maintainer, 2026-12-18): the definitions below stay as they are; no dispute PRs will be opened for them. The pages keep citing what the sources say, with the narrower or newer wording stated inline.

| Concept | Taxonomy says | Sources say |
|---|---|---|
| FileExplorer | tree on the left, pane on the right | only a long-term target (raw/meetings/2026_08_19.md); intermediate design documented |
| PaneSelection | container versus resource, then content type | rule in no raw file; the sources show a "pane asks whether it renders" mechanism (raw/docs/solid-panes/README.md) |
| Pin | "proposed" | decision to add it on 2026-12-16, implementation pending (raw/meetings/2026_12_16.md) |
| CSS | strict N3 Patch led rdflib.js to prefer SPARQL update; "the team tests against several versions" | the first part is supported (raw/meetings/2025_02_05.md) but raw/meetings/2026_10_07.md says CSS does not use N3 Patch; no test matrix stated |
| JSS | LWS-test-suite-passing variant | the JSS LWS plugin passed about 97% (raw/meetings/2026_11_04.md); "passes all tests" refers to a CSS branch in Pivot (raw/meetings/2026_11_11.md) |
| TypeIndex | only panes using index.ttl add entries | sources say four panes use type indexes (raw/meetings/2026_08_12.md) |
| AuthenticationLibrary | migration merged into staging 2026-05 | task 2026-05-20, merge reported 2026-06-17 (raw/meetings/2026_05_20.md, raw/meetings/2026_06_17.md) |
| NLnetGrant | runs to March 2027 | year of "March" not stated (raw/meetings/2026_12_16.md) |
| Dashboard | start view of the databrowser | meetings describe mainly preferences, type indexes and public/private settings (raw/meetings/2026_05_20.md) |
| Pivot | built for tests | also deployed for production on solidcommunity.net (raw/meetings/2026_04_01.md) |
| StagingBranchWorkflow | main is the default | staging decided as default 2026-11-25 (raw/meetings/2026_11_25.md) |

## altLabel candidates

- Human-readable pane: "Human pane" (raw/releases/mashlib.md, raw/meetings/2026_11_18.md).
- Navbar: "Tab bar" (raw/meetings/2026_06_24.md).
- Account menu: "Header menu", "top-right dropdown" (raw/docs/solid-panes/README.md, raw/meetings/2026_06_24.md).
- FileTree: "tree view" (raw/meetings/2026_08_19.md). FileExplorer: "Folder view", old interface (raw/user-guide-legacy/README.md). FileActionsMenu: "overflow menu", "resource menu", "three dots menu" (raw/meetings/2026_08_19.md, raw/meetings/2026_06_10.md).
- ManageAccess: "managed access" (raw/meetings/2026_10_07.md, raw/meetings/2026_11_04.md, raw/meetings/2026_11_11.md).
- AuthenticationLibrary: "UVDSL", "uvdsl OIDC client" (raw/docs/solid-logic/README.md, raw/meetings/2026_06_17.md).
- Image pane: "Slideshow pane" (unconfirmed, raw/docs/solid-panes/README.md).
- Dashboard: "Private things" / "Public things" (raw/user-guide-legacy/README.md).
- StandaloneWebApp: "Databrowser Webapp" (raw/docs/mashlib/README.md).
- Not proposed: "Meshlib", "Matchlib", "MASHTIP", "Pivo" are transcription errors in AI notes (raw/meetings/2026_06_26.md, 2026_08_12.md, 2026_08_19.md).
- "CSS" also means style sheets in some notes (raw/meetings/2023_03_15.md); a scope note on CSS could help.

## Defects in `config/taxonomy.ttl` (report only, not fixed)

1. RESOLVED by the maintainer on 2026-12-18 (items 1 and 2): AccessControl: altLabel `" Access Control Policy Language"` has a leading space, and its definition literal is `"The access control policy standard.@en"` (the `@en` is inside the string, so it has no language tag).
2. (resolved, see 1) DesignSystem altLabel "Stroybook" is now "Storybook" and Pane altLabel "soldios pane" is now "solidos pane".
3. Labels with no support in the raw files: "Solid Desktop App", "SolidOS Desktop App", "Word pane", "docx pane", "Page chrome", "File tree" (exact), "Pane selection" (exact), "solidos-toolkit" (exact), "Staging branch workflow" (exact), "Pod server", "Tool index".
4. Structure: Navigation sits under Topics, which is defined as work and ideas, but the sources describe product chrome (raw/docs/solid-panes/docs/navigation-design.md). ProfileHeading sits under ProfilePane but the heading is shared by profile, social and storage panes (raw/meetings/2026_10_14.md). Dashboard sits under Pane while the sources call it a page or start view.
5. Shared labels "mashlib" (Mashlib, SolidOS) and "Storage" (Pod, StorageMenuItem) are disambiguated by scope notes. Writers marked these uses as uncertain: "mashlib is used as the Databrowser" (raw/docs/mashlib/README.md, tagged SolidOS); "Storage view" in raw/meetings/2026_06_24.md and "multiple storages" menu items in raw/meetings/2026_08_19.md (tagged StorageMenuItem); "SolidOS 3.0.0" tied to mashlib v3.0.0 by date; "Mashlib browse.html" (raw/meetings/2026_11_18.md).
