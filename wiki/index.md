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

- [SolidOS](concepts/solidos.md) [mixed]: the interface to Solid Pods that the legacy guide calls the SolidOS Databrowser Frontend, still in development in 2026-11. [src: raw/user-guide-legacy/README.md] [src: raw/meetings/2026_11_25.md]
- [mashlib](concepts/mashlib.md) [new]: versioned release (3.7.2 published) on top of which pane changes are made; no formal definition in the sources. [src: raw/meetings/2026_11_25.md]
- [Pane](concepts/pane.md) [mixed]: a view in the Databrowser; interface of name, icon, label and render function. [src: raw/meetings/2026_11_25.md] [src: raw/user-guide-legacy/appendix/userroles.md]
- [Pane selection](concepts/pane-selection.md) [mixed]: how a pane or view is chosen for a resource; rules documented per interface. [src: raw/meetings/2026_11_25.md] [src: raw/docs/source-pane/README.md]
- [Source pane](concepts/source-pane.md) [mixed]: Solid-compatible source code editor; "Source view" in the legacy guide. [src: raw/docs/source-pane/README.md]
- [Human-readable pane](concepts/human-readable-pane.md) [new]: text-oriented content; image and video leave it, docx is proposed for an office pane. [src: raw/meetings/2026_11_25.md]
- [Image pane](concepts/image-pane.md) [new]: separate image pane restored in 2026-11. [src: raw/meetings/2026_11_25.md]
- [Video pane](concepts/video-pane.md) [mixed]: separate video pane restored in 2026-11; the legacy guide lists a Video view. [src: raw/meetings/2026_11_25.md]
- [Sharing pane](concepts/sharing-pane.md) [mixed]: who can access a folder or file; planned redesign items (2026-11) and the legacy Sharing view. [src: raw/meetings/2026_11_25.md] [src: raw/user-guide-legacy/views/sharing/userguide.md]
- [Access control](concepts/access-control.md) [mixed]: permissions on folders and resources (read, create, update, delete); ACP levels mentioned in 2026-11. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- [File explorer](concepts/file-explorer.md) [mixed]: feature whose completion gates release 3.2.0; hosts the source pane via a provider. [src: raw/meetings/2026_11_25.md] [src: raw/docs/source-pane/README.md]
- [File explorer provider](concepts/file-explorer-provider.md) [mixed]: `solid-ui-file-explorer-provider`, beneath which the source pane is mounted. [src: raw/docs/source-pane/README.md]
- [File tree](concepts/file-tree.md) [old]: the legacy guide's Folder view, an expandable tree of folders and data resources. [src: raw/user-guide-legacy/README.md]
- [Three-dot menu](concepts/three-dot-menu.md) [new]: menu planned to receive Delete and, later, public/private index settings. [src: raw/meetings/2026_11_25.md]
- [Pod](concepts/pod.md) [old]: where a user's data is stored (legacy guide). [src: raw/user-guide-legacy/README.md]
- [Storage](concepts/storage.md) [old]: the personal storage of a user's WebID (legacy guide). [src: raw/user-guide-legacy/README.md]
- [Storage menu item](concepts/storage-menu-item.md) [old]: "Your storage" dropdown item (legacy guide); the newer "Storage" label is not documented. [src: raw/user-guide-legacy/README.md]
- [Container](concepts/container.md) [mixed]: holds resources; shown as folders in the legacy guide. [src: raw/user-guide-legacy/README.md] [src: raw/docs/source-pane/README.md]
- [Resource](concepts/resource.md) [mixed]: item identified by a URI that SolidOS displays and edits. [src: raw/user-guide-legacy/README.md]
- [Content type](concepts/content-type.md) [mixed]: kind of a resource that influences which pane or view is offered. [src: raw/docs/source-pane/README.md] [src: raw/user-guide-legacy/appendix/userroles.md]

Other terms:

- `Knowledge base`: the curated queryable corpus of facts.
- `Source`: an authoritative or semi-authoritative artifact kept with provenance.

## Workflow

- Keep raw public material under `raw/`.
- `config/` is maintained by humans. Propose changes to concepts or sources in a PR description or an issue; do not edit it.
- Write human-readable summaries in the wiki.
- Record ingest and lint actions in `wiki/log.md`.