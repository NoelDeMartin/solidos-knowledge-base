---
okf_version: "0.3"
title: SolidOS knowledge base
description: LLM-maintained map and synthesis of public SolidOS sources (docs, issues, meetings, legacy user guide). Start here for SolidOS questions, then follow citations to raw sources.
license: MIT
---
# Wiki index

This file is the canonical entry point for knowledge queries. Read it before answering questions or making changes.

## High-level map

- Concepts: see `wiki/concepts/`
- Decisions: see `wiki/decisions/`
- Analyses: see `wiki/analyses/`
- Known issues and open design items: `wiki/known-issues.md`
- FAQ: `wiki/faq.md`
- Glossary: `wiki/glossary.md`
- Raw evidence: `raw/`
- RDF metadata: `config/`

## Concepts

Scope in brackets is the `x-solidos-scope.interface` value: new, old (legacy guide) or mixed. Every concept page defines the term with per-claim citations to `raw/`.

- [SolidOS](concepts/solidos.md) [mixed]: the operating system for Solid (Databrowser frontend, webapp, desktop app and software stack); the legacy guide calls the frontend the SolidOS Databrowser Frontend. [src: raw/docs/solidos/README.md] [src: raw/user-guide-legacy/README.md]
- [mashlib](concepts/mashlib.md) [mixed]: the library (`mashlib.js`) compiling solid-logic, pane-registry, solid-ui and solid-panes; also a versioned release (latest v3.1.2, 2026-11-23). [src: raw/docs/mashlib/README.md] [src: raw/releases/mashlib.md]
- [Pane](concepts/pane.md) [mixed]: a view in the Databrowser; interface of name, icon, label and render function; registered in the pane registry. [src: raw/meetings/2026_11_25.md] [src: raw/docs/solid-panes/README.md] [src: raw/docs/pane-registry/README.md]
- [Pane selection](concepts/pane-selection.md) [mixed]: how a pane or view is chosen for a resource: each pane is asked in order and the most specific wins; rules documented per interface. [src: raw/docs/solid-panes/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]
- [Source pane](concepts/source-pane.md) [mixed]: Solid-compatible source code editor; "Source view" in the legacy guide. [src: raw/docs/source-pane/README.md]
- [Human-readable pane](concepts/human-readable-pane.md) [new]: text-oriented content; image and video leave it, docx is proposed for an office pane. [src: raw/meetings/2026_11_25.md]
- [Image pane](concepts/image-pane.md) [new]: separate image pane restored in 2026-11. [src: raw/meetings/2026_11_25.md]
- [Video pane](concepts/video-pane.md) [mixed]: separate video pane restored in 2026-11; the legacy guide lists a Video view. [src: raw/meetings/2026_11_25.md]
- [Sharing pane](concepts/sharing-pane.md) [mixed]: who can access a folder or file; planned redesign items (2026-11) and the legacy Sharing view. [src: raw/meetings/2026_11_25.md] [src: raw/user-guide-legacy/views/sharing/userguide.md]
- [Access control](concepts/access-control.md) [mixed]: permissions on folders and resources (read, create, update, delete); ACP (Access Control Policy) levels mentioned in 2026-11. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- [File explorer](concepts/file-explorer.md) [mixed]: feature whose completion gates release 3.2.0; hosts the source pane via a provider. [src: raw/meetings/2026_11_25.md] [src: raw/docs/source-pane/README.md]
- [File explorer provider](concepts/file-explorer-provider.md) [mixed]: `solid-ui-file-explorer-provider`, beneath which the source pane is mounted. [src: raw/docs/source-pane/README.md]
- [File tree](concepts/file-tree.md) [old]: the legacy guide's Folder view, an expandable tree of folders and data resources. [src: raw/user-guide-legacy/README.md]
- [Three-dot menu](concepts/three-dot-menu.md) [new]: menu planned to receive Delete and, later, public/private index settings. [src: raw/meetings/2026_11_25.md]
- [Pod](concepts/pod.md) [mixed]: where a user's data is stored; a personal data store provisioned with a WebID. [src: raw/docs/solidos/README.md] [src: raw/user-guide-legacy/README.md]
- [Storage](concepts/storage.md) [mixed]: the user's personal storage; "Your storage" in the legacy guide, a Storage view in the solid-panes docs. [src: raw/user-guide-legacy/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]
- [Storage menu item](concepts/storage-menu-item.md) [mixed]: "Your storage" in the legacy guide (old interface), "Storage" in the new interface where it replaces the old item (maintainer statement, unsourced). [src: raw/user-guide-legacy/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]
- [Container](concepts/container.md) [mixed]: holds resources; shown as folders in the legacy guide. [src: raw/user-guide-legacy/README.md] [src: raw/docs/source-pane/README.md]
- [Resource](concepts/resource.md) [mixed]: item identified by a URI that SolidOS displays and edits. [src: raw/user-guide-legacy/README.md]
- [Content type](concepts/content-type.md) [mixed]: kind of a resource that influences which pane or view is offered. [src: raw/docs/source-pane/README.md] [src: raw/user-guide-legacy/appendix/userroles.md]

