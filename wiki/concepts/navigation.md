---
type: concept
title: Navigation
description: The parts of the page that let a user move around SolidOS and decide what it shows when a URL is opened or the page is reloaded.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_05_20.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/releases/mashlib.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Navigation
---

# Navigation

The parts of the page that let a user move around SolidOS and decide what it shows when a URL is opened or the page is reloaded: the [navbar](navbar.md) and the [account menu](account-menu.md) [src: raw/docs/solid-panes/docs/navigation-design.md].

## Names

Navigation (prefLabel), "Page chrome", "Navigation design". The solid-panes document is titled "Navigation in the databrowser" [src: raw/docs/solid-panes/docs/navigation-design.md]. Old interface: the legacy guide's Navigation section means moving through a folder tree under the Folder view (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md].

## What the sources say

All of this is the new interface (solid-panes navigation design, commit date 2026-11-15) unless marked.

- What is shown depends on the page URL, the pane last opened and whether the account menu or navbar opened it, who is logged in and whose pod the URL is in [src: raw/docs/solid-panes/docs/navigation-design.md].
- The URL is never changed by the account menu or the navbar; they display something else while the URL keeps pointing at what the user opened [src: raw/docs/solid-panes/docs/navigation-design.md].
- Reload, Enter and back/forward show what the URL is: a WebID (ending `#me`) shows the profile pane; any other URL shows the resource or container [src: raw/docs/solid-panes/docs/navigation-design.md].
- All changes end in `GotoSubject`; a navigation controller applies the follow-up effects on navbar and heading; non-controller callers are announced through the `solid-panes:navigated` event [src: raw/docs/solid-panes/docs/navigation-design.md].
- Storage is an explicit browser view, not a resource's default pane [src: raw/docs/solid-panes/docs/navigation-design.md].
- Browser support: the Navigation API is used and feature-detected; Safari before 26.2 and Firefox before 147 fall back to `popstate`, so Enter on the current URL is not handled there [src: raw/docs/solid-panes/docs/navigation-design.md].
- Known limits include heuristic pod discovery and that automated tests do not cover a real browser [src: raw/docs/solid-panes/docs/navigation-design.md].

## History

- 2026-05-20: feedback on a design where a menu row (Profile, Storage, Friends) sits under the person's card to show whose profile is viewed [src: raw/meetings/2026_05_20.md].
- 2026-06-24: the left-side menu goes away; navigation moves to a top-right dropdown and a tab bar under the profile heading [src: raw/meetings/2026_06_24.md].
- 2026-09-29: mashlib v3.0.0 notes list "New layout" [src: raw/releases/mashlib.md].
- 2026-10-14: navigation in solid-panes refactored into a controller [src: raw/meetings/2026_10_14.md]; mashlib v3.1.0 (2026-11-16) lists "refactored solid-pane navigation" [src: raw/releases/mashlib.md].

## Related

[Navbar](navbar.md), [Account menu](account-menu.md), [Profile heading](profile-heading.md), [File explorer](file-explorer.md), [solid-panes](solid-panes.md), [Navigation design](../analyses/navigation-design.md)
