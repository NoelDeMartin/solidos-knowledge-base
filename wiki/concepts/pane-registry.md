---
type: concept
title: Pane registry
description: Index that holds all loaded panes, whether statically or dynamically loaded.
sources:
  - resource: ../../raw/docs/pane-registry/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone2k.html
  - resource: ../../raw/meetings/2026_09_23.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#PaneRegistry
---

# Pane registry

The pane registry is "an index to hold all loaded solid panes, whether statically or dynamically loaded" [src: raw/docs/pane-registry/README.md].

## Names

Pane registry (prefLabel), `pane-registry` (the repository and package), `paneRegistry` (taxonomy altLabel).

## What the sources say

- It is where any pane inserts itself or is inserted. In the standard setup there is one place in solid-panes (`registerPanes.js`) where the normal panes are loaded into it; other apps and pane developers can add their own [src: raw/docs/pane-registry/README.md].
- The README hopes for "panes dynamically loaded according to user configuration preferences". Dynamic loading itself is covered on [Dynamic panes](dynamic-panes.md) [src: raw/docs/pane-registry/README.md].
- The repository README says its tests give 100% coverage and lists registration and lookup (by name) tests [src: raw/docs/pane-registry/README.md].
- mashlib compiles pane-registry together with solid-logic, solid-ui and solid-panes into `mashlib.js`; the registry is exported through the `pane-registry` global [src: raw/docs/mashlib/README.md].
- The 2026 profile-pane milestone says mobile behaviour used the environment layout configuration provided by the pane-registry and mashlib (new interface, 2026-05) [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].
- A 2026-11-25 meeting says that with dynamic panes, registering a pane is implementing the interface (name, icon, label, render) and registering it with the pane registry, at compile time or runtime; a server operator can choose which panes go into the registry [src: raw/meetings/2026_11_25.md].

## History

- 2019-11-24: mashlib 1.2.0 notes point to pane-registry 2.0.0, which introduced a context object for views [src: raw/releases/mashlib.md].
- 2026-09-23: a maintainer reported the new solid-logic, solid-ui and pane-registry in staging [src: raw/meetings/2026_09_23.md].
- The README's latest commit date is 2025-11-18 [src: raw/docs/pane-registry/README.md].

## Related

[Pane](pane.md), [Pane selection](pane-selection.md), [Dynamic panes](dynamic-panes.md), [solid-panes](solid-panes.md), [Mashlib](mashlib.md)
