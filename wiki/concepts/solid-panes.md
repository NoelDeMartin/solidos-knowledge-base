---
type: concept
title: solid-panes
description: Repository and package that loads the standard panes into the pane registry and holds the navigation, navbar and layout code.
sources:
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/pane-registry/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/meetings/2026_07_01.md
  - resource: ../../raw/meetings/2026_10_14.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidPanes
---

# solid-panes

"A set of core solid-compatible applets based on solid-ui", called panes, one of the five repositories of the [SolidOS stack](solidos-stack.md) [src: raw/docs/solid-panes/README.md].

## Names

Preferred label "solid-panes"; alternative labels "SolidPanes", "Solid panes" [src: raw/meetings/2026_07_01.md].

## What the sources say

- **Pane system.** A pane displays a data object of a certain class using part of the window. The pane system can be asked to pick the appropriate pane by calling each potential pane with the object; typically the most specific pane wins [src: raw/docs/solid-panes/README.md]. See [Pane selection](pane-selection.md).
- **Registration.** In the normal setup one place in solid-panes (`registerPanes.js`) loads all standard panes into the [pane registry](pane-registry.md); panes can be added as npm dependencies (meeting-pane, issue-pane and chat-pane are imported there) or under `src/` [src: raw/docs/pane-registry/README.md] [src: raw/docs/solid-panes/README.md].
- **Navigation and chrome.** The navigation design document describes the controller, navbar, profile heading, account menu and file explorer header rules as implemented in `solid-panes` (new interface) [src: raw/docs/solid-panes/docs/navigation-design.md]. See [Navigation](navigation.md).
- **Profile heading and friends list.** The README documents the `solid-panes-profile-heading` component and drag-and-drop adding of friends [src: raw/docs/solid-panes/README.md].
- **Goals.** One npm module per pane; signed panes advertised in Turtle and loaded automatically; saved user preferences for which panes handle which data types [src: raw/docs/solid-panes/README.md].
- **In mashlib.** mashlib compiles solid-panes (with solid-logic, pane-registry and solid-ui) and exposes it through the `panes` window variable [src: raw/docs/mashlib/README.md].
- **Development.** `npm start` opens a sandbox at port 5173 [src: raw/docs/solid-panes/README.md].
- **mashlib dependency.** mashlib pins solid-panes to an exact version, so the two release together [src: raw/docs/solid-panes/docs/navigation-design.md]. mashlib v3.1.1 "depend on solid-panes 5.1.1" [src: raw/releases/mashlib.md].
- **Header.** The 2026-07-01 meeting placed the new header work in solid-panes rather than solid-ui [src: raw/meetings/2026_07_01.md].

## History

- 2026-07-01: solid-panes migrating to Vite [src: raw/meetings/2026_07_01.md].
- 2026-10-14: a large refactoring of navigation in solid-panes into a controller was committed [src: raw/meetings/2026_10_14.md].
- 2026-09-29: mashlib v3.0.0 is published [src: raw/releases/mashlib.md]; the blog post on milestones 3.n and 3.o (file last modified 2026-10-02) lists solid-panes v5.0.0 among the releases [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## Related

[SolidOS stack](solidos-stack.md), [Pane](pane.md), [Pane registry](pane-registry.md), [Navigation](navigation.md), [Navbar](navbar.md), [solid-ui](solid-ui.md), [Mashlib](mashlib.md), [navigation design](../analyses/navigation-design.md).
