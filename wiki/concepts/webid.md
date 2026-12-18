---
type: concept
title: WebID
description: The identity a user creates together with a Pod; the profile document returned when it is dereferenced holds the links to the Pod.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/meetings/2026_09_09.md
  - resource: ../../raw/meetings/2026_09_16.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_11.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#WebID
---

# WebID

A WebID is an HTTP URI denoting an agent, for example a person, organisation or software. When it is dereferenced, the server returns a WebID Profile as an RDF document, and WebIDs are "the primary identifier for users and applications" (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. The stack README says a user gets into the ecosystem by creating a WebID and a [Pod](pod.md) [src: raw/docs/solidos/README.md].

## Names

"WebID"; altLabels "Web ID", "web-id", "WebID profile".

## What the sources say

- Profile content: the data conventions show a profile document with `foaf:primaryTopic`, the person typed `foaf:Person`, links to the pod (`pim:storage`, `solid:account`), the inbox, a preferences file and type indexes (mixed interface) [src: raw/docs/solid-panes/docs/conventions.md]. See [Type index](type-index.md).
- Privacy: what a WebID profile exposes (for example storage, inbox) is the choice of whoever controls the WebID (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- Authentication: the protocol's current recommendation is Solid-OIDC; WebID-TLS was the initial mechanism (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. See [Authentication](authentication.md).
- In SolidOS code, `authn.currentUser()` answers whether the user should have access to a resource, while the session's `info.webId` answers whether the user is logged in [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md].
- Navigation: a URL ending in `#me` is treated as a profile page and opens the profile pane; any other URL, including the document that holds a WebID, opens as an ordinary resource or container (mixed interface, doc commit dated 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- Showing the logged-in WebID: on 2026-11-11 a hover showing the logged-in user's WebID was agreed as a change [src: raw/meetings/2026_11_11.md].

## History

- 2026-09-09: a guard was added in Pivot because users could delete or patch the profile triple naming their OIDC provider and then could no longer log in [src: raw/meetings/2026_09_09.md].
- 2026-09-16: the same protection was implemented as a component for CSS [src: raw/meetings/2026_09_16.md].
- 2026-11-04: a WebID recovery page in a new CSS version: it creates a new WebID, and the old data is lost if the old profile is unreadable [src: raw/meetings/2026_11_04.md].

## Related

[Pod](pod.md), [Authentication](authentication.md), [Type index](type-index.md), [Community Solid Server](css.md), [Pivot](pivot.md), [Solid standards](solid-standard.md).
