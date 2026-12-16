---
type: concept
title: Container
description: A container holds resources; the legacy guide (old interface) shows them as a folder tree, and the source-pane README mentions LDP containers.
sources:
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: data-conventions
  - resource: ../../raw/docs/folder-pane/README.md
    id: folder-pane-readme
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Container
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Container

## Definition
The raw sources do not define “container” formally. The legacy guide (old interface) speaks of folders and data resources, and its Folder view is described as displaying “the resources within the container in a tree-view”. [src: raw/user-guide-legacy/README.md]

- **Legacy guide (old interface):** the folders and data resources in the root folder are shown as a tree that is navigated by expanding and collapsing folders. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface):** new folders and data resources can be created in any Pod folder where the user has create access, and a Slideshow view shows the images contained within the container. [src: raw/user-guide-legacy/README.md]
- **Source-pane README (mixed interface):** JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when a server erroneously types the file as an LDP container, so “LDP container” is the term used for the server-side type. [src: raw/docs/source-pane/README.md]
- **Data conventions (mixed interface):** adding a "Folder" tool creates a new LDP container; for example `/foo/` is typed `ldp:BasicContainer`, `ldp:Container` and `ldp:Resource`, carries modification and size triples, and lists its members and sub-containers with `ldp:contains`. See [Data conventions](../analyses/data-conventions.md). [src: raw/docs/solid-panes/docs/conventions.md]
- **folder-pane README (mixed interface):** the folder pane is a "folder browser for a Solid file system": traverse, add new folders and objects, upload files by dragging them onto the green "+", and create a folder with the "+" and then the folder icon. [src: raw/docs/folder-pane/README.md]
- **Meeting, 2026-11 (new interface):** the Sharing pane notes mention setting a default for the folder and for its contents only, with the default being “folder and contents” and an advanced option adding a column of folder options; whether this is implemented is not documented. [src: raw/meetings/2026_11_25.md]

## Related concepts
Broader: [Storage](storage.md).
Related: [Sharing pane](sharing-pane.md), [Pane selection](pane-selection.md).
Also known as: Folder (old interface); LDP container (mixed interface)

## Source map
- `raw/docs/source-pane/README.md` — The README says JavaScript files may be erroneously typed by a server as an LDP container. [src: raw/docs/source-pane/README.md]
- `raw/meetings/2026_11_25.md` — The meeting discusses sharing defaults for folders and their contents. [src: raw/meetings/2026_11_25.md]
- `raw/user-guide-legacy/README.md` — The guide describes folders and data resources shown as a tree, and creating folders in a Pod. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/docs/conventions.md` — Describes the triples of an LDP container created by the Folder tool. [src: raw/docs/solid-panes/docs/conventions.md]
- `raw/docs/folder-pane/README.md` — Describes the folder pane's folder creation and upload. [src: raw/docs/folder-pane/README.md]
