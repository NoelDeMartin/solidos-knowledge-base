---
type: concept
title: Office pane
description: Planned dedicated pane for Word (.docx) rendering; whether it will exist is still a proposal.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2025_01_29.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#OfficePane
---

# Office pane

A proposal, not a built pane: a dedicated pane for Word (.docx) rendering, to move out of the [Human-readable pane](human-readable-pane.md) on a separate branch [src: raw/meetings/2026_11_25.md]. The labels "Word pane" and "docx pane" do not appear in the sources.

## Names

Office pane (prefLabel), `office-pane`, "Word pane", "docx pane" (taxonomy).

## What the sources say

- On 2026-11-25 a contributor added Word (.docx) rendering to the human-readable pane using a dynamically imported "docx viewer" package [src: raw/meetings/2026_11_25.md].
- Concerns: docx is not a text content type, cannot be edited with the source pane, and deleting it had failed in the past; users would then expect Excel and other office formats [src: raw/meetings/2026_11_25.md].
- Proposal and decision: start a dedicated office pane in a separate branch, move docx into it, keep the branch open for a few releases and do not include it in the grant work goal [src: raw/meetings/2026_11_25.md].
- Which interface it targets and what it will look like: not documented.

## History

- 2025-01-29: a team member reported investigating rendering .docx files in Mashlib [src: raw/meetings/2025_01_29.md].
- 2026-11-25: the proposal above [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Human-readable pane](human-readable-pane.md), [Dynamic panes](dynamic-panes.md)
