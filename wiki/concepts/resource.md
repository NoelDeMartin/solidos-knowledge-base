---
type: concept
title: Resource
description: A resource is an item identified by a URI that SolidOS displays and edits; the legacy guide (old interface) distinguishes folders from data resources.
sources:
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/user-guide-legacy/views/source/userguide.md
    id: legacy-source-view
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: data-conventions
  - resource: ../../raw/docs/solidos/documentation/SolidOS_fetcher.md
    id: solidos-fetcher
  - resource: ../../raw/meetings/2023_11_22.md
    id: 2023-11-22
  - resource: ../../raw/meetings/2026_06_03.md
    id: 2026-06-03
  - resource: ../../raw/meetings/2026_08_12.md
    id: 2026-08-12
  - resource: ../../raw/meetings/2026_09_23.md
    id: 2026-09-23
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
  - resource: ../../raw/meetings/2026_11_25.md
    id: 2026-11-25
  - resource: ../../raw/meetings/2026_12_09.md
    id: 2026-12-09
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Resource
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# Resource

## Definition
The raw sources do not define “resource” formally. The legacy guide (old interface) refers to “folder and data resources” in a Pod, which are navigated by URL or through a tree and are shown in views that depend on the resource’s type and the user’s role(s). [src: raw/user-guide-legacy/README.md]

- **Legacy guide (old interface):** a URL for a folder or data resource can be entered in the browser address bar to navigate directly to it. [src: raw/user-guide-legacy/README.md]
- **Legacy Source view (old interface):** the source of data resources (for example Turtle or HTML) can be viewed and edited; saving needs write access to the resource. [src: raw/user-guide-legacy/views/source/userguide.md]
- **Source-pane README (mixed interface):** a resource is addressed by a resource URI, which the editor receives together with fetched content; the pane can mint a new source code file and edit an existing one. [src: raw/docs/source-pane/README.md]
- **Data conventions (mixed interface):** a container such as `/foo/` is typed `ldp:Resource` as well as `ldp:Container`, and a Source tool creates an empty document as an LDP resource whose content type is guessed from its extension. [src: raw/docs/solid-panes/docs/conventions.md]
- **Fetching (developer docs):** the stack reads and writes resources through rdflib's fetcher; `fetcher.webOperation()` is to be used instead of `window.fetch`, and a replacement fetch must follow the Solid REST protocol. See [Authentication and fetching](../analyses/authentication-and-fetching.md). [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]
- **Meeting, 2026-11 (new interface):** the meeting does not define resources; it mentions files and folders in its Sharing pane notes, for example showing folders and files based on permissions. [src: raw/meetings/2026_11_25.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2023-11-22:** blank nodes are local identifiers with no URL. [src: raw/meetings/2023_11_22.md]
- **2026-06-03:** each item has an "open in place" button that reveals representation buttons, plus an "open link in new tab" button. [src: raw/meetings/2026_06_03.md]
- **2026-08-12:** a new Resource Service in solid-logic does recursive delete and removes the type-index entry. [src: raw/meetings/2026_08_12.md]
- **2026-09-23:** moving a resource breaks shared URIs; redirects or "see also"/"moved to" links were suggested and "move" was deferred. [src: raw/meetings/2026_09_23.md]
- **2026-12-09:** drag-and-drop copy URL / move was parked because changing URLs breaks incoming links. [src: raw/meetings/2026_12_09.md]
- **2026-11-04:** grid cards and list view show metadata and container counts, which cause extra requests and 429 errors. [src: raw/meetings/2026_11_04.md]

## Related concepts
Broader: [Storage](storage.md).
Related: [Content type](content-type.md), [Pane selection](pane-selection.md).
Also known as: Data resource (old interface); File (mixed interface)

## Source map
- `raw/docs/source-pane/README.md` — The README discusses a resource URI, fetched content, and saving edited source. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide describes data resources, their types, and viewing or creating them. [src: raw/user-guide-legacy/README.md]
- `raw/user-guide-legacy/views/source/userguide.md` — The Source view guide explains viewing and editing the source of data resources. [src: raw/user-guide-legacy/views/source/userguide.md]
- `raw/docs/solid-panes/docs/conventions.md` — Types containers as `ldp:Resource` and describes the Source tool. [src: raw/docs/solid-panes/docs/conventions.md]
- `raw/docs/solidos/documentation/SolidOS_fetcher.md` — Describes how resources are fetched and how the fetch can be redefined. [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]
