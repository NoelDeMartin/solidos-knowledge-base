---
type: analysis
title: Mashlib releases
description: All 48 GitHub releases of mashlib from v0.7.19 (2019-06-06) to v3.1.2 (2026-11-23), with a check of version numbers named in team meetings against the list.
sources:
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_08_26.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: ">=0.7.19 <=3.1.2"
  period: 2019-06/2026-11
  interface: mixed
---

# Mashlib releases

This page lists the GitHub releases of [Mashlib](../concepts/mashlib.md), the SolidOS repository and package. The release file holds 48 releases as returned by the GitHub API on 2026-12-16, newest first; GitHub handles in the notes were removed [src: raw/releases/mashlib.md]. Dates are the `published_at` date (UTC). The "what changed" column is a one-line summary of the published notes; many dependency bumps are not listed individually. For how releases are made, see [release process](release-process.md).

Facts visible in the list:

- Releases 2.x and 3.x are tagged `v2.x.y` and `v3.x.y`; the 3.0.0 notes mention importing the design system from solid-ui and removing the legacy header [src: raw/releases/mashlib.md].
- There is no v2.1.1 release in the file, although the v2.1.2 changelog compares against `v2.1.1` [src: raw/releases/mashlib.md].
- Two entries are tagged `1.1.4` (one `v1.1.4`, 2019-09-23, and one `1.1.4`, 2019-09-24), and `1.1.3` has no `v` prefix [src: raw/releases/mashlib.md].
- v0.7.19 is the only entry marked as a prerelease [src: raw/releases/mashlib.md].

## Release table

| Version | Published | What changed (one line) |
|---|---|---|
| v3.1.2 | 2026-11-23 | Release merge of `release/mashlib-202611231804` into main; no further notes. |
| v3.1.1 | 2026-11-18 | Depends on solid-panes 5.1.1. |
| v3.1.0 | 2026-11-16 | solid-panes webpack aliases, refactored pane navigation, table restructured to div, storage displayed from the new design, mobile styles for browse.html, direct-URL layout fix. |
| v3.0.0 | 2026-09-29 | Imports the design system and primitive styles from solid-ui, migrates solid-ui imports, turns on chunking, removes the legacy header, new layout, removes dashboard/navbar/header menu code, Web Awesome fixes. |
| v2.3.3 | 2026-08-26 | Notes list one PR titled "Uvdsl2". |
| v2.3.2 | 2026-08-21 | Notes list one PR titled "Uvdsl2". |
| v2.3.1 | 2026-08-20 | Notes list one PR titled "Uvdsl2". |
| v2.3.0 | 2026-08-19 | CI update, "Uvdsl2" PR, dependency bumps. |
| v2.2.2 | 2026-06-04 | Login fix, dependency bumps. |
| v2.2.1 | 2026-05-27 | Accessibility: `.app-view` promoted to the page-level main landmark; minor dependency updates; "Post milestone3m". |
| v2.2.0 | 2026-04-24 | "Milestone3m [WiP]" plus dependency bumps. |
| v2.1.6 | 2026-04-07 | GitHub release step added to the CI workflow, LICENSE.md fix, npm publish Node version change. |
| v2.1.5 | 2026-03-28 | Inline CSS moved to separate files in profile-pane and contacts-pane, ARIA labels and axe-core accessibility tests, pronouns and nickname moved to contacts-pane RDF forms. |
| v2.1.4 | 2026-03-23 | Node update (22-24) and dependency bumps. |
| v2.1.3 | 2026-02-23 | Dependencies and "edit profile". |
| v2.1.2 | 2026-02-15 | Typo fix, gh-pages publishing changes, skip-to-main-content feature added then reverted. |
| v2.1.0 | 2026-01-31 | Begins a new style with HTML5 and ARIA starting with profile-pane; rdflib 2.3.5; publish workflow update. |
| v2.0.0 | 2025-11-29 | "Improvements" plus dependency bumps. |
| v1.11.1 | 2025-09-24 | Updated the Inrupt authn library; dependency bumps. |
| v1.11.0 | 2025-08-29 | Project Node updated to 20.19.2; dependency updates. |
| v1.10.4 | 2025-02-14 | Minor code updates; content-type parameters removed in solid-panes. |
| v1.10.3 | 2025-02-05 | rdflib 2.2.36 and solid-panes 3.6.2; update manager prefers SPARQL when available; private HTML works in CSS. |
| v1.8.11 | 2024-04-30 | Bug fix: failure to create a new dokieli pane. |
| v1.8.10 | 2024-04-03 | Chat: improved security, append-only messages, messages signed with keys stored in the user's pod, threads added. |
| v1.8.9 | 2023-12-17 | Dependencies updated, CI on Node 16 and 18; rdflib n3-patch; ECDSA key functions in solid-ui; chat hardening. |
| v1.8.8 | 2023-03-17 | Login fixes (hash fragment not a valid redirect URL). |
| v1.8.7 | 2023-03-01 | rdflib 2.2.28 (new JSON-LD serializer), solid-logic v3, source-pane compact button, profile-pane shows "Your Stuff". |
| v1.8.6 | 2023-02-17 | No release notes. |
| v1.8.5 | 2022-11-19 | Full stack update: rdflib 2.2.21, contacts-pane 2.6.5 (group data model migration), profile-pane 1.0.13. |
| v1.8.2 | 2022-04-15 | Link fixes after repositories moved between GitHub organisations; QR code in profile-pane; 401 for private image on CSS; footer fix. |
| v1.8.1 | 2022-04-01 | Issue-pane fixes, fetch fix in solid-logic, drag-and-drop fix, Node 16 and webpack 5. |
| v1.8.0 | 2022-04-01 | No release notes. |
| v1.7.18 | 2022-01-29 | No release notes. |
| v1.7.17 | 2022-01-28 | No release notes. |
| v1.7.16 | 2021-12-31 | New markdown renderer in HumanReadablePane (edit with source-pane), dashboard update for browse.html, webpack 5. |
| v1.7.13 | 2021-12-27 | No release notes. |
| v1.7.12 | 2021-11-12 | Dashboard uses `pim:storage` to discover storage URLs; header menu for the user guide; chat, markdown-pane and login usability. |
| v1.2.0 | 2019-11-24 | New context object that views use. |
| v1.1.7 | 2019-11-07 | Bug fixes; solid-panes 2.0.4. |
| v1.1.6 | 2019-10-22 | New solid-ui and rdflib versions. |
| v1.1.5 | 2019-09-24 | Dependency upgrades (solid-ui 1.2.2, solid-panes 2.0.2). |
| 1.1.4 | 2019-09-24 | Dependency upgrade (solid-ui 1.2.1 text, link to v1.2.2). |
| v1.1.4 | 2019-09-23 | Dependency upgrade (solid-ui 1.2.1). |
| 1.1.3 | 2019-09-23 | Makes sure the profile is loaded for the user menu. |
| v1.1.2 | 2019-09-23 | Menu profile image fix; solid-panes 2.0.1, solid-ui 1.2.0. |
| v1.1.1 | 2019-09-02 | User-menu fixes after replacing reset.css with normalize.css. |
| v1.1.0 | 2019-09-02 | Global panes replace the view for normal panes; mashlib usable as a general-purpose library again. |
| v0.7.19 | 2019-06-06 | Dependency bump (solid-panes 1.3.3); prerelease. |

