# New-concept candidates from the first-time ingest (2026-12-18)

Local drafts only. No PR was opened and nothing was committed. Under AGENTS.md section 8 each candidate would be its own `propose-concept` PR from `.github/PULL_REQUEST_TEMPLATE/propose-concept.md`, with `tax:TODO-<Name>` placeholder IRIs. The pages that mention these topics were not set to `draft`, because no proposal PR is open. A candidate is listed when two or more raw files mention it; weak ones are at the end. Evidence is from the writers' findings, so check each passage before opening a PR.

## Strong (several files, a clear parent)

| Candidate (variants) | Suggested parent | Evidence |
|---|---|---|
| Under the hood pane ("under-the-hood", "underthehood") | `tax:Pane` | raw/user-guide-legacy/views/underthehood/userguide.md, raw/user-guide-legacy/README.md, raw/docs/solid-panes/README.md, raw/meetings/2026_12_09.md. The Delete concept already refers to it. |
| Meeting pane ("meeting-pane") | `tax:Pane` | raw/docs/meeting-pane/README.md, raw/user-guide-legacy/views/meeting/userguide.md, raw/meetings/2022_04_20.md, raw/meetings/2026_07_29.md, raw/meetings/2026_10_07.md |
| Folder pane ("folder-pane"; "Folder" is already an altLabel of Container) | `tax:Pane` | raw/docs/folder-pane/README.md, raw/docs/solid-panes/docs/navigation-design.md, raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html |
| Markdown pane ("markdown-pane"); may instead be an altLabel of Human-readable pane | `tax:Pane` | raw/docs/markdown-pane/README.md, raw/meetings/2021_12_01.md, raw/meetings/2022_04_27.md |
| Context pane ("context-pane") | `tax:Pane` | raw/meetings/2026_10_14.md, raw/meetings/2026_12_02.md, raw/meetings/2026_12_09.md |
| Schedule pane / Scheduled event, Notepad (legacy primary views) | `tax:Pane` | raw/user-guide-legacy/README.md, raw/meetings/2026_12_16.md |
| Activity streams pane | `tax:Pane` | raw/meetings/2022_04_06.md, raw/docs/activitystreams-pane/ |
| DPoP ("dpop") | `tax:Authentication` | raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md (title only), raw/meetings/2022_01_26.md, raw/meetings/2022_02_02.md, raw/meetings/2022_04_20.md |
| Solid-OIDC ("Solid OIDC", "solid-oidc") | `tax:Authentication` | raw/docs/specs/solid-protocol-0.11.0.html, raw/docs/solid-logic/README.md |
| WAC (Web Access Control, ACL); or an altLabel of Access control | `tax:AccessControl` | raw/docs/specs/solid-protocol-0.11.0.html, raw/meetings/2026_06_03.md, raw/meetings/2026_08_12.md |
| Roles / user roles ("User types") | `tax:PreferencePane` | raw/user-guide-legacy/appendix/userroles.md, raw/docs/solid-panes/README.md (old interface only per sources) |
| Trusted applications ("trusted apps") | `tax:AccessControl` | raw/user-guide-legacy/README.md, raw/meetings/2022_03_02.md, raw/meetings/2026_10_07.md |
| Discovery code (profile, preference and type index discovery) | `tax:TypeIndex` (or none) | raw/meetings/2022_05_25.md, raw/meetings/2022_06_22.md, raw/meetings/2022_06_29.md, raw/meetings/2022_07_13.md |
| Ecosystem CI / nightly staging deployment ("nightly deployment") | `tax:CI` | raw/meetings/2026_06_26.md, raw/meetings/2026_07_01.md, raw/meetings/2026_07_22.md |
| Pane interface (name, icon, label, render) | `tax:Pane` or `tax:PaneSelection` | raw/meetings/2026_11_04.md, raw/meetings/2026_11_25.md |
| rdflib ("rdflib.js") | `tax:SolidOSStack` | raw/docs/solidos/README.md, raw/docs/solid-logic/README.md, many meetings |
| People search | `tax:SocialPane` or `tax:SolidUI` | raw/meetings/2026_05_27.md, raw/meetings/2026_06_10.md, raw/meetings/2026_06_17.md |
| Signed chat messages | `tax:ChatPane` | raw/meetings/2023_04_12.md, raw/meetings/2023_05_10.md, raw/meetings/2023_05_24.md, raw/meetings/2023_12_06.md |
| Data islands | `tax:Resource` (or none) | raw/meetings/2022_08_31.md, raw/meetings/2023_01_25.md |
| GSS (a server; expansion not stated) | `tax:SolidServer` | raw/meetings/2026_06_10.md, raw/meetings/2026_11_18.md, raw/meetings/2026_12_16.md |
| Storybook (already an altLabel of Design system since the typo "Stroybook" was corrected; a concept only if it needs its own page) | `tax:DesignSystem` | raw/docs/solid-ui/README.md, raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html |
| Solid Symposium (events) | none obvious | raw/meetings/2026_11_04.md, raw/meetings/2026_11_25.md, raw/meetings/2026_12_16.md |

## Weak (one source or probably out of scope)

Resource service (solid-logic), Profile card guard (Pivot), Creator field, Community type index, PREP notifications, Headless components, Origin class, Semantic agents / MCP access to pods, Private label index in PodOS, Solid Practitioners group, Aerogel and Soukai, container representation (`index.ttl`), Knowledge Base repository, LWSD, ODI / Solid Community Net, rate limiting (429), Providers, Gitter archive migration, board labels.

## Not checked

The writers searched only the files they read. A full pass with spelling variants (AGENTS.md section 7.2) should run before any PR is opened.
