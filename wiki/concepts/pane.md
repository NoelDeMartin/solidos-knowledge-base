---
type: concept
title: Pane
description: A pane is a view available through the SolidOS Databrowser (view is the legacy guide’s term), described in the 2026-11 meeting by an interface of name, icon, label and render function.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Pane

## Definition
The legacy guide (old interface) says the many “views” available through the Databrowser are also known as panes. [src: raw/user-guide-legacy/appendix/userroles.md]

- **Interface (meeting, 2026-11, new interface):** an interface document defines a pane by its name, icon, label and render function; developers can write panes from scratch against it and integrate them into SolidOS. [src: raw/meetings/2026_11_25.md]
- **Registration (meeting, 2026-11):** registering a pane means implementing that interface and registering it with the pane registry, at compile time or at runtime through dynamic imports. [src: raw/meetings/2026_11_25.md]
- **Three registration methods (prototype):** a panes CLI switch at server startup, a query string with a pane URL, and a tool index. The query-string method was acknowledged to be a security problem, and a uniform, secure, well-defined approach was not yet done. [src: raw/meetings/2026_11_25.md]
- **Current state:** the list of panes is finite and strictly controlled in the SolidOS codebase. The team decided to look into dynamically loaded panes in 2027 before the Solid Symposium in May. [src: raw/meetings/2026_11_25.md]
- **Order matters:** when a separate video pane was registered above the human-readable pane, it always rendered video first. [src: raw/meetings/2026_11_25.md]
- **Source pane (README, mixed interface):** the source-pane package is described as a pane for the solid-panes system, which the user selects as a view of a file. [src: raw/docs/source-pane/README.md]
- **Legacy guide (old interface):** which views are shown for a resource depends on the user’s selected role(s); the appendix tabulates views per user type. [src: raw/user-guide-legacy/appendix/userroles.md]

## Related concepts
Broader: [File explorer](file-explorer.md).
Related: [mashlib](mashlib.md), [Content type](content-type.md).
Narrower: [Source pane](source-pane.md), [Human-readable pane](human-readable-pane.md), [Sharing pane](sharing-pane.md), [Image pane](image-pane.md), [Video pane](video-pane.md).
Also known as: View (old interface); Data pane

## Source map
- `raw/meetings/2026_11_25.md` — The meeting describes a pane interface in terms of a name, icon, label, and render function. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README describes Source as a pane and explains its file-explorer integration. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/appendix/userroles.md` — The appendix says Databrowser views are also known as panes and lists view types by user role. [src: raw/user-guide-legacy/appendix/userroles.md]