All rows: [src: raw/releases/mashlib.md].

## Release list compared with versions named in meetings

Team meeting notes sometimes name a version that does not match the release list. Each case was checked against both files.

1. **mashlib 3.1.0 and "yesterday" (2026-11-18).** The release list gives v3.1.0 published 2026-11-16 (18:52 UTC) [src: raw/releases/mashlib.md]. The notes dated 2026-11-18 say the maintainer "published MASHlib 3.1.0 yesterday" and had not yet updated the staging branch [src: raw/meetings/2026_11_18.md]. Resolved against the file date, "yesterday" is 2026-11-17, one day after the release list date. The list is the authority for the publication date; the notes may be paraphrasing loosely. Also on 2026-11-18, v3.1.1 was published at 19:15 UTC [src: raw/releases/mashlib.md]; the meeting notes do not mention it.
2. **"3.7.2" in the 2026-11-25 notes.** The notes say a maintainer "published mashlib 3.7.2" and had difficulties with NPM [src: raw/meetings/2026_11_25.md]. No v3.7.2 exists in the list; the newest release before that meeting is v3.1.2, published 2026-11-23 [src: raw/releases/mashlib.md]. (inference) "3.7.2" is a transcription slip for 3.1.2, supported by the date (two days before the meeting) and by the same notes saying the next version is 3.2.0 and the team was on 3.1.x [src: raw/meetings/2026_11_25.md].
3. **"3.3.3" in the 2026-08-26 notes.** The notes say a maintainer will publish "mashlib 3.3.3", while the same notes mention a pre-release 2.3.3-0, plans to publish "version 2.3.3", and an action item "Publish mashlib 2.3.3" [src: raw/meetings/2026_08_26.md]. The list has v2.3.3 published 2026-08-26 and no 3.3.3 [src: raw/releases/mashlib.md]. (inference) "3.3.3" is a slip for 2.3.3.

## Related

- [Mashlib](../concepts/mashlib.md)
- [Release process](release-process.md)
