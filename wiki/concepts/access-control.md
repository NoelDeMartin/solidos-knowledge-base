---
type: concept
title: Access control
description: The access control standards (Web Access Control and Access Control Policy) that decide who may read or change a resource.
sources:
  - resource: ../../raw/docs/specs/acp-specification.html
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_08_12.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_12_02.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#AccessControl
---

# Access control

Access control decides who may do what with a [Resource](resource.md). The concept's human-written definition is "the access control policy standard"; in the sources two standards are involved: Web Access Control (WAC, with ACL files) and Access Control Policy (ACP) [src: raw/docs/specs/solid-protocol-0.11.0.html] [src: raw/docs/specs/acp-specification.html].

## Names

"Access control"; altLabels "ACP", "Access control policy", "Access Control Policy Language". In meetings "ACL" and "WAC" are also used for the Web Access Control side [src: raw/meetings/2026_08_12.md].

## What the sources say

- Protocol: servers must conform to WAC, ACP or both; clients must conform to whichever is named (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. The WAC ACL is an auxiliary resource discovered through the `acl` link relation (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- ACP: the specification is an Editor's Draft dated 2022-09-29 (header; the file was retrieved on 2026-12-16, which is not its date). It defines the Access Control Policy Language, "a language for describing, controlling, and granting access to resources", and says it is still subject to change [src: raw/docs/specs/acp-specification.html].
- ACL handling in SolidOS: when a resource is deleted the server deletes it, then its ACL, then its meta file, so client code for this was likely to be removed (2026-08-12) [src: raw/meetings/2026_08_12.md].
- Sharing versus access control: a maintainer argued that sharing (creating a link) and access control (permissions) should be two separate concepts in the UI (2026-08-12) [src: raw/meetings/2026_08_12.md].
- Access modes in the SolidOS sharing UI (2026-12-02): owner is read, write and control; editor is read and append; submitter is append only; viewer is read only. Other combinations require editing the ACL by hand. The UI is a simplification [src: raw/meetings/2026_12_02.md].
- Owner: per the specification the pod owner always has control even if not listed in the ACL, so the owner field must be editable (2026-10-07) [src: raw/meetings/2026_10_07.md]. In 2026-12-02 "owner" was said to be used for two things: the pod owner and any WebID with control on the ACL [src: raw/meetings/2026_12_02.md].
- The sharing pane is the WAC authorizations editor (2026-06-03) [src: raw/meetings/2026_06_03.md]. The grant work plans a sharing dialog with folder-only and contents-only permissions on containers (2026) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- LWS: its new authorization system allows both WAC and ACP (2026-10-07) [src: raw/meetings/2026_10_07.md]. See [Linked Web Storage](lws.md).
- Old interface: the legacy guide describes managing trusted applications as an allowlist on the Preferences page (old interface, legacy guide) [src: raw/user-guide-legacy/README.md]. Not documented for the new interface.
- ACP in SolidOS: not documented; only WAC is used in the sources about the sharing pane.

## History

- 2026-08-12: sharing versus ACL distinction raised; ACL deletion left to the server [src: raw/meetings/2026_08_12.md].
- 2026-10-07: owner and ACL specification point; LWS authorization explained [src: raw/meetings/2026_10_07.md].
- 2026-12-02: managed-access (sharing) design and access-level semantics discussed [src: raw/meetings/2026_12_02.md].

## Related

[Solid standards](solid-standard.md), [Resource](resource.md), [Container](container.md), [WebID](webid.md), [Linked Web Storage](lws.md), [Authentication](authentication.md).
