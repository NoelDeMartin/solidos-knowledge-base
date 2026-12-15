---
type: concept
title: mashlib
description: The 2026-11-25 meeting treats mashlib as a versioned release (3.7.2 was published) on top of which pane changes can be made; the sources give no formal definition.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Mashlib
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: new
---
# mashlib

## Definition
The raw sources do not define what mashlib is. In the 2026-11-25 meeting (period 2026-11, new interface) it appears as a package that is released with version numbers. [src: raw/meetings/2026_11_25.md]

- **Release:** a maintainer reports having published mashlib 3.7.2. [src: raw/meetings/2026_11_25.md]
- **Publishing process:** the maintainer had to publish the folder pane and then the solid panes, waiting for an npm approval of 5–10 minutes after each, before publishing mashlib. [src: raw/meetings/2026_11_25.md]
- **Dynamic panes:** a contributor says a pull request and a patch for mashlib exist that implement pane registration in 10–20 lines, and that one pane can be changed on top of the existing mashlib (his demo added a calendar view button to Solid meetings). [src: raw/meetings/2026_11_25.md]
- **Release planning:** a dependency-update release is to be a dedicated mashlib release without features, and the next release is 3.2.0, "theoretically for mashlib—to be confirmed". [src: raw/meetings/2026_11_25.md]
- **Repositories:** a maintainer notes that mashlib involves many repositories rather than one. [src: raw/meetings/2026_11_25.md]

How mashlib relates to the legacy guide’s SolidOS and what it contains: not documented.

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Pane](pane.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting reports that mashlib 3.7.2 was published and says a pull request and patch for dynamic pane registration exist for mashlib. [src: raw/meetings/2026_11_25.md]
