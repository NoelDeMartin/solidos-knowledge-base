---
type: concept
title: Storage menu item
description: Menu item that renders the file explorer when clicked; called "Your storage" in the old interface.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_10_14.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#StorageMenuItem
---

# Storage menu item

The menu entry the user clicks to open a Pod's storage; it renders the [file explorer](file-explorer.md). The word "Storage" is also used for where data is kept (see [Pod](pod.md)); this page covers only the menu entry or screen.

## Names

- **New interface:** "Storage" (navbar item and account menu entry) [src: raw/docs/solid-panes/docs/navigation-design.md].
- **Old interface:** "Your storage" (legacy guide) [src: raw/user-guide-legacy/README.md].

## What the sources say

### Old interface

- "Your storage" in the dropdown menu (top-right, profile photo) shows an overview of the resources in the Pod of the user's WebID, even when browsing another Pod; it displays a folder view. To see another user's storage, add `space:storage` triples to the profile, or visit that Pod and log in (old interface, legacy guide, commit 2022-11-19) [src: raw/user-guide-legacy/README.md].

### New interface

- **Explicit view.** Storage is an explicit browser view, not a resource's default pane; its pane item renders the storage root so the storage header, sidebar and listing stay visible; choosing Storage on a container or resource URL opens that item inside the whole storage (new interface, solid-panes commit 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md].
- **Navbar.** Built from the pod the page is in; shown when viewing other pods, hidden for the viewer's own profile and URLs inside their storages [src: raw/docs/solid-panes/docs/navigation-design.md].
- **Several storages.** On 2026-08-19 a WebID with several `pim:storage` values gives one menu item per storage; authorisation is not granted automatically, so the feature is partial [src: raw/meetings/2026_08_19.md].
- **Heading.** In 2026-06-24 the heading is compact on Storage, and navigating directly to Storage shows no heading or navbar; on 2026-10-14 the heading disappears on one's own storage [src: raw/meetings/2026_06_24.md] [src: raw/meetings/2026_10_14.md].
- **Release.** mashlib v3.1.0 (2026-11-16) lists "Display storage from new design" [src: raw/releases/mashlib.md].
- **File explorer.** The ideal design is a File Explorer pane shown on clicking the storage menu item (2026-08-19) [src: raw/meetings/2026_08_19.md].

## History

- 2026-06-24: storage tab behaviour decided for the new navbar [src: raw/meetings/2026_06_24.md].
- 2026-08-19: multiple storages [src: raw/meetings/2026_08_19.md].
- 2026-10-14: heading behaviour demonstrated [src: raw/meetings/2026_10_14.md].

## Related

[File explorer](file-explorer.md), [Navbar](navbar.md), [Pod](pod.md), [Profile heading](profile-heading.md), [Navigation](navigation.md), [navigation design](../analyses/navigation-design.md).
