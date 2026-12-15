---
type: concept
title: Pod
description: In the legacy guide (old interface), a Solid Pod is where a user’s data and resources are stored and which SolidOS is used to browse and maintain.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pod
x-solidos-status: legacy
x-solidos-scope:
  versions: "not documented by the source"
  interface: old
---
# Pod

## Definition
The legacy guide (old interface) speaks of data stored within Solid Pods and says SolidOS can be used to browse and maintain the data within the Pod. [src: raw/user-guide-legacy/README.md]

- **Access:** a Pod is accessed by opening its root URL (for example `https://suser.solidcommunity.net`) in a web browser, which shows the public data in the Pod. [src: raw/user-guide-legacy/README.md]
- **Contents:** folders and data resources are created, viewed and deleted within a Pod, subject to the user’s permissions. [src: raw/user-guide-legacy/README.md]
- **Account:** deleting a Solid account deletes the Pod’s data, which cannot be restored; the workflow depends on the Solid server. [src: raw/user-guide-legacy/README.md]
- **Other people’s Pods:** to view another person’s Pod, its origin must be added as a trusted app on the user’s own profile. [src: raw/user-guide-legacy/README.md]

The 2026-11 meeting and the source-pane README do not define Pod; the new-interface meaning is not documented. The alternative label “Personal Online Data” is not supported by the raw sources.

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Storage](storage.md).
Also known as: Solid Pod; Personal Online Data

## Source map
- `raw/user-guide-legacy/README.md` — The guide describes accessing data stored in a Solid Pod and browsing its resources. [src: raw/user-guide-legacy/README.md]
