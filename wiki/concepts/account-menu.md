---
type: concept
title: Account menu
description: Menu of the logged-in user in the page chrome, described together with the navbar in the solid-panes navigation design.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_06_10.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#AccountMenu
---

# Account menu

Menu of the logged-in user in the page chrome, described together with the navbar in the solid-panes navigation design [src: raw/docs/solid-panes/docs/navigation-design.md]. The sources say little beyond how it behaves in navigation.

## Names

Account menu (prefLabel), `account-menu`, "user menu". Other names in the sources: "header menu" and "top-right dropdown" (new interface) [src: raw/docs/solid-panes/README.md] [src: raw/meetings/2026_06_24.md]. In the legacy guide it is the dropdown opened by clicking the profile image, with Show your profile, Preferences, Edit your profile, Your storage and Log out (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md].

## What the sources say (new interface)

- Choosing an item does not change the page URL; the history entry records that the account menu opened the view (`viaAccountMenu`) [src: raw/docs/solid-panes/docs/navigation-design.md].
- It hides the navbar before the pane is resolved and does nothing when nobody is logged in [src: raw/docs/solid-panes/docs/navigation-design.md].
- Opening the logged-in user's storage from the header menu hides the profile heading even when the URL points to someone else's profile; account-menu views also hide the compact heading [src: raw/docs/solid-panes/README.md]. For account-menu views the file explorer header shows only when the URL is inside the viewer's own pod [src: raw/docs/solid-panes/docs/navigation-design.md].
- The 2026-06-24 design moved navigation into a top-right dropdown; "Sharing" and "Chat" were removed from it, and "Favorites" and "Recent" are not implemented [src: raw/meetings/2026_06_24.md].
- The user menu is part of the design system's account components (2026-06-10) [src: raw/meetings/2026_06_10.md].

## Related

[Navigation](navigation.md), [Navbar](navbar.md), [Profile heading](profile-heading.md), [Storage menu item](storage-menu-item.md)
