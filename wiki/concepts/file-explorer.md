---
type: concept
title: File explorer
description: The file explorer is the SolidOS feature whose completion gates release 3.2.0 in the 2026-11 meeting and which hosts the source pane through a provider; its scope is not otherwise defined.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileExplorer
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# File explorer

## Definition
The raw sources do not define the file explorer or list its features. They show it as the main work item of the 2026-11 release plan and as the host for panes such as Source.

- **Meeting, 2026-11 (new interface):** finishing the file explorer is on the list of next steps for the NLnet grant; the team is “full steam ahead” on it, estimated at about 1–2 months. [src: raw/meetings/2026_11_25.md]
- **Release gate:** the next release (3.2.0) is to happen only when the file explorer is completely finished, and tickets for it are tagged “320 next”. [src: raw/meetings/2026_11_25.md]
- **Source-pane README (mixed interface):** the source pane returns a headless provider that is mounted beneath `solid-ui-file-explorer-provider` using `composeExplorer`, so that the provider and the editor card share the store, resource URI and editor registration contract. [src: raw/docs/source-pane/README.md]
- **Legacy guide (old interface):** the guide does not use the term; its Folder view displays the resources within the container in a tree. Whether the file explorer replaces that view is not documented. [src: raw/user-guide-legacy/README.md]
- **Open:** the meeting’s technical topics list items such as moving Delete into the 3 dot menu and showing folders and files based on permissions, but the meeting text does not say that they belong to the file explorer. [src: raw/meetings/2026_11_25.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Storage](storage.md), [Storage menu item](storage-menu-item.md).
Narrower: [Pane](pane.md), [File explorer provider](file-explorer-provider.md), [Three-dot menu](three-dot-menu.md), [File tree](file-tree.md), [Pane selection](pane-selection.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting makes finishing the file explorer a release priority; its other topics (Delete, 3 dot menu) are not explicitly tied to the explorer. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README describes mounting Source under the file-explorer provider. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide describes the old Folder view as a tree for navigating folders and data resources. [src: raw/user-guide-legacy/README.md]
