---
type: concept
title: Solid standards
description: Specifications of the Solid ecosystem that SolidOS implements or relies on, such as the Solid Protocol, authentication and access control.
sources:
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/specs/acp-specification.html
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/meetings/2023_04_19.md
  - resource: ../../raw/meetings/2026_10_07.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidStandard
---

# Solid standards

This is a grouping concept for the specifications SolidOS implements or relies on. It has no content of its own; the concepts below carry the detail.

## Names

Preferred label "Solid standards"; altLabels "Solid standard", "Solid Protocol", "Solid specification", "Solid spec". "Solid Protocol" and "specification" are used in the stack README [src: raw/docs/solidos/README.md]; the plural label itself has no exact hit.

## What the sources say

- Solid Protocol: the snapshot held here is version 0.11.0, a Draft Community Group Report dated 2024-05-12, "not a W3C Standard". It covers storages, containers and resources, reading, writing and deleting, patching with N3 patches, WebID, authentication (Solid-OIDC) and authorization (WAC, ACP) [src: raw/docs/specs/solid-protocol-0.11.0.html]. The stack README links to the in-progress protocol and to older specifications that are "outdated but still in use" with NSS [src: raw/docs/solidos/README.md].
- Access Control Policy (ACP): an Editor's Draft dated 2022-09-29, defining a language for describing, controlling and granting access [src: raw/docs/specs/acp-specification.html].
- Conventions: the data shapes the databrowser writes (profile, address book, chat, meeting) are SolidOS conventions, not part of these standards (mixed interface) [src: raw/docs/solid-panes/docs/conventions.md].
- Not yet a standard: Solid was never approved by W3C; the LWS working group starts from scratch and is in its first phase (2026-10-07) [src: raw/meetings/2026_10_07.md]. See [Linked Web Storage](lws.md).
- In 2023-04-19 a spec update from 0.9 to 0.10 was postponed on the agenda [src: raw/meetings/2023_04_19.md].

## Children in this wiki

| Concept | Role |
|---|---|
| [Pod](pod.md) | storage in the protocol |
| [Container](container.md) | container resource |
| [Resource](resource.md) | target of an HTTP request |
| [WebID](webid.md) | agent identifier |
| [Authentication](authentication.md) | Solid-OIDC |
| [Access control](access-control.md) | WAC and ACP |
| [Type index](type-index.md) | profile registry of data locations |
| [Linked Web Storage](lws.md) | emerging standard |

## Related

[Solid server](solid-server.md).
