---
type: concept
title: Resource
description: A resource is the target of an HTTP request identified by a URI.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/source-pane/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_08_12.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Resource
---

# Resource

A resource is "the target of an HTTP request identified by a URI" (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. A [Container](container.md) is a kind of resource.

## Names

"Resource"; altLabels "Data resource" and "File". The bare word "file" is too generic to tag as this concept; in the old interface the guide speaks of "folder and data resources" [src: raw/user-guide-legacy/README.md].

## What the sources say

- Type from the URI: when creating resources, servers can decide the type from the URI path ending (a trailing slash means a container) (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Auxiliary resources: servers must support auxiliary resources, which carry descriptive metadata or authorization conditions for a subject resource; the protocol defines Web Access Control and Description Resource types. When the subject resource is deleted its auxiliary resources are deleted too (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. See [Access control](access-control.md).
- Deleting in SolidOS (2026-08-12): a maintainer stated that the server deletes the resource, then its ACL, then its meta file, and that meta and ACL are not shown in containers; the team planned to remove client-side ACL deletion code pending a check [src: raw/meetings/2026_08_12.md].
- Representations (2026-06-03): a resource selected in the file explorer offers human-readable representations chosen by content type, and app-type representations driven by `index.ttl` [src: raw/meetings/2026_06_03.md].
- Panes receive the shared store and the resource URI; the source pane treats JavaScript files as source even when a server mistypes them as an LDP container (new interface, source-pane README) [src: raw/docs/source-pane/README.md].
- Navigation: direct resource URLs use `getRelevantPanes` to choose the full-page view (mixed interface, doc commit dated 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].

## Related

[Container](container.md), [Pod](pod.md), [Access control](access-control.md), [Solid standards](solid-standard.md).
