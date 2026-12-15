---
type: concept
title: Storage menu item
description: In the legacy guide (old interface), “Your storage” is a dropdown menu item that opens a folder view of the user’s own storage; the newer label is not documented.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#StorageMenuItem
x-solidos-status: legacy
x-solidos-scope:
  versions: "not documented by the source"
  interface: old
---
# Storage menu item

## Definition
In the legacy guide (old interface), **Your storage** is an item of the dropdown menu in the top-right corner (opened by clicking the profile photo). It brings the user to an overview of all resources within their Pod. [src: raw/user-guide-legacy/README.md]

- **Scope:** it always shows the storage of the user’s own WebID, so it is the personal storage, even after navigating to a different Pod. [src: raw/user-guide-legacy/README.md]
- **Use:** selecting it displays a folder view of the storage. [src: raw/user-guide-legacy/README.md]
- **Other storages:** a storage of another user can be added through a `space:storage` triple in the profile, or appears as a new dropdown option after logging in to that person’s Pod and authorizing access. [src: raw/user-guide-legacy/README.md]
- **New interface:** the label “Storage” for this item is not documented in the raw sources; the “Also known as” entry above comes from the taxonomy draft, not from a raw source.

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [File explorer](file-explorer.md), [Storage](storage.md).
Also known as: Storage (new interface); Your storage (old interface)

## Source map
- `raw/user-guide-legacy/README.md` — The guide names the dropdown item “Your storage” and says it opens a folder view of the user’s storage. [src: raw/user-guide-legacy/README.md]
