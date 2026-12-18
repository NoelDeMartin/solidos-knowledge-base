---
type: concept
title: Container
description: A container resource is a hierarchical collection of resources that contains other resources, including containers.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/docs/folder-pane/README.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_12_02.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Container
---

# Container

A container resource is "a hierarchical collection of resources that contains other resources, including containers" (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. The root of a [Pod](pod.md) is its storage root container [src: raw/docs/specs/solid-protocol-0.11.0.html].

## Names

- "Container"; altLabels "container resource", "LDP container", "Folder".
- "Folder" is the user-facing word in the old interface (legacy guide) [src: raw/user-guide-legacy/README.md] and in the folder pane README, which describes a folder browser [src: raw/docs/folder-pane/README.md]. "Folder pane" is a separate pane, not this concept.

## What the sources say

- Trailing slash: paths ending with a slash denote a container (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Containment: there is a 1-1 correspondence between containment triples and the path hierarchy, so resources are discoverable from a container and cannot be orphans; containers correspond to an LDP Basic Container (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Servers can include metadata about contained resources (type, size, modified time) in the container description (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Deleting: a DELETE on a container succeeds only if it is empty; otherwise the server answers 409 (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Data conventions: the databrowser's "Folder" tool creates an LDP container typed `ldp:BasicContainer`, `ldp:Container` and `ldp:Resource` with `ldp:contains` triples (mixed interface) [src: raw/docs/solid-panes/docs/conventions.md].
- In SolidOS a container is also a resource: a team note of 2026-06-03 states "A Container is a Resource" and lists container variants shown in the file explorer, such as a container with `index.ttl` or `index.html` (new interface work in progress) [src: raw/meetings/2026_06_03.md].
- Sharing: in the 2026-12-02 design discussion, access can be set on a folder separately from its contents [src: raw/meetings/2026_12_02.md]. See [Access control](access-control.md).
- Old interface: the legacy guide shows the Folder view as a tree and explains creating folders and uploading by drag and drop (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].

## Related

[Resource](resource.md), [Pod](pod.md), [Access control](access-control.md), [Solid standards](solid-standard.md).
