---
type: concept
title: Image pane
description: Pane for image resources, kept separate from the human-readable pane by a 2026-11-25 decision.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/meetings/2022_04_27.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/user-guide-legacy/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ImagePane
---

# Image pane

Pane for image resources. On 2026-11-25 the team decided it stays separate from the [Human-readable pane](human-readable-pane.md) [src: raw/meetings/2026_11_25.md]. The sources say little about the pane itself.

## Names

Image pane (prefLabel). The sources also describe a "slideshow" pane that shows pictures [src: raw/docs/solid-panes/README.md]; whether it is the same pane is not stated.

## What the sources say

- The solid-panes README lists "a pane for seeing pictures in a slideshow" [src: raw/docs/solid-panes/README.md].
- Old interface: the legacy guide has a "Slideshow" view that displays the images contained within a container (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md].
- New interface: the 2026-11 layout blog lists for the Image Pane: a slideshow pane fix involving images, adjustment for the new layout and mobile; accessibility still in progress (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Slideshow: a 2026-11-11 meeting says the slideshow should be ready and now displays even when other files exist in the container [src: raw/meetings/2026_11_11.md].

## History

- 2022-04-27: a testing workshop plan mentions integration tests for the markdown, image and slide-show panes [src: raw/meetings/2022_04_27.md].
- 2026-11-18: a maintainer proposed merging the image pane into the human-readable pane to limit the icon count, noting the idea was "open for years" [src: raw/meetings/2026_11_18.md].
- 2026-11-25: a contributor had moved image and video into the human-readable pane and deleted the separate files (nothing merged). Decision: image and video are moved back into their own panes; consolidation is postponed until dynamic panes are implemented [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Video pane](video-pane.md), [Human-readable pane](human-readable-pane.md), [Dynamic panes](dynamic-panes.md)
