---
type: concept
title: Manage access
description: The interface to change the access of a Solid resource or container.
sources:
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/user-guide-legacy/views/sharing/userguide.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_08_26.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_12_02.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ManageAccess
---

# Manage access

The interface to change the access of a Solid resource or container [src: raw/docs/solid-panes/README.md].

## Names

Manage access (prefLabel, new name since 2026-08-26, "managed access" in meetings). "Sharing" (Sharing pane, Sharing view) is the old name (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/views/sharing/userguide.md]. On 2026-08-26 a contributor had already renamed all instances from "sharing" to "manage access" [src: raw/meetings/2026_08_26.md]. Bare "sharing" is a generic word; this page applies only to the pane or dialog.

## What the sources say

- Old interface: the Sharing view shows groups Owners, Editors, Posters, Submitters and Viewers; resources inherit the folder's permissions unless set separately; entities can be users, groups, bots, everyone, authenticated agents or trusted applications and are added, dragged between groups or removed (old interface, legacy guide) [src: raw/user-guide-legacy/views/sharing/userguide.md].
- The sharing pane exists because editing raw ACL files is dangerous; it is a simplified helper that does not cover all cases (2026-06-03) [src: raw/meetings/2026_06_03.md].
- New interface: the sharing pane was reworked into a standalone dialog; the general view and "people with access" are done, and the design for folder-only and contents-only permissions was still open (new interface, 2026-11 blog) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- New interface, 2026-12-02: the managed access interface covers what the old sharing tool did, including adding owners; access options discussed are owner, admin, editor, viewer, commenter, no access; SolidOS sharing is a simplification of the ACL primitives read, write, append and control [src: raw/meetings/2026_12_02.md].
- Renames discussed on 2026-11-25: Poster to Commenter, Submitter to Appender, Owner Lock to Admin [src: raw/meetings/2026_11_25.md].

## History

- 2026-10-14: the new sharing pane (Manage Access dialogue) works; the team decided to merge it to staging for testing [src: raw/meetings/2026_10_14.md].
- 2026-11-04: the new managed access view was not released in 3.1.0 because interface and behaviour decisions remained; the old sharing pane was put back in staging [src: raw/meetings/2026_11_04.md].
- 2026-12-02: design discussion of the interface; release scope for general access limited to folder-and-contents, advanced options deferred [src: raw/meetings/2026_12_02.md].

## Conflicts

- Released interface: as of 2026-11-04 the released interface is the old sharing pane (old interface); the new manage access dialog is in development (new interface, 2026-12-02). Both are valid for their interface. The 2026-11-25 renames are listed in meeting notes only; whether they were implemented is not documented [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Access control](access-control.md), [Chat pane](chat-pane.md), [File explorer](file-explorer.md), [Web components](web-components.md)
