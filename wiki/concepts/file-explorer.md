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
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/meetings/2026_03_25.md
    id: 2026-03-25
  - resource: ../../raw/meetings/2026_04_16.md
    id: 2026-04-16
  - resource: ../../raw/meetings/2026_06_03.md
    id: 2026-06-03
  - resource: ../../raw/meetings/2026_07_29.md
    id: 2026-07-29
  - resource: ../../raw/meetings/2026_08_19.md
    id: 2026-08-19
  - resource: ../../raw/meetings/2026_09_23.md
    id: 2026-09-23
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
  - resource: ../../raw/meetings/2026_11_11.md
    id: 2026-11-11
  - resource: ../../raw/meetings/2026_12_16.md
    id: 2026-12-16
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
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
- **Navigation design (mixed interface):** the "file explorer header" is shown or hidden by pure rules: never for profile, friends, preferences or dashboard panes, never over the folder pane (which supplies its own storage header or navbar), never for root resources or WebIDs, and for account-menu views and panes with their own subject only when the URL is inside the viewer's own pod; indexed subjects (a container resolving to `index.ttl#this`) have none. See [Navigation in solid-panes](../analyses/navigation.md). [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Legacy guide (old interface):** the guide does not use the term; its Folder view displays the resources within the container in a tree. Whether the file explorer replaces that view is not documented. [src: raw/user-guide-legacy/README.md]
- **Open:** the meeting’s technical topics list items such as moving Delete into the 3 dot menu and showing folders and files based on permissions, but the meeting text does not say that they belong to the file explorer. [src: raw/meetings/2026_11_25.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2026-03-25:** the Solid Panes File Explorer refactor was reported completed. [src: raw/meetings/2026_03_25.md]
- **2026-04-16:** file explorer and storage designs were in progress and the file explorer stays in the grant scope. [src: raw/meetings/2026_04_16.md]
- **2026-06-03:** single-click selects, double-click is the equivalent of "open in place", and right-click or an action bar offers other representations. [src: raw/meetings/2026_06_03.md]
- **2026-07-29:** the file explorer is the biggest remaining grant task (about 6K budget left); the source pane's Edit, Share and three-dot menu actions move to it; a visible Upload button is missing and "Add" should cover upload and new folder. [src: raw/meetings/2026_07_29.md]
- **2026-08-19:** the two-row-header design was kept for an intermediate release and the tree-left/content-right design was deferred. [src: raw/meetings/2026_08_19.md]
- **2026-09-23:** the prototype has grid and list views, drag-and-drop upload and a trash, and stays out of the release. [src: raw/meetings/2026_09_23.md]
- **2026-11-04, 2026-11-11:** a mobile design was added (on mobile the breadcrumb shows only the parent container) while the explorer was still being finished and tested. [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_11_11.md]
- **2026-12-16:** file explorer grant work must be done manually, without AI. [src: raw/meetings/2026_12_16.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Storage](storage.md), [Storage menu item](storage-menu-item.md).
Narrower: [Pane](pane.md), [File explorer provider](file-explorer-provider.md), [Three-dot menu](three-dot-menu.md), [File tree](file-tree.md), [Pane selection](pane-selection.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting makes finishing the file explorer a release priority; its other topics (Delete, 3 dot menu) are not explicitly tied to the explorer. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README describes mounting Source under the file-explorer provider. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide describes the old Folder view as a tree for navigating folders and data resources. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/docs/navigation-design.md` — Defines when the file explorer header is shown. [src: raw/docs/solid-panes/docs/navigation-design.md]
