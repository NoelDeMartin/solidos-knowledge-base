---
type: concept
title: Pin
description: Proposed action to pin files, containers and trackers into a public or private index.
sources:
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pin
---

# Pin

A "Pin" action in the three-dot menu that opens a modal for pinning a resource to public or private lists and followed community indexes. Thin concept: one meeting documents it. Version pinning in release documents is a different thing and is not covered here.

## Names

Preferred label "Pin"; alternative labels "Pinning", "Pin to index". The meeting also calls it "type index pinning" [src: raw/meetings/2026_12_16.md]. New interface (proposed); not in the old interface (not documented).

## What the sources say

- Public or private discoverability would apply to any resource (files, containers, trackers), not only contacts or specific panes [src: raw/meetings/2026_12_16.md].
- An existing widget with two checkboxes (link privately, link publicly) could be changed to also add resources to community type indexes; only panes using `index.ttl` currently add type indexes [src: raw/meetings/2026_12_16.md].
- "Pin" was suggested over "favorite" or "like"; the modal lists public and private lists and followed communities, with type-ahead, and shows globe or lock indicators so a private resource is not pinned to a public dashboard [src: raw/meetings/2026_12_16.md].
- The first version reuses existing SolidOS features; advanced community and customisation features are deferred to tickets [src: raw/meetings/2026_12_16.md].
- Status: decided on 2026-12-16 as an action to add; tickets and a first version were still to be created (not implemented in the sources).

## History

- 2026-12-16: decision to add a Pin action to the three-dot menu [src: raw/meetings/2026_12_16.md].

## Related

[Three-dot menu](file-actions-menu.md), [Type index](type-index.md), [Dashboard](dashboard.md), [Delete](delete.md).
