---
type: concept
title: Three-dot menu
description: Explorer menu where the meeting notes plan to place delete and, later, the setting of public and private indexes.
sources:
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_08_12.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_09.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileActionsMenu
---

# Three-dot menu

The vertical-ellipsis ("three dots") menu on a resource or container in the new file explorer; it holds resource-level actions [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. The slug `file-actions-menu` is the concept id FileActionsMenu.

## Names

Preferred label "Three-dot menu"; alternative label "3 dot menu". Sources also say "three dots menu", "overflow menu", "resource menu" [src: raw/meetings/2026_06_10.md] [src: raw/meetings/2026_08_19.md]. New interface only; the old interface has no such menu (the legacy guide has per-view icons) (not documented).

## What the sources say

- **Existing actions first.** On 2026-06-10 the team agreed that the initial menu holds only features SolidOS already has; "Rename" and "Move" were scrapped (renaming changes the URL and breaks RDF links); "Make Public", "Make Private" and "Favorites" were removed in favour of the sharing pane; "Delete" is universal [src: raw/meetings/2026_06_10.md].
- **Placement.** On 2026-07-29 the menu had no obvious spot in the file explorer design, and file-level actions were to move from the Source Pane to the file explorer [src: raw/meetings/2026_07_29.md]. By 2026-08-12 containers had only the three-dot button, with sharing moved inside it [src: raw/meetings/2026_08_12.md].
- **Content at the 2026-08-19 intermediate release.** The menu on each item only held "About"; "copy link" was wanted later [src: raw/meetings/2026_08_19.md].
- **Delete.** Moved into the menu (see [Delete](delete.md)) [src: raw/meetings/2026_12_09.md] [src: raw/meetings/2026_12_16.md].
- **Pin.** A "Pin" action with a modal was decided on 2026-12-16 (see [Pin](pin.md)) [src: raw/meetings/2026_12_16.md].
- **Loading cost.** Opening the menu was proposed as the moment to load metadata and pane types for a card [src: raw/meetings/2026_11_04.md].
- **Mobile.** The grant blog lists "3 dot menu" and "3 dot menu with mobile awareness" as completed and says not all features were implemented, with delete and make public/private still to be discussed (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## History

- 2026-06-03: the inventory of current actions (human and machine-readable views, sharing, source, delete) and concerns about menu options that conflict with Solid [src: raw/meetings/2026_06_03.md].
- 2026-06-10: scope of first menu decided (see above).
- 2026-11-25: notes list delete moving out of "internal" into the menu, and public/private indexes "can be last" [src: raw/meetings/2026_11_25.md].
- 2026-12-09: delete decision [src: raw/meetings/2026_12_09.md].
- 2026-12-16: delete reported added to the menu; Pin decided [src: raw/meetings/2026_12_16.md].

## Related

[File explorer](file-explorer.md), [Delete](delete.md), [Pin](pin.md), [Manage access](manage-access.md), [Type index](type-index.md), [Source pane](source-pane.md).
