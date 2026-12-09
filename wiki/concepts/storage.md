---
type: concept
title: Storage
description: In the legacy guide (old interface), “your storage” is the personal storage of a user’s WebID, an overview of all resources in their Pod.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Storage
x-solidos-status: legacy
x-solidos-scope:
  versions: "not documented by the source"
  interface: old
---
# Storage

## Definition
The legacy guide (old interface) says the “Your storage” menu item gives an overview of all the resources within your Pod, and that it always shows the storage of your WebID, i.e. your personal storage, even when you have navigated to a different Pod. [src: raw/user-guide-legacy/README.md]

- **Link to the profile:** a storage is connected to the WebID profile with a triple such as `:me space:storage </> .`; more `space:storage` triples can be added to the profile to show further storages, whose full predicate URI is `<http://www.w3.org/ns/pim/space#storage>`. [src: raw/user-guide-legacy/README.md]
- **Visibility:** only resources readable with the user’s WebID are shown. [src: raw/user-guide-legacy/README.md]
- **Second option:** after navigating to another person’s Pod and logging in, the user is asked to authorize that Pod to access their Pod; if authorized, the other store appears as a new option in the dropdown header menu. [src: raw/user-guide-legacy/README.md]

The 2026-11 meeting and the source-pane README do not describe storage; any new-interface meaning is not documented.

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Pod](pod.md), [File explorer](file-explorer.md), [Storage menu item](storage-menu-item.md).
Narrower: [Container](container.md), [Resource](resource.md).
Also known as: Pod storage

## Source map
- `raw/user-guide-legacy/README.md` — The guide describes “Your storage” as an overview of resources within a Pod. [src: raw/user-guide-legacy/README.md]
