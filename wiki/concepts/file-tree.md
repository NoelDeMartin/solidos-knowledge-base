---
type: concept
title: File tree
description: Tree on the left side of the file explorer.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileTree
---

# File tree

The tree on the left side of the [file explorer](file-explorer.md). The exact label "File tree" does not occur in the raw files; sources say "tree" or "tree view".

## Names

Preferred label "File tree"; alternative labels "Tree", "Resource tree". Bare "tree" is generic and counts here only in the file explorer context.

## What the sources say

### Old interface

- In the Folder view the root folder's folders and data resources are shown as a tree; the user navigates by expanding and collapsing entries (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].

### New interface

- **Intermediate release.** The 2026-08-19 meeting refers to a "tree view" and "tree items" that keep an "open in new tab" icon and from which a resource link is reachable by collapsing the folder tree and clicking the arrow icon (new interface, 2026-08-19) [src: raw/meetings/2026_08_19.md].
- **Target design.** The ultimate design is a tree on the left with resources opening on the right; this was not part of the intermediate release and was called a long-term goal (new interface, 2026-08-19) [src: raw/meetings/2026_08_19.md].
- **Navigation up the tree.** In 2026-11-11 a breadcrumb showing only the parent container was proposed so mobile users can go back up "the tree" [src: raw/meetings/2026_11_11.md].
- **Whether the tree is released.** The 2026-11 blog does not mention a tree; it only describes the viewing area on the right [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. Whether the final new interface has a left tree is not documented.

## History

- 2026-08-19: intermediate design kept; tree-left design deferred [src: raw/meetings/2026_08_19.md].
- 2026-11-11: mobile breadcrumb discussion [src: raw/meetings/2026_11_11.md].

## Related

[File explorer](file-explorer.md), [Storage menu item](storage-menu-item.md), [Container](container.md), [Pane selection](pane-selection.md).
