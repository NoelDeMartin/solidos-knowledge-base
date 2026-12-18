---
type: concept
title: Linked Web Storage
description: An emerging standard expected to stay compatible with Solid, in its first phase and using a different patch format; documented only in meetings.
sources:
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_11.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#LWS
---

# Linked Web Storage

Linked Web Storage (LWS) is the name of a W3C working group and its specification effort. Only meeting notes mention it; no raw spec file is held. All statements below are what a maintainer said and are not confirmed by a specification.

## Names

"Linked Web Storage", "LWS" [src: raw/meetings/2026_10_14.md].

## What the sources say

- Status (2026-10-07): the specification is not finished and "we are still in the first phase"; normally there are two phases [src: raw/meetings/2026_10_07.md].
- Relation to Solid: Solid "has never been approved by W3C"; the LWS working group started from scratch. Everybody understood LWS must be compatible with Solid [src: raw/meetings/2026_10_07.md].
- Patch: LWS will use another patch format, "LWS JSON Patch", and does not forbid other patches, so SPARQL Update can still be used [src: raw/meetings/2026_10_07.md].
- Authorization: the LWS authorization system allows the use of both WAC and ACP [src: raw/meetings/2026_10_07.md]. See [Access control](access-control.md).
- SolidOS: expected to survive; it works with the Solid part and may need to use new LWS things, such as DID authentication and other authorisations [src: raw/meetings/2026_10_07.md]. See [Authentication](authentication.md).
- Implementations: a pull request in CSS made LWS Solid-compatible (2026-10-07) [src: raw/meetings/2026_10_07.md]; it was implemented in Pivot with two usability patches and works with SolidOS (2026-11-04) [src: raw/meetings/2026_11_04.md]; a test server runs a branch reported to pass all LWS tests (2026-11-11) [src: raw/meetings/2026_11_11.md]. A JSS plugin passed about 97% of the LWS test suite (2026-11-04) [src: raw/meetings/2026_11_04.md].
- A grant milestone covers testing SolidOS against LWS (2026-10-14, as stated in a meeting) [src: raw/meetings/2026_10_14.md].
- A contributor paused work on a CSS account creator to avoid duplicating what LWS will provide (2026-11-11) [src: raw/meetings/2026_11_11.md].

## History

- 2026-10-07: explanation of LWS, patch formats and compatibility [src: raw/meetings/2026_10_07.md].
- 2026-10-14: a maintainer working with the LWS port in CSS [src: raw/meetings/2026_10_14.md].
- 2026-11-04: LWS in Pivot and a JSS plugin [src: raw/meetings/2026_11_04.md].

## Related

[Solid standards](solid-standard.md), [Community Solid Server](css.md), [Pivot](pivot.md), [JavaScript Solid Server](jss.md), [Access control](access-control.md), [Authentication](authentication.md).
