---
type: concept
title: Video pane
description: Pane for video resources, kept separate from the human-readable pane by a 2026-11-25 decision; only one source covers it.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#VideoPane
---

# Video pane

Pane for video resources. Only one raw file mentions it as a pane: the 2026-11-25 team meeting [src: raw/meetings/2026_11_25.md]. Nothing else about its behaviour is documented in the sources.

## Names

Video pane (prefLabel); no altLabels.

## What the sources say

- A human-readable pane already listed video as an allowed type, but a separate video pane registered above it always rendered video first [src: raw/meetings/2026_11_25.md].
- Reasoning recorded: the human-readable pane was for content the browser can handle itself (for example HTML in an iframe); video needs control over start and stop, so it should be separate; video may also have different rendering types that users want to replace [src: raw/meetings/2026_11_25.md].
- Which interface the pane belongs to, and its current look, are not documented for either interface. The 2026-11 layout blog mentions MP4 only under the human-readable pane (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html] (this page does not resolve how that fits with the decision).

## History

- 2026-11-25: a contributor had moved video and image panes into the human-readable pane and deleted the separate files (nothing merged). Decision: video and image are moved back into their own panes; consolidation is postponed until dynamic panes are implemented [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Image pane](image-pane.md), [Human-readable pane](human-readable-pane.md), [Dynamic panes](dynamic-panes.md)
