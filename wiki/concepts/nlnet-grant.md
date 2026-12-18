---
type: concept
title: NLnet grant
description: Grant that funds the 2025 and 2026 SolidOS work (layout, file explorer, RDF forms); the current grant runs to the end of March and the follow-up was not awarded.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/project-pod/solidosUI.html
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/blog/2026/NLnetGrantMilestone1c.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2026_04_16.md
  - resource: ../../raw/meetings/2026_05_13.md
  - resource: ../../raw/meetings/2026_08_05.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_09_23.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#NLnetGrant
---

# NLnet grant

The grant from NLnet that funds the refactoring of the SolidOS UI [src: raw/docs/solidos/README.md]. The project page says SolidOS received it in September 2025 to improve UI and UX [src: raw/docs/project-pod/solidosUI.html]. The 2025-09 blog says September 2025 "marks the official start" [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].

## Names

Preferred label "NLnet grant"; alternative labels "NLnet", "NLnet milestones", "NLnet-grant". Milestones are numbered (1.a, 1.b, 1.c, 2.d, 2.e, 2.j, 2.k, 3.m to 3.p). Meetings write "NLNet".

## What the sources say

- **Milestones.** 1.a backend update (Node 20, dependencies, authentication library), 1.b code modernisation, 1.c consolidate RDF forms, 2.d CSS requirements and profile-pane accessibility, 2.e and 2.j profile editor and address book, 2.k profile pane, 3.m and 3.p design system and Storybook, 3.n and 3.o components in panes and theme system, then the mashlib layout and file explorer [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html] [src: raw/blog/2025/Milestone1b.html] [src: raw/blog/2026/NLnetGrantMilestone1c.html] [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html] [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. See [NLnet grant milestones](../analyses/nlnet-grant-milestones.md).
- **Scope changes.** The 2026-10 blog says the project plan was restructured and the meeting, issue, chat and address book panes were dropped from scope to focus on the file explorer [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. Meetings: the issue pane was taken out on 2026-04-16 [src: raw/meetings/2026_04_16.md]; chat pane, meeting pane and issue tracker removed on 2026-07-29, with about 6K left for the file explorer [src: raw/meetings/2026_07_29.md].
- **Not covered by the grant.** Social pane, dashboard and preference pane designs (2026-11-04) [src: raw/meetings/2026_11_04.md]; the docx pane idea (2026-11-25) [src: raw/meetings/2026_11_25.md].
- **AI use.** File explorer work under the grant has restrictions on AI-generated code (2026-08-05) [src: raw/meetings/2026_08_05.md]; on 2026-12-16 it was decided that grant technical documentation and the file explorer work be done manually [src: raw/meetings/2026_12_16.md].

## History (end date and follow-up grant, checked against the sources)

- 2026-05-13: the project passed the first threshold for a follow-up grant [src: raw/meetings/2026_05_13.md].
- 2026-07-29: NLnet extended the grant: delivery moved from end of August to end of the year, same goals and budget [src: raw/meetings/2026_07_29.md].
- 2026-09-23: the follow-up hinged on finishing more than half of the current project; NLnet would review proposals in early November [src: raw/meetings/2026_09_23.md].
- 2026-10-14: goal to show significant progress before the early-November review [src: raw/meetings/2026_10_14.md].
- 2026-11-25: the grant is described as almost three months late with a 5 to 6 month extension, half used, and about a third of the money still to be earned [src: raw/meetings/2026_11_25.md].
- 2026-12-16: "The NLnet follow-up grant was not awarded. The current grant runs through the end of March" [src: raw/meetings/2026_12_16.md]. The year is not stated; March 2027 is the reading from the meeting date (inference). This supports the taxonomy definition.

## Conflicts

- End date: the 2026-07-29 note says the deadline moved to the end of the year (2026); the 2026-12-16 note says the grant runs through the end of March. A further extension is not documented in the sources; the later meeting takes precedence for the current end date. Scope: all interfaces (project-level, not interface-specific).

## Related

[NLnet grant milestones](../analyses/nlnet-grant-milestones.md), [Design system](design-system.md), [RDF forms](rdf-forms.md), [File explorer](file-explorer.md), [Web Components](web-components.md), [Dynamic panes](dynamic-panes.md), [project vision](../analyses/project-vision.md).
