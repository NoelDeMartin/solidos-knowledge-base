---
type: concept
title: Sharing pane
description: The Sharing pane shows and changes who can access a folder or file; the 2026-11 meeting lists planned redesign items, while the legacy guide (old interface) documents the Sharing view and its groups.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/views/sharing/userguide.md
    id: legacy-sharing-view
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/docs/solid-panes/docs/VisualLanguage.html
    id: visual-language
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SharingPane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Sharing pane

## Definition
The legacy guide (old interface) describes a Sharing view that displays and updates the sharing permissions of a folder or data resource. [src: raw/user-guide-legacy/views/sharing/userguide.md] The 2026-11 meeting (new interface) lists change items for the Sharing pane but gives no description of the current pane. [src: raw/meetings/2026_11_25.md]

**Meeting, 2026-11 (new interface)** — items in the notes for a contributor’s Sharing pane work; whether each is done is not documented. [src: raw/meetings/2026_11_25.md]
- Defaults: “set default and folder and only content”, to be activated in staging as is; the default is folder and contents, and an advanced toggle adds a column of folder options. [src: raw/meetings/2026_11_25.md]
- Role names: Poster becomes Commenter, Submitter becomes Appender, and Owner Lock becomes Admin. [src: raw/meetings/2026_11_25.md]
- Layout: a longer search box with a border, a delete icon that adds Remove inside the combobox, and a General Access area with public / logged-in as a dropdown. [src: raw/meetings/2026_11_25.md]
- Other: a configurable PeopleSearch web component, a translation document, user documentation under solid-ui documentation, and a “Manage Access” item (only friends and contacts, public/private for add, “NO CATALOG”). [src: raw/meetings/2026_11_25.md]
- Open design item: ownership (a state can sometimes also be an owner) is to be put up for community discussion on different ACP levels. [src: raw/meetings/2026_11_25.md]

**solid-panes README (mixed interface)**
- The README lists "A Sharing pane to control the Access Control Lists for any object or folder" among the available panes. [src: raw/docs/solid-panes/README.md]
- The visual-language design document describes dragging a person, a group or both into the Sharing control to give access, and dragging them between roles until they have the right form of access. [src: raw/docs/solid-panes/docs/VisualLanguage.html]

**Legacy guide (old interface)** — the Sharing view
- It shows, for a folder or data resource, the groups Owners, Editors, Posters, Submitters and Viewers with their members and permissions. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- By default resources inherit the permissions of the parent folder; separate sharing is set with a dedicated button and reset with “Stop specific sharing for this folder/file”. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- Access can be given to users, groups, bots, authenticated agents, trusted applications or everyone, and entities are moved between groups by drag and drop. [src: raw/user-guide-legacy/views/sharing/userguide.md]

## Related concepts
Broader: [Pane](pane.md).
Related: [Access control](access-control.md), [Container](container.md).
Also known as: Manage Access (new interface); Sharing tool; Sharing view (old interface)

## Source map
- `raw/meetings/2026_11_25.md` — The meeting discusses the Sharing pane, Manage Access, folder-versus-contents defaults, and open design items. [src: raw/meetings/2026_11_25.md]
- `raw/user-guide-legacy/views/sharing/userguide.md` — The legacy guide describes sharing settings and permissions for folders and data resources. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- `raw/docs/solid-panes/README.md` — Lists the Sharing pane among the available panes. [src: raw/docs/solid-panes/README.md]
- `raw/docs/solid-panes/docs/VisualLanguage.html` — Describes drag and drop of people and groups into the Sharing control. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
