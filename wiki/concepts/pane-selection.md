---
type: concept
title: Pane selection
description: Pane selection is how SolidOS decides which pane or view shows a resource; the sources document pane registration order, per-type preferences such as Source for JavaScript, and the legacy role-based view list.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
  - resource: ../../raw/meetings/2026_06_03.md
    id: 2026-06-03
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
  - resource: ../../raw/meetings/2026_11_11.md
    id: 2026-11-11
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#PaneSelection
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Pane selection

## Definition
The solid-panes README describes the general mechanism: the pane system can be asked to pick the appropriate pane for a DOM element and a data object by "calling each potential pane in order with the object, and asking whether it wants to render that object"; typically the most specific pane is chosen, so a hand-written user interface is chosen over a generic machine-generated one. [src: raw/docs/solid-panes/README.md] Individual rules per interface are documented below.

- **solid-panes README (mixed interface):** a specific pane can also be invoked explicitly; to help onboarding, roles limit the number of panes presented to new users; a stated goal is that a user can save preferences for which pane is used for which data type. [src: raw/docs/solid-panes/README.md]
- **Navigation design (mixed interface):** a direct resource URL uses `getRelevantPanes` to choose the full-page resource view; with no explicitly requested pane, a container that contains `index.ttl` resolves to `index.ttl#this` before its pane is selected, and indexed subjects have no file-explorer header. Storage is an explicit view, not a resource's default pane. See [Navigation in solid-panes](../analyses/navigation.md). [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Meeting, 2026-11 (new interface):** a contributor found that the human-readable pane already listed video as an allowed type, but a separate video pane registered above it always rendered video first, so registration order influenced which pane showed a video. [src: raw/meetings/2026_11_25.md]
- **Meeting, 2026-11:** panes are added to a pane registry, and the three prototype registration options are a panes CLI switch at server startup, a query string with a pane URL, and a tool index. [src: raw/meetings/2026_11_25.md]
- **Source-pane README (mixed interface):** JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when MIME metadata is absent or the server types the file as an LDP container. [src: raw/docs/source-pane/README.md]
- **Legacy guide (old interface):** if a resource is of a well-known type it is opened automatically in that view, otherwise the user clicks the appropriate icon; the views offered depend on the resource type and on the user’s role(s), and an exception may be made if it makes sharing easier. [src: raw/user-guide-legacy/README.md] [src: raw/user-guide-legacy/appendix/userroles.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2026-06-03:** a container with `index.html` or `index.ttl` is rendered from that file instead of the default file list, and no way back to the file list was decided. [src: raw/meetings/2026_06_03.md]
- **2026-11-04, 2026-11-11:** the label is important for choosing a pane, and dynamically loaded panes would be selected by RDF class. [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_11_11.md]

## Related concepts
Broader: [File explorer](file-explorer.md).
Related: [Container](container.md), [Resource](resource.md), [Content type](content-type.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting records which pane types should remain separate and which content belongs in the human-readable pane. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README says JavaScript files offer and prefer Source even when MIME metadata is absent or misleading. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide says available views depend on resource type and selected user roles. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/README.md` — Describes asking each pane in order and choosing the most specific. [src: raw/docs/solid-panes/README.md]
- `raw/docs/solid-panes/docs/navigation-design.md` — Describes `getRelevantPanes` and the `index.ttl#this` rule. [src: raw/docs/solid-panes/docs/navigation-design.md]
