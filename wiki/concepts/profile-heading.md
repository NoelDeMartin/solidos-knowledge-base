---
type: concept
title: Profile heading
description: Heading area of the page that shows the profile of what is currently displayed, full or compact depending on context.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/docs/profile-pane/README.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_07_22.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_10_14.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ProfileHeading
---

# Profile heading

Heading area of the page that shows the profile of what is currently displayed. It decides, with the pane, navbar and file explorer header, what the page shows [src: raw/docs/solid-panes/docs/navigation-design.md]. All statements below are for the new interface.

## Names

Profile heading (prefLabel), `profile-heading`, "profile header" (taxonomy). The component is `solid-panes-profile-heading` [src: raw/docs/solid-panes/README.md]. The 2026-08-19 meeting calls it the "profile header card" [src: raw/meetings/2026_08_19.md].

## What the sources say

- It is a web component in solid-panes, a common heading for the profile pane, social pane and storage, which adapts to context (2026-10-14) [src: raw/meetings/2026_10_14.md].
- Full on the profile pane, compact on friends and on other panes (photo, name, job title). On other panes it shows the pod owner, unless the owner is the viewer, the view came from the account menu, or the owner is unknown [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md].
- Owner editing is exclusive to the profile pane. A logged-in visitor on someone else's profile sees "Add as friend" and, for existing friends, a disabled "Already a friend" button [src: raw/docs/solid-panes/README.md].
- Pages call `initializeProfileHeading(getPageUrl)`; `refreshProfileHeading(true)` after changing the target. Transitions last 300 ms and are disabled for reduced motion [src: raw/docs/solid-panes/README.md].
- The heading reads the owner from the pod context, so it does not depend on the navbar existing. It does not watch the DOM; a change without a `GotoSubject` call, login/logout or profile save is missed [src: raw/docs/solid-panes/docs/navigation-design.md].
- Reloading a WebID URL shows the profile; on a container or resource URL the page shows the resource with the navbar visible and nothing selected [src: raw/docs/solid-panes/README.md].
- After a heading save, `profile-heading-saved` is dispatched; profile-pane re-renders sections such as More contacts [src: raw/docs/profile-pane/README.md].

## History

- 2026-06-24: design decision for two heading states, full on the Profile tab and compact on Storage and Friends [src: raw/meetings/2026_06_24.md].
- 2026-07-22: the heading area needs a transition to a smaller size; the research on animation was open [src: raw/meetings/2026_07_22.md].
- 2026-08-19: a release without the profile header card was acceptable because the information stays on the profile page [src: raw/meetings/2026_08_19.md].
- 2026-10-14: demonstrated on staging: shrinks on Friends, disappears on one's own Storage; a maintainer questioned the last point and the team agreed to revisit it if testing finds it unintuitive [src: raw/meetings/2026_10_14.md].

## Related

[Profile pane](profile-pane.md), [Navbar](navbar.md), [Account menu](account-menu.md), [Navigation](navigation.md), [Social pane](social-pane.md), [Navigation design](../analyses/navigation-design.md)
