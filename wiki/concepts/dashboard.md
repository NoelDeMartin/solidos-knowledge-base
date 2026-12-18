---
type: concept
title: Dashboard
description: Start view of the databrowser that designers rank among their priorities; its design is not part of the NLnet grant.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/user-guide-legacy/views/addressbook/userguide.md
  - resource: ../../raw/meetings/2026_05_20.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_09_23.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Dashboard
---

# Dashboard

The start view of the databrowser that the designers rank among their priorities and that the team links with community use cases. Its design is not part of the NLnet grant [src: raw/meetings/2026_11_25.md].

## Names

Dashboard (prefLabel), "Dashboard pane", "dash board". "Your stuff" is the legacy guide name for the area with Private things and Public things panels (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md]. In 2026-05 a design used "My Dashboard"; a maintainer preferred "Your", "as historically used in SolidOS" [src: raw/meetings/2026_05_20.md].

## What the sources say

- Old interface: resources you mark private or public get links in the Private things and Public things panels under "Your stuff"; address book tools generate those links on the Dashboard (old interface, legacy guide) [src: raw/user-guide-legacy/README.md] [src: raw/user-guide-legacy/views/addressbook/userguide.md].
- In 2026-05 a maintainer clarified that the dashboard "currently mainly exposes" preferences, type indexes and public/private settings [src: raw/meetings/2026_05_20.md].
- It surfaces resources from the public and private type indexes of people and communities you follow (2026-09-23) [src: raw/meetings/2026_09_23.md].
- The file explorer header is never shown for the dashboard pane (registry names `home` and `dashboard`) (new interface, 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- Design roadmap on 2026-06-24: after the address book, the designer's next priority is the Dashboard, "the page where type index links are displayed" [src: raw/meetings/2026_06_24.md].
- Community use cases (schools, sports clubs sharing schedules through public indexes) were described on 2026-12-16, with the proposed "Pin" action; the team said the interface and dashboard need improvement before promotion [src: raw/meetings/2026_12_16.md].
- New interface look: not documented as finished.

## History

- 2021-11-12: mashlib v1.7.12 notes: the dashboard uses `pim:storage` to discover storages beyond the WebID's [src: raw/releases/mashlib.md].
- 2021-12-31: mashlib v1.7.16: "update rendered dashboard when using browse.html" [src: raw/releases/mashlib.md].
- 2026-09-29: mashlib v3.0.0 notes list "remove dashboard, navbar and header menu do not need it"; what exactly was removed is not stated [src: raw/releases/mashlib.md].

## Related

[Pane](pane.md), [Type index](type-index.md), [Social pane](social-pane.md), [Preference pane](preference-pane.md), [Navigation](navigation.md), [Pin](pin.md)
