---
type: concept
title: Image pane
description: The image pane is the separate pane for images that the 2026-11 meeting decided to restore after a proposal to merge it into the human-readable pane.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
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

## Related concepts
Broader: [Pane](pane.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting records the decision to restore image panes separately from the human-readable pane. [src: raw/meetings/2026_11_25.md]
