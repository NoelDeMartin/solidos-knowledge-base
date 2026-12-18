---
type: concept
title: Solid server
description: A server that hosts Pods and serves SolidOS; the SolidOS stack runs on Node Solid Server, Community Solid Server or any Solid-compliant server.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2022_03_09.md
  - resource: ../../raw/meetings/2025_02_26.md
  - resource: ../../raw/meetings/2026_01_07.md
  - resource: ../../raw/meetings/2026_04_01.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidServer
---

# Solid server

A Solid server hosts Pods and serves SolidOS to the browser. The stack README says SolidOS is shown deployed on Node Solid Server, but "can also be set up to run on" Community Solid Server "or on ANY Solid-compliant server" [src: raw/docs/solidos/README.md]. This page is the parent of the server products the sources name: [Node Solid Server](nss.md), [Community Solid Server](css.md), [JavaScript Solid Server](jss.md) and [Pivot](pivot.md).

## Names

- Preferred label: "Solid server" [src: raw/docs/mashlib/README.md].
- "Solid-compliant server" is used in the stack README [src: raw/docs/solidos/README.md].
- "Pod server": no exact use found; "Pod provider" and "Solid server" are used in meetings instead [src: raw/meetings/2022_03_09.md].

## What the sources say

- Servers must provide one or more storages, and the storage root is the root container of everything it contains (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- For authorization a server must conform to Web Access Control, Access Control Policy, or both (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. See [Access control](access-control.md).
- How SolidOS is served: when a plain web browser asks for a data object, the server sends back a small placeholder `databrowser.html`, which loads `mashlib.js`, which then re-requests the data in a data format [src: raw/docs/mashlib/README.md]. solidcommunity.net is described as a Solid server "configured with SolidOS as its front-end" [src: raw/docs/mashlib/README.md].
- Server differences leak into the UI. The login dialog "will vary with the version of Solid server in use", and the account-deletion workflow depends on the server (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].
- The team runs several servers side by side. In 2025-02 the maintainers ran NSS, CSS and Pivot [src: raw/meetings/2025_02_26.md]. A test-server list of 2026-01-07 shows Pivot (subdomain and suffix variants) and NSS on separate ports [src: raw/meetings/2026_01_07.md]. On 2026-04-01 a contributor planned to deploy JSS on a further server, "4 servers in total" [src: raw/meetings/2026_04_01.md]. On 2026-12-16 the maintained configurations were named as subdomain and suffix setups, NSS, LWS and occasionally GSS on different ports [src: raw/meetings/2026_12_16.md].

## History

- 2022-03-09: discussion of switching solidcommunity.net from NSS to CSS; the NSS code base "will never be thrown away" [src: raw/meetings/2022_03_09.md].
- 2025-02-26: NSS, CSS and Pivot all running on team-maintained servers [src: raw/meetings/2025_02_26.md].
- 2026-04-01: plan to add a JSS server [src: raw/meetings/2026_04_01.md].
- 2026-12-16: several server configurations maintained for testing [src: raw/meetings/2026_12_16.md].

## Related

[Node Solid Server](nss.md), [Community Solid Server](css.md), [JavaScript Solid Server](jss.md), [Pivot](pivot.md), [Pod](pod.md), [Linked Web Storage](lws.md), [Solid standards](solid-standard.md), [Mashlib](mashlib.md).
