# mashlib releases

## Question

When was each mashlib version released, what did the releases contain, and how do the GitHub release dates compare with what the team meetings say?

## Answer

Scope: the 48 GitHub releases of the mashlib repository, retrieved 2026-12-16 (`raw/releases/mashlib.md`), compared with the team-meeting notes. Interface: not applicable (library versions). Authority order of AGENTS.md section 4 applies: the release list is a changelog record and ranks above meeting notes for "when was X released". [src: raw/releases/mashlib.md]

### Resolution of the 3.1.0 / 3.7.2 conflict

- **mashlib 3.1.0 was published on 2026-11-16** (GitHub release at 18:52 UTC, notes include PRs for the new layout, storage from the new design and mobile styles in `browse.html`). The 2026-11-18 meeting says "published yesterday", i.e. 2026-11-17; the one-day difference is not explained and the GitHub date is used. [src: raw/releases/mashlib.md] [src: raw/meetings/2026_11_18.md]
- **mashlib 3.1.1 was published on 2026-11-18** (19:15 UTC, "depend on solid-panes 5.1.1") and **3.1.2 on 2026-11-23** (18:12 UTC, a release merge PR). [src: raw/releases/mashlib.md]
- **No release 3.7.2 exists** in the release list: after 3.1.2 there is nothing newer on 2026-12-16. The 2026-11-25 meeting notes say a maintainer "published mashlib 3.7.2" and, in the same notes, a maintainer says he would "stay on 3.1.x". The most likely reading is that "3.7.2" in the notes is a transcription error for **3.1.2** (published two days before the meeting). This reading is an inference; no source states it directly. [src: raw/meetings/2026_11_25.md] [src: raw/releases/mashlib.md]
- Earlier open point "2.3.3 versus 3.3.3" (2026-08-26 notes): the release list has **v2.3.3 on 2026-08-26**, so "3.3.3" was a typo in the notes. [src: raw/releases/mashlib.md] [src: raw/meetings/2026_08_26.md]

### Release list (2021-11 onward)

