---
type: concept
title: Video pane
description: The video pane is the separate pane for videos that the 2026-11 meeting decided to restore, since the browser cannot handle video well on its own; the legacy guide also lists a Video view.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
  - resource: ../../raw/meetings/2022_07_27.md
    id: 2022-07-27
  - resource: ../../raw/meetings/2023_03_22.md
    id: 2023-03-22
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#VideoPane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Video pane

## Definition
**Meeting, 2026-11 (new interface).** A contributor had moved the video and image panes into the human-readable pane, observing that it already listed video as an allowed type while a separate video pane registered above it always rendered video first; the separate files were deleted but nothing was merged. [src: raw/meetings/2026_11_25.md]

- **Rationale for a separate pane:** a maintainer explained that the human-readable pane was for things the browser can handle by itself (via iframe), whereas the browser cannot handle video well and they likely want control over start/stop controls. [src: raw/meetings/2026_11_25.md]
- **Decision:** video and image are moved back into their own panes; merging or splitting is postponed until dynamically loadable panes are worked on, partly because video may have different rendering types and users may want to replace the video pane. [src: raw/meetings/2026_11_25.md]

**Legacy guide (old interface).** The views table lists a Video view that displays videos and is a Default-user view. [src: raw/user-guide-legacy/appendix/userroles.md]

Whether the legacy Video view and the 2026-11 video pane are the same component: not documented.

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-07-27:** video had the same CSS loading problem as images. [src: raw/meetings/2022_07_27.md]
- **2023-03-22:** a video/audio issue on CSS was resolved, but streaming still needs a full download. [src: raw/meetings/2023_03_22.md]

## Related concepts
Broader: [Pane](pane.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting records the decision to restore video panes separately from the human-readable pane. [src: raw/meetings/2026_11_25.md]
- `raw/user-guide-legacy/appendix/userroles.md` — The legacy view table lists Video and describes it as displaying videos. [src: raw/user-guide-legacy/appendix/userroles.md]
