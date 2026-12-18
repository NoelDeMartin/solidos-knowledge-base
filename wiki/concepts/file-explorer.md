---
type: concept
title: File explorer
description: SolidOS feature made of a tree on the left and, on the right, a pane that renders the selected item; rendered when the Storage menu item is clicked.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/source-pane/README.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_03_25.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileExplorer
---

# File explorer

The SolidOS feature for browsing a Pod. The taxonomy definition is a tree on the left and, on the right, a pane that renders the selected item according to its content type or file extension, shown when the Storage menu item is clicked. The sources show this as a target design that was only partly built by 2026-12 (see below), and an older folder view in the old interface.

## Names

Preferred label "File explorer". In the old interface the equivalent is the "Folder" view and the "Your storage" menu item (see [Storage menu item](storage-menu-item.md)). No separate old-interface name "file explorer" appears in the legacy guide [src: raw/user-guide-legacy/README.md].

## What the sources say

### Old interface

- Folder view: the folder and data resources of the root folder are shown as a tree; the user expands and collapses folders and resources, and opens a resource with an icon; a resource of a well-known type opens in its view, otherwise the user clicks a view icon (old interface, legacy guide v. commit 2022-11-19) [src: raw/user-guide-legacy/README.md].
- "Your storage" opens "a folder view of your storage" (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].
- Delete is done in the Under the Hood view (old interface, legacy guide); see [Delete](delete.md) [src: raw/user-guide-legacy/README.md].

### New interface

- **Layout change.** The 2026-11 blog describes moving from inline resource displays to a dedicated viewing area on the right, where selected resources show from the top; it calls the file explorer one of the most complex redesign areas, and says a Pod is fundamentally different from conventional file explorers (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- **Header and storage view.** In solid-panes, Storage is an explicit view whose pane item renders the storage root with the storage header, sidebar and listing visible; selecting resources inside Storage replaces only its content area. A file explorer header is shown for resources and containers but never for profile, friends, preferences or dashboard panes, folder pane, root resources or WebIDs (new interface, solid-panes commit 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- **Providers.** Editors such as the source pane mount beneath the `solid-ui-file-explorer-provider`; see [File explorer provider](file-explorer-provider.md) [src: raw/docs/source-pane/README.md].
- **Work items reported 2026-11.** For the folder pane: new layout, explorer header, three-dot menu, mobile friendliness, collapsible sidebar; in progress: pane icons, delete and make public/private, search, drag and drop. Source pane: new layout, code editor with syntax highlighting. Sharing became a standalone dialog. A mobile version was added [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- **Tree on the left.** The tree-left, content-right layout is a long-term target; it is not documented as released (see History) [src: raw/meetings/2026_08_19.md]. The new-interface tree is therefore only partly documented; see [File tree](file-tree.md).
- **Pane choice.** Which pane renders the selected item: see [Pane selection](pane-selection.md).

## History

- 2026-03-25: a refactor of the Solid Panes file explorer was reported complete and the issue and meeting panes retested [src: raw/meetings/2026_03_25.md].
- 2026-06-03: the team aligned on current functionality (views, delete, sharing, source) before designing the file explorer; single-click select, double-click open and right-click options were suggested conventions [src: raw/meetings/2026_06_03.md].
- 2026-07-29: grant scope reduced (chat, meeting and issue panes removed), the remaining budget aimed at the file explorer; the source pane to become a read-only viewer with file actions moved to the file explorer [src: raw/meetings/2026_07_29.md].
- 2026-08-19: an "intermediate" file explorer shipped; the target design with a tree on the left and resources opening on the right was deferred as a long-term goal; a separate File Explorer pane shown when clicking the storage menu item was described as the ideal architecture [src: raw/meetings/2026_08_19.md].
- 2026-11-25: next release (3.2.0) only when the file explorer is completely finished; all tickets focus on it [src: raw/meetings/2026_11_25.md].
- 2026-10 blog: the file explorer and profile pane received the heaviest work of the milestone [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## Related

[Storage menu item](storage-menu-item.md), [File tree](file-tree.md), [File explorer provider](file-explorer-provider.md), [Pane selection](pane-selection.md), [Three-dot menu](file-actions-menu.md), [Trash](trash.md), [NLnet grant](nlnet-grant.md), [navigation design](../analyses/navigation-design.md), [legacy user guide](../analyses/legacy-user-guide.md).
