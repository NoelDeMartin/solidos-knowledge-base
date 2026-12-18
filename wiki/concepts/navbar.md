---
type: concept
title: Navbar
description: Navigation bar at the top of the page that the team wants to become a standalone web component.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_07_22.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_10_14.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Navbar
---

# Navbar

Navigation bar at the top of the page. The team wants it to become a standalone web component so the heading can transition between sizes [src: raw/meetings/2026_07_22.md]. The standalone component is a plan; the sources do not show it delivered. All statements are for the new interface.

## Names

Navbar (prefLabel), "nav bar", "navigation bar". Items named in the sources: Profile, Storage, Friends [src: raw/meetings/2026_07_22.md]. In the solid-panes implementation "Storage" is the navbar's pane item for the [Storage menu item](storage-menu-item.md).

## What the sources say

- Built from the pod the page is in; Profile and Friends are only offered when the pod owner is known. When navigation lands in another pod the items are rebuilt; within a pod navigation events update the selection [src: raw/docs/solid-panes/docs/navigation-design.md].
- On a container or resource URL nothing is selected; on a WebID, Profile is. A choice displays for the URL the page has at that moment [src: raw/docs/solid-panes/docs/navigation-design.md].
- Hidden for the logged-in viewer's own profile (WebID or its document) and URLs inside any of their storages, and hidden by the account menu. Shown for other URLs, including when logged out [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md].
- The navbar is inserted at the top of the page after the heading mount point exists; `placeProfileHeading()` keeps the heading above it [src: raw/docs/solid-panes/docs/navigation-design.md].
- 2026-07-29 demo: context-aware (own profile shows "Home" and the Pod name; someone else's shows their WebID and a "Go back to your Pod" button), plus a help icon and a Source toggle [src: raw/meetings/2026_07_29.md].
- mashlib v3.0.0 notes list "remove dashboard, navbar and header menu do not need it" (2026-09-29); what was removed is not stated [src: raw/releases/mashlib.md].

## History

- 2026-06-24: decision that the tab bar shows both on one's own profile and on others [src: raw/meetings/2026_06_24.md].
- 2026-07-22: decision that the navbar should be a standalone web component for transitions; short-term option is to copy it into the profile, storage and friends components; long-term a global component in solid-panes (a placement in solid-ui was also discussed) [src: raw/meetings/2026_07_22.md].
- 2026-10-14: demo: navbar menu appears on someone else's profile, not on one's own, where there is a dropdown instead [src: raw/meetings/2026_10_14.md].

## Conflicts

- Own profile: the 2026-06-24 decision shows the nav bar on both own and others' profiles (new interface, 2026-06-24) [src: raw/meetings/2026_06_24.md]. The 2026-10-14 demo and the navigation design (2026-11-15) hide it on one's own profile (new interface) [src: raw/meetings/2026_10_14.md] [src: raw/docs/solid-panes/docs/navigation-design.md]. The later sources describe the implementation; whether the earlier decision was formally reversed is not documented.

## Related

[Navigation](navigation.md), [Account menu](account-menu.md), [Profile heading](profile-heading.md), [Storage menu item](storage-menu-item.md), [Web components](web-components.md), [Navigation design](../analyses/navigation-design.md)