Other terms:

- `Knowledge base`: the curated queryable corpus of facts.
- `Source`: an authoritative or semi-authoritative artifact kept with provenance.

## Analyses

Non-concept pages that synthesize the developer documentation in `raw/docs/` (README snapshots of 2026-12-15). Their topics have no taxonomy concept yet; see the PR description for proposed concepts.

- [SolidOS repositories](analyses/repositories.md): what each repository contains and how they depend on each other. [src: raw/docs/solidos/README.md] [src: raw/docs/mashlib/README.md]
- [Release process](analyses/release-process.md): release orchestrator modes, build order, versioning and Node upgrades. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- [Contributing guidelines](analyses/contributing-guidelines.md): coding, testing, accessibility and AI-usage rules. [src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]
- [Authentication and fetching](analyses/authentication-and-fetching.md): login, private resources and redefining fetch. [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]
- [Data conventions](analyses/data-conventions.md): how the databrowser stores profiles, chats, address books, folders and issue trackers. [src: raw/docs/solid-panes/docs/conventions.md]
- [Navigation in solid-panes](analyses/navigation.md): what decides the displayed pane, navbar, heading and explorer header. [src: raw/docs/solid-panes/docs/navigation-design.md]
- [Forms and visual language](analyses/forms-and-visual-language.md): solid-ui Forms and the databrowser's visual rules. [src: raw/docs/solid-ui/docs/FormsReadme.md] [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- [Initial knowledge map](analyses/initial-knowledge-map.md): the intended structure of the knowledge base.
- [SolidOS vision, goals and hot topics](analyses/project-vision.md): the North Star, the old vision page, the Chat and UI/UX topics and the Solid Symposium 2026 talk. [src: raw/docs/project-pod/SolidOSNorthStar.html]
- [NLnet grant milestones](analyses/nlnet-grant-milestones.md): what each 2025-2026 milestone delivered, release numbers, and the new layout and file explorer. [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]
- [mashlib releases](analyses/mashlib-releases.md): release dates and notes of every mashlib version, and the resolution of the 3.1.0 / 3.7.2 conflict. [src: raw/releases/mashlib.md]
- [Blog posts on linked-data frontends](analyses/blog-posts-linked-data-frontends.md): public data, RDF-described frontends, RDF forms (2021-2022). [src: raw/blog/2022/RDF-forms-for-Solid_index.html]

### Team meeting digests

Chronological digests of the weekly team meetings in `raw/meetings/` (170 files, 2021-10-20 to 2026-12-16). Each lists decisions, releases, topics, open items and gaps with a citation per bullet. Notes for some weeks are missing in `raw/` (for example 2026-10-21 and 2026-10-28).

- [2021-10 to 2022-05](analyses/meetings-2021-10-to-2022-05.md)
- [2022-05 to 2022-10](analyses/meetings-2022-05-to-2022-10.md)
- [2022-10 to 2023-04](analyses/meetings-2022-10-to-2023-04.md)
- [2023-04 to 2024-01](analyses/meetings-2023-04-to-2024-01.md)
- [2024-02 to 2026-04](analyses/meetings-2024-02-to-2026-04.md)
- [2026-04-22 to 2026-05-20](analyses/meetings-2026-04-22-to-2026-05-20.md)
- [2026-05-26 to 2026-06-10](analyses/meetings-2026-05-26-to-2026-06-10.md)
- [2026-06-17 to 2026-08-05](analyses/meetings-2026-06-17-to-2026-08-05.md)
- [2026-08-12 to 2026-09-23](analyses/meetings-2026-08-12-to-2026-09-23.md)
- [2026-10-07 to 2026-11-18](analyses/meetings-2026-10-07-to-2026-11-18.md)
- [2026-11-25 to 2026-12-16](analyses/meetings-2026-11-25-to-2026-12-16.md)

## Workflow

- Keep raw public material under `raw/`.
- `config/` is maintained by humans. Propose changes to concepts or sources in a PR description or an issue; do not edit it.
- Write human-readable summaries in the wiki.
- Record ingest and lint actions in `wiki/log.md`.