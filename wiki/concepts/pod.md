---
type: concept
title: Pod
description: Where a user's data is stored; created together with a WebID, and the profile links to it.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_09_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pod
---

# Pod

A Pod is where a user's data is stored. The stack README says you enter the Solid ecosystem "once you create a WebID and provision your own personal data store (often called a 'Pod')" [src: raw/docs/solidos/README.md]. The Solid Protocol calls the same thing a storage: "a space of URIs that affords agents controlled access to resources" (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].

## Names

- Preferred label "Pod"; altLabels "Solid Pod", "Pod storage", "Solid storage", "Personal Online Data", "Storage".
- The bare word "Storage" is shared with the [Storage menu item](storage-menu-item.md). Per the taxonomy scope note, this page covers "storage" as where data is kept; the menu entry the user clicks belongs to the menu item page. Where a sentence fits both, it is tagged Pod and listed as uncertain.
- "Your storage" is the old-interface menu label (legacy guide); it is a menu item, not the Pod itself [src: raw/user-guide-legacy/README.md].

## What the sources say

- Protocol: servers must provide one or more storages; the storage resource (`pim:Storage`) is the root container for all contained resources (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Discovery: servers advertise a storage with a Link header of type `http://www.w3.org/ns/pim/space#Storage`; clients can find a resource's storage by moving up the URI path hierarchy, or find it from a `pim:storage` relation in an RDF representation (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Ownership: a storage has at least one owner, set at provisioning time; a WebID in a storage does not imply that the WebID is the storage owner (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Deleting: a DELETE on a storage's root container gets a 405 response (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Link from the profile: the data conventions show a profile linking to its Pod with `solid:account` and `pim:storage` triples, and to an inbox with `ldp:inbox` (mixed interface) [src: raw/docs/solid-panes/docs/conventions.md]. See [WebID](webid.md).
- Pod context in the UI: the navigation code works out whose pod a page is in (owner, storages, the viewer's storages). The lookup is heuristic, and a pod without a `pim:Storage` triple in the profile cannot be recognised as the viewer's pod (mixed interface, doc commit dated 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- Viewing a pod (old interface, legacy guide): you navigate to the root URL of a Pod to see its public data, log in to see more, and may add further `space:storage` triples to your profile to see other storages [src: raw/user-guide-legacy/README.md].
- Not documented for the new interface: how a user adds another person's storage; only the legacy guide describes it.

## History

- 2026-09-16: a CSS component was added to stop a user deleting the profile triple that otherwise makes their pod inaccessible [src: raw/meetings/2026_09_16.md].

## Related

[Solid standards](solid-standard.md), [WebID](webid.md), [Container](container.md), [Resource](resource.md), [Storage menu item](storage-menu-item.md), [Solid server](solid-server.md), [Type index](type-index.md).