| Version | Published (UTC) | Notes in the release (summary) |
|---|---|---|
| v3.1.2 | 2026-11-23 | Release merge PR. |
| v3.1.1 | 2026-11-18 | Depends on solid-panes 5.1.1. |
| v3.1.0 | 2026-11-16 | New layout work: solid-panes webpack aliases, refactored solid-pane navigation, storage from the new design, mobile styles in `browse.html`, direct-URL layout fix. |
| v3.0.0 | 2026-09-29 | Design system and primitive styles imported from solid-ui, new layout, legacy header removed, chunking turned on, dependency updates automated on staging, auth fixes in `browse.html`. |
| v2.3.3 | 2026-08-26 | UVDSL authentication work (third patch). |
| v2.3.2, v2.3.1 | 2026-08-21, 2026-08-20 | UVDSL authentication work. |
| v2.3.0 | 2026-08-19 | Dependency bumps, Dependabot configuration removed, UVDSL authentication work. |
| v2.2.2 | 2026-06-04 | Login fix and dependency bumps. |
| v2.2.1 | 2026-05-27 | Post milestone 3m, an accessibility main-landmark change, dependency bumps (TypeScript 6). |
| v2.2.0 | 2026-04-24 | Milestone 3m work in progress and dependency bumps. |
| v2.1.6 | 2026-04-07 | GitHub release step added to CI, Node 22 to 20 for the publish job, license fix. |
| v2.1.5 | 2026-03-28 | Inline CSS moved to files in profile-pane and contacts-pane, HTML5 and ARIA labels, axe tests, pronouns and nickname moved to contacts-pane forms, RDF form CSS and ontologies cleaned. |
| v2.1.4 | 2026-03-23 | Node 22 to 24 update. |
| v2.1.3 | 2026-02-23 | Dependencies, "edit profile". |
| v2.1.2 | 2026-02-15 | Skip-link reverted, gh-pages publishing, auto-merge of Dependabot. |
| v2.1.0 | 2026-01-31 | Start of the new style with HTML5 and ARIA beginning with profile-pane; rdflib 2.3.5. (No v2.1.1 in the list.) |
| v2.0.0 | 2025-11-29 | "Improvements" (the NLnet milestone 1.b modernization). |
| v1.11.1 | 2025-09-24 | Updated Inrupt authentication library. |
| v1.11.0 | 2025-08-29 | Node 20.19.2, dependency updates. |
| v1.10.4 | 2025-02-14 | Minor code updates; content-type parameters removed in the human-readable and dokieli panes. |
| v1.10.3 | 2025-02-05 | rdflib 2.2.36 (update manager prefers SPARQL when available) and solid-panes 3.6.2 (private HTML works on CSS). |
| v1.8.11 | 2024-04-30 | Fix for failing to create a new dokieli pane. |
| v1.8.10 | 2024-04-03 | Chat security: messages append-only and signed with keys stored in the user's pod, threads added; rdflib change to metadata on `unload`. |
| v1.8.9 | 2023-12-17 | rdflib `n3-patch`, ECDSA chat key functions (public key in `profile/keys`, private key in `settings/keys`), Append-only chat default, container creation by PUT, double URL-encoding and metadata-flush fixes. |
| v1.8.8 | 2023-03-17 | Login fixes (hash fragment as redirect URL). |
| v1.8.7 | 2023-03-01 | New JSON-LD serializer in rdflib, solid-logic v3 (NamedNode parameters), source-pane compact button and HTML data-island validation, profile-pane shows "Your Stuff". |
| v1.8.6 | 2023-02-17 | No release notes. |
| v1.8.5 | 2022-11-19 | Full stack updated (each pane redone). |
| v1.8.2, v1.8.1, v1.8.0 | 2022-04-15, 2022-04-01, 2022-04-01 | 1.8.x line; the mashlib README says the old `UI.authn.loginStatusBox` no longer works from v1.8.0. [src: raw/docs/mashlib/README.md] |
| v1.7.18, v1.7.17, v1.7.16, v1.7.13, v1.7.12 | 2022-01-29, 2022-01-28, 2021-12-31, 2021-12-27, 2021-11-12 | 1.7.x line; the mashlib README says `authn` no longer exists in solid-ui from mashlib 1.7.18 (solid-ui 2.4.16). [src: raw/docs/mashlib/README.md] |

Earlier tags (v0.7.19 pre-release 2019-06, v1.1.0 to v1.2.0 in 2019-09 to 2019-11) exist but are not summarised. There is no GitHub release between v1.8.11 (2024-04-30) and v1.10.3 (2025-02-05). [src: raw/releases/mashlib.md]

### Meeting reports compared with release dates

- Meeting reports of 1.8.1 (2022-04-06), 1.8.5 (2022-11-23), 1.8.7 (2023-03-01), 1.8.10 (2024-04-03), 1.10.3 (2025-02-05), 2.1.3 (2026-02-25), 2.1.5 (2026-04-01) and 2.2.0 (2026-05-06, test server) agree with the release dates within a few days. [src: raw/meetings/2022_04_06.md] [src: raw/meetings/2022_11_23.md] [src: raw/meetings/2024_04_03.md] [src: raw/meetings/2026_04_01.md] [src: raw/releases/mashlib.md]
- The 2026-06-03 meeting says `browse.html` was broken with the older login client and a new mashlib was needed; v2.2.2 (2026-06-04) is titled "Fix/login". The 2026-06-17 target tag v2.3.0 was released on 2026-08-19, in line with the "intermediate release" planned in the 2026-08-19 meeting. [src: raw/meetings/2026_06_03.md] [src: raw/meetings/2026_06_17.md] [src: raw/meetings/2026_08_19.md] [src: raw/releases/mashlib.md]
- Release notes name pull-request authors by GitHub handle; handles were replaced in the raw copy and are not used here. [src: raw/releases/mashlib.md]

See also [NLnet grant milestones](nlnet-grant-milestones.md), [Release process](release-process.md) and [mashlib](../concepts/mashlib.md).

## Evidence

- `raw/releases/mashlib.md`
- `raw/meetings/2026_11_18.md`, `raw/meetings/2026_11_25.md`, `raw/meetings/2026_08_26.md`
