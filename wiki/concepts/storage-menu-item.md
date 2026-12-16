---
type: concept
title: Storage menu item
description: The Storage menu item is the item that opens the user's own storage; it is called “Your storage” in the legacy guide (old interface) and “Storage” in the new interface, where it replaces the old item (maintainer statement, not yet in a raw source).
sources:
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/meetings/2026_04_22.md
    id: 2026-04-22
  - resource: ../../raw/meetings/2026_05_20.md
    id: 2026-05-20
  - resource: ../../raw/meetings/2026_06_24.md
    id: 2026-06-24
  - resource: ../../raw/meetings/2026_08_19.md
    id: 2026-08-19
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#StorageMenuItem
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# Storage menu item

## Definition
**New interface:** in the 2026 design discussions the item is labelled **Storage**: a "Storage" tab under the profile heading (2026-06-24) and a storage menu item that opens a separate file explorer pane (2026-08-19); an earlier design draft had called it "All Files" (2026-04-22). [src: raw/meetings/2026_06_24.md] [src: raw/meetings/2026_08_19.md] [src: raw/meetings/2026_04_22.md] That it replaces the old “Your storage” item everywhere is a maintainer statement of 2026-12-16 that no raw file says yet (TODO: unsourced). The solid-panes docs also describe a Storage item in the navbar that opens the whole storage, and a header menu from which the logged-in user's own storage can be opened. See [Storage](storage.md). [src: raw/docs/solid-panes/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]

**Old interface (legacy guide):** **Your storage** is an item of the dropdown menu in the top-right corner (opened by clicking the profile photo). It brings the user to an overview of all resources within their Pod. [src: raw/user-guide-legacy/README.md]

- **Scope (old interface):** it always shows the storage of the user’s own WebID, so it is the personal storage, even after navigating to a different Pod. [src: raw/user-guide-legacy/README.md]
- **Use (old interface):** selecting it displays a folder view of the storage. [src: raw/user-guide-legacy/README.md]
- **Other storages (old interface):** a storage of another user can be added through a `space:storage` triple in the profile, or appears as a new dropdown option after logging in to that person’s Pod and authorizing access. [src: raw/user-guide-legacy/README.md]
- **Storage view (solid-panes docs):** choosing Storage renders the storage root so the storage header, sidebar and listing stay visible; selecting resources inside Storage replaces only its content area. [src: raw/docs/solid-panes/docs/navigation-design.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2026-04-22:** the left menu of the new design listed Profile, Friends, Storage, Stuff and Preferences and showed the logged-in user regardless of the URL. [src: raw/meetings/2026_04_22.md]
- **2026-05-20:** no UX decision was reached on viewed profile versus logged-in user; ideas were a single "Your Profile" entry, account controls under the avatar and a hidden mobile sidebar. [src: raw/meetings/2026_05_20.md]
- **2026-06-24:** a "Storage" tab sits in the tab bar under the profile heading. [src: raw/meetings/2026_06_24.md]
- **2026-08-19:** the target design opens a separate "File Explorer" pane when the storage menu item is clicked. [src: raw/meetings/2026_08_19.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [File explorer](file-explorer.md), [Storage](storage.md).
Also known as: Storage (new interface); Your storage (old interface)

## Source map
- `raw/user-guide-legacy/README.md` — The guide names the dropdown item “Your storage” and says it opens a folder view of the user’s storage. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/README.md` and `raw/docs/solid-panes/docs/navigation-design.md` — Describe a Storage navbar item and opening storage from the header menu. [src: raw/docs/solid-panes/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]
