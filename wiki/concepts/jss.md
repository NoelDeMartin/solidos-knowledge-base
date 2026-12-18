---
type: concept
title: JavaScript Solid Server
description: A Solid server reported in 2026 to run SolidOS, with ACL conditions and payment conditions; documented only in meetings.
sources:
  - resource: ../../raw/meetings/2026_04_16.md
  - resource: ../../raw/meetings/2026_05_13.md
  - resource: ../../raw/meetings/2026_08_05.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_18.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#JSS
---

# JavaScript Solid Server

JavaScript Solid Server (JSS) is a [Solid server](solid-server.md) developed by a SolidOS community member. Only meeting notes mention it; no raw documentation page describes it. This page is therefore short.

## Names

"JavaScript Solid Server" and "JSS" [src: raw/meetings/2026_11_04.md]. In a 2023 meeting "JSS" meant style code in solid-ui, which is not covered here.

## What the sources say

- Described (2026-11-04) as a Solid implementation "based primarily on JavaScript and JSON-LD", which also accepts Turtle; it supports optional plugins enabled from the command line [src: raw/meetings/2026_11_04.md].
- Features reported on 2026-04-16: ACL conditions (similar to trusted app but more general, with client and issuer conditions), payment conditions that return HTTP 402, and opt-in server features [src: raw/meetings/2026_04_16.md].
- Running SolidOS on it: on 2026-05-13 a maintainer said JSS "does NOT fully support Mashlib 2.0" and uses an older version in practice [src: raw/meetings/2026_05_13.md]. On 2026-08-05 a test port was requested for testing SolidOS on JSS [src: raw/meetings/2026_08_05.md]. On 2026-11-04 it was said that several mashlib versions had been tested on it [src: raw/meetings/2026_11_04.md]. On 2026-11-18 the JSS "latest" was updated to use mashlib 3.1.0 by default for new users [src: raw/meetings/2026_11_18.md].
- Dynamic panes: on 2026-11-18 dynamic panes were reported working in JSS, with panes added at startup via a `--panes` option [src: raw/meetings/2026_11_18.md].
- Rate limiting: a contributor described a limit of 60 requests per minute per client (HTTP 429) [src: raw/meetings/2026_11_04.md].
- LWS: a plugin for Linked Web Storage built on JSS passed about 97% of the LWS test suite and gave a server called LWSD (2026-11-04) [src: raw/meetings/2026_11_04.md]. See [Linked Web Storage](lws.md).

## History

- 2026-04-16: new JSS features reported [src: raw/meetings/2026_04_16.md].
- 2026-11-04: LWS plugin and rate limit discussion [src: raw/meetings/2026_11_04.md].
- 2026-11-18: dynamic panes in JSS; a dispute about a derivative of JSS and its licence was raised in the meeting [src: raw/meetings/2026_11_18.md].

## Related

[Solid server](solid-server.md), [Linked Web Storage](lws.md), [Pivot](pivot.md), [Mashlib](mashlib.md).
