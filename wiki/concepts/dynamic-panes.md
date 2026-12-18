---
type: concept
title: Dynamic panes
description: Idea that panes are loaded dynamically by user preference instead of being bundled; the current pane registry is judged sufficient for now.
sources:
  - resource: ../../raw/docs/pane-registry/README.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/meetings/2026_06_26.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#DynamicPanes
---

# Dynamic panes

The idea that panes are loaded at run time, according to user configuration, instead of being bundled in mashlib. A prototype exists; it is not part of a release.

## Names

Preferred label "Dynamic panes"; alternative labels "dynamically loaded panes", "Dynamic pane loading", "Plug-and-play panes", "dynamic-panes". The 2026-06-26 meeting says "plug-and-play panes" [src: raw/meetings/2026_06_26.md].

## What the sources say

- **Registry hope.** The pane registry holds panes "whether statically or dynamically loaded"; developers can insert their own panes, "and so we hope we will end up with panes dynamically loaded according to user configuration preferences" [src: raw/docs/pane-registry/README.md]. A goal in solid-panes: signed panes advertised in Turtle and loaded automatically [src: raw/docs/solid-panes/README.md].
- **Plugin architecture.** The 2025-11 blog says each pane registers itself through `solid-panes.register()`, which makes SolidOS "plugin-based" [src: raw/blog/2025/Milestone1b.html].
- **Registry judged sufficient (2026-06-26).** The current pane registry is "sufficient for current purposes"; build tooling and dynamic loading are separate concerns; UI/UX work remained the priority [src: raw/meetings/2026_06_26.md].
- **Vision (2026-11-11).** A user could write a pane, put it in their pod and configure SolidOS to use it; panes chosen by RDF class; the profile lists a user's panes; trust through descriptions and ratings; first priority is dynamic loading for development [src: raw/meetings/2026_11_11.md].
- **Prototype (2026-11-18 and 2026-11-25).** A mashlib patch lets `browse.html` load a pane from a URL via the query string; three registration methods: a server CLI switch, query string, or a "tool index"; the pane interface is name, icon, label and render; implemented in JSS, with a mashlib patch and PodOS next [src: raw/meetings/2026_11_18.md] [src: raw/meetings/2026_11_25.md]. Security and uniform governance were stated as not yet solved [src: raw/meetings/2026_11_25.md].
- **Disagreement on priority (2026-11-25).** One participant argued dynamic panes cut deployment effort; the project lead said it was not a current goal and the grant was months late [src: raw/meetings/2026_11_25.md].
- **Plan.** On 2026-12-16: dynamic panes remain a priority subject to time; the open issue is consensus on implementation, registration, permissions and web description, not feasibility; a dedicated meeting was decided, and professional interface and theming work was put ahead of it [src: raw/meetings/2026_12_16.md].

## History

- 2026-06-26, 2026-11-11, 2026-11-18, 2026-11-25, 2026-12-16 as above. A participant said dynamic panes were first raised in 2019 and again in 2022 [src: raw/meetings/2026_11_25.md].

## Related

[Pane registry](pane-registry.md), [Pane](pane.md), [Pane selection](pane-selection.md), [Mashlib](mashlib.md), [solid-panes](solid-panes.md), [NLnet grant](nlnet-grant.md).
