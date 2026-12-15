---
type: concept
title: Access control
description: Access control in the sources is the permissions on folders and data resources: the legacy guide (old interface) lists read, create, update and delete, and the 2026-11 meeting mentions ACP levels.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/views/sharing/userguide.md
    id: legacy-sharing-view
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#AccessControl
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Access control

## Definition
The legacy guide (old interface) says Solid lets a user control who can access folders and data resources within their Pod and what permission they have: read, create, update and/or delete. [src: raw/user-guide-legacy/views/sharing/userguide.md]

- **Legacy sharing groups (old interface):** permissions are shown per group (Owners, Editors, Posters, Submitters, Viewers), and by default a resource inherits the permissions of its parent folder. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- **Legacy grantees (old interface):** access can go to specific users, groups, bots, authenticated agents, trusted applications or everyone. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- **Meeting, 2026-11 (new interface):** the Sharing pane notes mention “different acp levels”, a community discussion on ownership (a state can sometimes also be an owner), keeping the owner (“owner lock and owner - keep owner”), and renaming roles (Poster to Commenter, Submitter to Appender, Owner Lock to Admin). The meeting does not expand “ACP” or describe it further. [src: raw/meetings/2026_11_25.md]
- **Open in the meeting:** “Showing folders and files based on permissions, what did we decide” is listed as a question without a recorded answer. [src: raw/meetings/2026_11_25.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Sharing pane](sharing-pane.md).
Also known as: ACP (new interface)

## Source map
- `raw/meetings/2026_11_25.md` — The meeting’s Sharing pane discussion refers to ACP levels and role-name changes. [src: raw/meetings/2026_11_25.md]
- `raw/user-guide-legacy/views/sharing/userguide.md` — The legacy guide describes access permissions and sharing groups for resources. [src: raw/user-guide-legacy/views/sharing/userguide.md]
