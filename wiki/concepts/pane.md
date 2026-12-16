---
type: concept
title: Pane
description: A pane is a view available through the SolidOS Databrowser (view is the legacy guide’s term), described in the 2026-11 meeting by an interface of name, icon, label and render function.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/docs/pane-registry/README.md
    id: pane-registry-readme
  - resource: ../../raw/docs/solid-panes/docs/VisualLanguage.html
    id: visual-language
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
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
- **solid-panes README (mixed interface):** panes are "interlinked applications, or parts of applications" — "parts of a window" — where a pane displays a data object of a certain class; one pane can involve other panes to display related objects, and a sub-pane is given a DOM element and the data object. [src: raw/docs/solid-panes/README.md]
- **Available panes (solid-panes README):** a default pane listing the properties of any object, an internals pane (URI and HTTP fetch history), a pane for address books, groups and contacts, a slideshow pane for pictures, a YouTube playlist pane, a pane for issue trackers, to-do lists and agendas, a file and directory manager for a Solid/LDP file store, and a Sharing pane for Access Control Lists, "and so on". [src: raw/docs/solid-panes/README.md]
- **Pane registry (README):** the pane registry is "an index to hold all loaded solid panes, whether statically or dynamically loaded"; in the standard setup all normal panes are loaded into it in one place in solid-panes, and other apps and developers can insert their own. [src: raw/docs/pane-registry/README.md]
- **Contributing panes (solid-panes README):** a pane can be added as an npm dependency of solid-panes (meeting-pane, issue-pane and chat-pane are imported in `src/registerPanes.js`) or under its `src/` tree. Stated goals include one npm module per pane, signed panes advertised in Turtle data and loaded automatically, and saved user preferences for which pane is used for which data type. [src: raw/docs/solid-panes/README.md]
- **Visual language (design document):** panes are "alternative views of a thing" produced by different software modules or apps, drawn as rectangles (HTML divs) that can nest. See [Forms and visual language](../analyses/forms-and-visual-language.md). [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Pane repositories:** see [SolidOS repositories](../analyses/repositories.md) for the individual pane packages. [src: raw/docs/solid-panes/README.md]

## Related concepts
Broader: [File explorer](file-explorer.md).
Related: [mashlib](mashlib.md), [Content type](content-type.md).
Narrower: [Source pane](source-pane.md), [Human-readable pane](human-readable-pane.md), [Sharing pane](sharing-pane.md), [Image pane](image-pane.md), [Video pane](video-pane.md).
Also known as: View (old interface); Data pane

## Source map
- `raw/meetings/2026_11_25.md` — The meeting describes a pane interface in terms of a name, icon, label, and render function. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README describes Source as a pane and explains its file-explorer integration. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/appendix/userroles.md` — The appendix says Databrowser views are also known as panes and lists view types by user role. [src: raw/user-guide-legacy/appendix/userroles.md]
- `raw/docs/solid-panes/README.md` — Defines panes, lists the available panes and how to contribute one. [src: raw/docs/solid-panes/README.md]
- `raw/docs/pane-registry/README.md` — Describes the registry that holds all loaded panes. [src: raw/docs/pane-registry/README.md]
- `raw/docs/solid-panes/docs/VisualLanguage.html` — Describes panes as alternative views of a thing and their layout. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
