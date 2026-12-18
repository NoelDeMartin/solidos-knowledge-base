---
type: concept
title: Pane
description: UI component registered in solid-panes that displays data according to its type.
sources:
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/user-guide-legacy/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pane
---

# Pane

A pane is a UI component that can be registered in solid-panes and displays data according to its type. Per the 2026-11-25 meeting summary, a pane's interface is a name, an icon, a label and a render function [src: raw/meetings/2026_11_25.md].

## Names

Pane (prefLabel). altLabels: "View", "Data pane", "solidos pane" (taxonomy). The legacy guide calls panes "views" (old interface, legacy guide) [src: raw/docs/solid-panes/README.md]. Bare "view" is too generic to mean a pane on its own.

## What the sources say

- Panes are interlinked applets, "parts of a window". A pane displays a data object of a certain class; one pane can involve other panes to display related objects [src: raw/docs/solid-panes/README.md].
- Panes can be invoked explicitly, or the pane system can pick one: it calls each potential pane in order with the object and asks whether it wants to render it. Typically the most specific pane wins, so a hand-written UI beats a generic machine-generated one [src: raw/docs/solid-panes/README.md]. See [Pane selection](pane-selection.md).
- Listed panes include a default properties pane, an internals pane, contacts, slideshow, YouTube playlist, issue tracker and to-do, a file and directory manager and a Sharing pane [src: raw/docs/solid-panes/README.md]. That list is from the README; it is not a statement about the current interface.
- Panes are built from solid-ui widgets. Contributors can add a pane as an npm dependency imported in `src/registerPanes.js`, or under `src/` [src: raw/docs/solid-panes/README.md].
- Stated goals: one npm module per pane, signed panes advertised in Turtle and loaded automatically, saved user preferences for which panes serve which data types [src: raw/docs/solid-panes/README.md].
- Roles are used to limit the number of panes shown to new users [src: raw/docs/solid-panes/README.md].
- On 2026-11-04 a meeting described the render contract: a pane is presented with an RDF object and returns a label if it can render it, or null if not; the label function is the complicated part [src: raw/meetings/2026_11_04.md]. No documentation of the pane interface was known to the team then [src: raw/meetings/2026_11_04.md].
- mashlib 1.2.0 (2019-11-24) introduced a context object that views use; see pane-registry 2.0.0 [src: raw/releases/mashlib.md].
- Old interface: the legacy guide groups views as primary (Address Book, Chat, Dokieli, Friends, Issue Tracker, Long Chat, Meeting, Note Pad, Scheduled Event, Slideshow), alternate (About, Folder, Source, Sharing, Under the Hood) and developer (Data, N3, RDF/XML), shown as icons per resource (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md].
- New interface: the resource is shown in a dedicated area on the right with a file explorer; how every individual pane maps to it is described per pane page (new interface, blog 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## History

- 2026-06-03: the team inventoried the representation model (human-readable by content type or app type, source editor, RDF serializations, sharing, delete) [src: raw/meetings/2026_06_03.md].
- 2026-11-25: decision that image and video panes stay separate from the human-readable pane until dynamic panes exist [src: raw/meetings/2026_11_25.md].

## Related

[Pane registry](pane-registry.md), [Pane selection](pane-selection.md), [Dynamic panes](dynamic-panes.md), [solid-panes](solid-panes.md), [Human-readable pane](human-readable-pane.md), [Source pane](source-pane.md), [Image pane](image-pane.md), [Video pane](video-pane.md), [Profile pane](profile-pane.md), [Contacts pane](contacts-pane.md), [Social pane](social-pane.md), [Chat pane](chat-pane.md), [Preference pane](preference-pane.md), [Office pane](office-pane.md), [Issue tracker](issue-tracker.md), [Dashboard](dashboard.md), [Manage access](manage-access.md), [Pane docs catalog](../analyses/pane-docs-catalog.md)
