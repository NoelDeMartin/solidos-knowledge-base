---
type: concept
title: Pivot
description: A server the team builds and uses for tests, bundling a Community Solid Server version with the latest mashlib.
sources:
  - resource: ../../raw/meetings/2024_11_13.md
  - resource: ../../raw/meetings/2025_02_26.md
  - resource: ../../raw/meetings/2026_01_07.md
  - resource: ../../raw/meetings/2026_04_01.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_08_26.md
  - resource: ../../raw/meetings/2026_09_09.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/meetings/2026_12_09.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pivot
---

# Pivot

Pivot is a [Solid server](solid-server.md) distribution built on [Community Solid Server](css.md). The 2026-12-09 meeting says a new Pivot version "now includes the latest CSS 7.3.1 and the latest Mashlib" [src: raw/meetings/2026_12_09.md]. No raw documentation page describes it; everything here comes from meeting notes.

## Names

"Pivot" (also written "PIVOT" and, in some notes, "Pivo") [src: raw/meetings/2026_08_26.md]. The altLabel "Pivot test server" has no exact hit; a test host named `pivot-test.solidproject.org` is used [src: raw/meetings/2026_01_07.md].

## What the sources say

- Origin: on 2024-11-13 a first Pivot was published and a test server for it was being installed [src: raw/meetings/2024_11_13.md].
- Test use: test servers run Pivot with subdomain and suffix configurations on separate ports [src: raw/meetings/2026_01_07.md]. A test server on port 3200 runs a Pivot branch with a CSS 7.3.0 variant that passes the LWS tests (2026-11-11) [src: raw/meetings/2026_11_11.md].
- Release use: new Pivot versions are published on npm and installed on test servers (2026-07-29) [src: raw/meetings/2026_07_29.md]. Pivot 1.8.0 was deployed on solidcommunity.net together with mashlib 2.1.5 (2026-04-01) [src: raw/meetings/2026_04_01.md]. So Pivot is also used for a production server, not only tests.
- Fixes carried in Pivot: a guard that stops users deleting or patching away the profile triple that names their OIDC provider (2026-09-09) [src: raw/meetings/2026_09_09.md]; Pivot 1.9.0 and 1.9.1 for WebID recovery and an LWS implementation (2026-11-04) [src: raw/meetings/2026_11_04.md]. See [WebID](webid.md), [Linked Web Storage](lws.md).
- Decision (2026-07-29): a new CSS option adding optional `pim:storage` triples to profiles was not to be implemented in Pivot [src: raw/meetings/2026_07_29.md].
- Pivot has no formal staging environment (2026-09-09) [src: raw/meetings/2026_09_09.md].

## History

- 2024-11-13: first Pivot published [src: raw/meetings/2024_11_13.md].
- 2025-02-26: Pivot 1.6.4 deployed with suffix pods [src: raw/meetings/2025_02_26.md].
- 2026-07-29: new Pivot on the new CSS published to npm [src: raw/meetings/2026_07_29.md].
- 2026-11-04: Pivot 1.9.0, 1.9.1 planned [src: raw/meetings/2026_11_04.md].
- 2026-12-09: Pivot with CSS 7.3.1 and latest mashlib [src: raw/meetings/2026_12_09.md].

## Related

[Solid server](solid-server.md), [Community Solid Server](css.md), [Mashlib](mashlib.md), [WebID](webid.md), [Linked Web Storage](lws.md).
