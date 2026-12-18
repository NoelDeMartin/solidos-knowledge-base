---
type: concept
title: Issue tracker
description: Pane for issue trackers and bug editing, configured by a Turtle config file typed wf:Tracker, with no UI to create a tracker yet.
sources:
  - resource: ../../raw/docs/issue-pane/README.md
  - resource: ../../raw/docs/issue-pane/docs/Configuration.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_04_16.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_11_04.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#IssueTracker
---

# Issue tracker

Pane for issue trackers and bug editing, "very configurable". At the time of the README (commit date 2026-06-04) a tracker is started by configuring a Turtle file; a `mintNew` method to create one in the UI "would be good" [src: raw/docs/issue-pane/README.md].

## Names

Issue tracker (prefLabel), `issue-pane`, "Issue pane", "Tracker", "Bug tracker". "Tracker" alone is generic; this page covers the pane [src: raw/docs/issue-pane/README.md]. The legacy guide lists "Issue Tracker" as a primary view (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md].

## What the sources say

- A tracker typically has a config file (for example `index.ttl`, with `index.ttl#this` typed `wf:Tracker`), a state file and optionally a chat file; opening the URI in a browser runs the Data Browser code; the issue and task words are interchangeable [src: raw/docs/issue-pane/docs/Configuration.md].
- States are RDFS classes; the simple setup uses `wf:Task` with `wf:Open` and `wf:Closed`, and custom state classes, categories (`wf:issueCategory`), sub-issues (`wf:allowSubIssues`) and extra property lists or entry forms can be configured [src: raw/docs/issue-pane/docs/Configuration.md].
- A default issue has a title, description, creation date, state, status text, a small chat thread and a place to drop related things [src: raw/docs/issue-pane/docs/Configuration.md].
- The pane is among those listed in solid-panes ("a range of issue trackers, to-do-lists, agendas") and is imported in `registerPanes.js` [src: raw/docs/solid-panes/README.md].
- Interface: not documented for a new-interface look; the 2026 team notes say the issue tracker is the only design not done (2026-11-04 and 2026-11-25) [src: raw/meetings/2026_11_04.md].

## History

- 2026-04-16: the issue pane was taken out of the project scope as a budget compromise; it could come back under grant funding later [src: raw/meetings/2026_04_16.md].
- 2026-07-29: chat pane, meeting pane and issue tracker removed from the current grant scope [src: raw/meetings/2026_07_29.md].
- 2026-11-04: the issue tracker is the only pane whose design is untouched; a maintainer thinks its design is easy to extrapolate from the new web components [src: raw/meetings/2026_11_04.md].

## Related

[Pane](pane.md), [Chat pane](chat-pane.md), [NLnet grant](nlnet-grant.md), [RDF forms](rdf-forms.md), [Data conventions](../analyses/data-conventions.md)
