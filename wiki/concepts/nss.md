---
type: concept
title: Node Solid Server
description: An older Solid server released together with mashlib and still named in the SolidOS stack README.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2021_11_03.md
  - resource: ../../raw/meetings/2021_12_22.md
  - resource: ../../raw/meetings/2022_03_09.md
  - resource: ../../raw/meetings/2023_03_15.md
  - resource: ../../raw/meetings/2023_09_06.md
  - resource: ../../raw/meetings/2023_10_25.md
  - resource: ../../raw/meetings/2024_09_04.md
  - resource: ../../raw/meetings/2026_01_07.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#NSS
---

# Node Solid Server

Node Solid Server (NSS) is an older [Solid server](solid-server.md). The stack README shows SolidOS deployed on it and says that when the SolidOS code is downloaded and compiled, an NSS is also installed locally for development [src: raw/docs/solidos/README.md].

## Names

"Node Solid Server", "NSS", "node-solid-server" [src: raw/docs/solidos/README.md].

## What the sources say

- The release guidelines (commit dated 2022-07-22) list NSS in the build order after mashlib and before the solidos repository [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].
- NSS and mashlib were released together: on 2021-11-03 an action was "release new mashlib & NSS", and on 2021-12-22 a new mashlib and NSS were to go on the test server [src: raw/meetings/2021_11_03.md] [src: raw/meetings/2021_12_22.md]. On 2023-03-15 NSS 5.7.6 was running on solidcommunity.net with mashlib 1.8.7 [src: raw/meetings/2023_03_15.md]. The taxonomy's "2021 to 2023" span is consistent with these dates; no source gives a first release year.
- The write-up of the 2021 authentication upgrade says its login diagrams are "NSS dependent" [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- The legacy guide shows a "Node Solid Server Login dialog" and points to NSS instructions for deleting an account (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].
- The older Solid specifications are described as "outdated but still in use if you work with NSS" [src: raw/docs/solidos/README.md].
- Maintenance: on 2023-10-25 a maintainer said nobody was maintaining NSS and that without the notifications spec it would not remain usable [src: raw/meetings/2023_10_25.md]. In 2024-09 a change (PREP) was prepared for a pull request to NSS [src: raw/meetings/2024_09_04.md]. NSS version 6 was still running on a test server on 2026-01-07 [src: raw/meetings/2026_01_07.md].

## History

- 2022-03-09: solidcommunity.net to move to CSS; NSS code base kept [src: raw/meetings/2022_03_09.md].
- 2023-09-06: proposal to redo the NSS to CSS migration [src: raw/meetings/2023_09_06.md].
- 2023-10-25: discussion of reasons to switch from NSS to CSS [src: raw/meetings/2023_10_25.md].
- 2026-01-07: NSS@6 on a test server [src: raw/meetings/2026_01_07.md].

## Related

[Solid server](solid-server.md), [Community Solid Server](css.md), [Pivot](pivot.md), [Authentication](authentication.md).
