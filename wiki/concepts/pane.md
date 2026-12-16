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
  - resource: ../../raw/meetings/2022_02_23.md
    id: 2022-02-23
  - resource: ../../raw/meetings/2022_09_28.md
    id: 2022-09-28
  - resource: ../../raw/meetings/2023_02_01.md
    id: 2023-02-01
  - resource: ../../raw/meetings/2026_03_25.md
    id: 2026-03-25
  - resource: ../../raw/meetings/2026_05_26.md
    id: 2026-05-26
  - resource: ../../raw/meetings/2026_06_26.md
    id: 2026-06-26
  - resource: ../../raw/meetings/2026_08_19.md
    id: 2026-08-19
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
  - resource: ../../raw/meetings/2026_11_11.md
    id: 2026-11-11
  - resource: ../../raw/meetings/2026_11_18.md
    id: 2026-11-18
  - resource: ../../raw/meetings/2026_12_16.md
    id: 2026-12-16
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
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

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-02-23:** consensus not to break the `panes.UI` exports (`store`, `authn`, `authSession`); they are to be phased out over several versions. [src: raw/meetings/2022_02_23.md]
- **2022-09-28, 2023-02-01:** dynamically loaded panes were stated to be a priority (2022-09-28) and ranked second in the 2023 planning votes (2023-02-01). [src: raw/meetings/2022_09_28.md] [src: raw/meetings/2023_02_01.md]
- **2026-03-25:** new pane-registry interfaces cover window size, touch/pointer, screen size and light/dark theme. [src: raw/meetings/2026_03_25.md]
- **2026-05-26:** a pane was described as a view attached to a subject or object, several panes can inspect the same resource, and panes could be implemented as web components. [src: raw/meetings/2026_05_26.md]
- **2026-06-26:** a toolkit with one "solid pane" Vite plugin and a central dev sandbox is meant to let any pane be built alone; the current pane registry is enough and plug-and-play panes are a future goal. [src: raw/meetings/2026_06_26.md]
- **2026-08-19:** the folder pane is coupled to the outline manager; a standalone file explorer pane is the target and was deferred. [src: raw/meetings/2026_08_19.md]
- **2026-11-04, 2026-11-11, 2026-11-18:** a pane gets an RDF object and its label function returns a label or null; dynamically loadable panes were proposed as a Turtle file listed in the user profile and selected by RDF class; a draft spec 0.0.1 and a JSS `--panes` option exist as a server-level "stage one". [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_11_11.md] [src: raw/meetings/2026_11_18.md]
- **2026-12-16:** dynamic panes remain a priority; consensus is needed on registration and permissions, and a dedicated meeting was agreed. [src: raw/meetings/2026_12_16.md]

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
