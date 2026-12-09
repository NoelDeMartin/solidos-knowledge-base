---
type: concept
title: Pane selection
description: Pane selection is how SolidOS decides which pane or view shows a resource; the sources document pane registration order, per-type preferences such as Source for JavaScript, and the legacy role-based view list.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/user-guide-legacy/appendix/userroles.md
    id: legacy-user-roles
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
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
The raw sources give no complete description of how a pane is chosen; they document individual rules per interface.

- **Meeting, 2026-11 (new interface):** a contributor found that the human-readable pane already listed video as an allowed type, but a separate video pane registered above it always rendered video first, so registration order influenced which pane showed a video. [src: raw/meetings/2026_11_25.md]
- **Meeting, 2026-11:** panes are added to a pane registry, and the three prototype registration options are a panes CLI switch at server startup, a query string with a pane URL, and a tool index. [src: raw/meetings/2026_11_25.md]
- **Source-pane README (mixed interface):** JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when MIME metadata is absent or the server types the file as an LDP container. [src: raw/docs/source-pane/README.md]
- **Legacy guide (old interface):** if a resource is of a well-known type it is opened automatically in that view, otherwise the user clicks the appropriate icon; the views offered depend on the resource type and on the user’s role(s), and an exception may be made if it makes sharing easier. [src: raw/user-guide-legacy/README.md] [src: raw/user-guide-legacy/appendix/userroles.md]

## Related concepts
Broader: [File explorer](file-explorer.md).
Related: [Container](container.md), [Resource](resource.md), [Content type](content-type.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting records which pane types should remain separate and which content belongs in the human-readable pane. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README says JavaScript files offer and prefer Source even when MIME metadata is absent or misleading. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide says available views depend on resource type and selected user roles. [src: raw/user-guide-legacy/README.md]
