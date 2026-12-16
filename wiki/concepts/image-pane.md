---
type: concept
title: Image pane
description: The image pane is the separate pane for images that the 2026-11 meeting decided to restore after a proposal to merge it into the human-readable pane.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
  - resource: ../../raw/meetings/2022_04_27.md
    id: 2022-04-27
  - resource: ../../raw/meetings/2022_05_04.md
    id: 2022-05-04
  - resource: ../../raw/meetings/2022_07_27.md
    id: 2022-07-27
  - resource: ../../raw/meetings/2026_11_18.md
    id: 2026-11-18
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ImagePane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: new
---
# Image pane

## Definition
All claims are from the 2026-11-25 meeting (period 2026-11, new interface). Earlier, a contributor moved the video and image panes into the human-readable pane and deleted the separate pane files; nothing had been merged. [src: raw/meetings/2026_11_25.md]

- **Decision:** image and video are moved back into their own panes as before; merging or splitting panes is postponed until dynamically loadable panes are worked on. [src: raw/meetings/2026_11_25.md]
- **Rationale:** in a dynamic-pane setting an application might need only video and image panes and not HTML, and users may want to replace the video and image panes with alternatives. [src: raw/meetings/2026_11_25.md]

What the image pane itself does (supported formats, controls) is not documented. The legacy guide’s views table lists no Image view. [src: raw/user-guide-legacy/appendix/userroles.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-04-27, 2022-05-04:** the image pane was in the testing-workshop list of panes to cover, and a fix for access to private images and PDFs was on the test server. [src: raw/meetings/2022_04_27.md] [src: raw/meetings/2022_05_04.md]
- **2022-07-27:** images failing to load on CSS were fixed (solidos issue 177). [src: raw/meetings/2022_07_27.md]
- **2026-11-18:** the image pane still has its own pane; merging it into the human-readable pane was proposed. [src: raw/meetings/2026_11_18.md]

## Related concepts
Broader: [Pane](pane.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting records the decision to restore image panes separately from the human-readable pane. [src: raw/meetings/2026_11_25.md]
