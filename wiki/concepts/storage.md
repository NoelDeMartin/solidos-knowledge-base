---
type: concept
title: Storage
description: Storage is the user's personal storage in their Pod; the legacy guide (old interface) calls the overview "Your storage", and the solid-panes docs describe "Storage" as an explicit view in the navbar.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/meetings/2025_03_19.md
    id: 2025-03-19
  - resource: ../../raw/meetings/2026_04_22.md
    id: 2026-04-22
  - resource: ../../raw/meetings/2026_05_20.md
    id: 2026-05-20
  - resource: ../../raw/meetings/2026_06_24.md
    id: 2026-06-24
  - resource: ../../raw/meetings/2026_08_19.md
    id: 2026-08-19
  - resource: ../../raw/meetings/2026_10_14.md
    id: 2026-10-14
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Storage
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# Storage

## Definition
The legacy guide (old interface) says the “Your storage” menu item gives an overview of all the resources within your Pod, and that it always shows the storage of your WebID, i.e. your personal storage, even when you have navigated to a different Pod. [src: raw/user-guide-legacy/README.md]

- **solid-panes docs (mixed interface):** "Storage is an explicit browser view, not a resource's default pane": its pane item renders the storage root so the storage header, sidebar and listing remain visible even if the root has an index document, and selecting resources inside Storage replaces only its content area. [src: raw/docs/solid-panes/docs/navigation-design.md]
- **solid-panes docs (mixed interface):** choosing Storage in the navbar on a container or resource URL replaces that view with the whole storage and opens the container or resource from the URL inside it; opening the logged-in user's storage from the header menu hides the profile heading. See [Navigation in solid-panes](../analyses/navigation.md). [src: raw/docs/solid-panes/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Storage discovery (solid-panes docs):** the pod context loads a pod's storages cached per pod (origin and first path segment) and the viewer's storages per viewer; pods without a `pim:Storage` triple in the profile cannot be recognised as the viewer's pod. [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Legacy guide (old interface), link to the profile:** a storage is connected to the WebID profile with a triple such as `:me space:storage </> .`; more `space:storage` triples can be added to the profile to show further storages, whose full predicate URI is `<http://www.w3.org/ns/pim/space#storage>`. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface), visibility:** only resources readable with the user’s WebID are shown. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface), second option:** after navigating to another person’s Pod and logging in, the user is asked to authorize that Pod to access their Pod; if authorized, the other store appears as a new option in the dropdown header menu. [src: raw/user-guide-legacy/README.md]

The 2026-11 meeting and the source-pane README do not describe storage. A maintainer states that the new-interface Storage menu item replaces the old “Your storage” item everywhere; no raw file says this yet (TODO: unsourced). See [Storage menu item](storage-menu-item.md).

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2026-04-22, 2026-05-20:** in the new design "Storage" was renamed "All Files" (2026-04-22) and on 2026-05-20 "All files" is used for storage while "Dashboard" mainly exposes preferences, type indexes and public/private settings. [src: raw/meetings/2026_04_22.md] [src: raw/meetings/2026_05_20.md]
- **2026-06-24:** opening Storage directly shows the plain view with no heading and no tab bar; a "Storage" tab sits in the tab bar under the profile heading. [src: raw/meetings/2026_06_24.md]
- **2026-08-19:** a WebID with several `pim:storage` triples gets one menu item per storage; in the new menu your own profile shows your storage(s) and another profile shows theirs. [src: raw/meetings/2026_08_19.md]
- **2026-10-14:** the profile heading is hidden when viewing your own Storage. [src: raw/meetings/2026_10_14.md]
- **2025-03-19:** a missing `space:Storage` header after the NSS to CSS migration was being fixed. [src: raw/meetings/2025_03_19.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Pod](pod.md), [File explorer](file-explorer.md), [Storage menu item](storage-menu-item.md).
Narrower: [Container](container.md), [Resource](resource.md).
Also known as: Pod storage

## Source map
- `raw/user-guide-legacy/README.md` — The guide describes “Your storage” as an overview of resources within a Pod. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/docs/navigation-design.md` — Describes Storage as an explicit view and how storages are discovered. [src: raw/docs/solid-panes/docs/navigation-design.md]
- `raw/docs/solid-panes/README.md` — Describes choosing Storage in the navbar. [src: raw/docs/solid-panes/README.md]
