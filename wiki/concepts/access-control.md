---
type: concept
title: Access control
description: Access control in the sources is the permissions on folders and data resources: the legacy guide (old interface) lists read, create, update and delete, and the 2026-11 meeting mentions ACP levels.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/user-guide-legacy/views/sharing/userguide.md
    id: legacy-sharing-view
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
  - resource: ../../raw/docs/mashlib/README.md
    id: mashlib-readme
  - resource: ../../raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md
    id: private-resources
  - resource: ../../raw/meetings/2022_04_06.md
    id: 2022-04-06
  - resource: ../../raw/meetings/2022_09_28.md
    id: 2022-09-28
  - resource: ../../raw/meetings/2023_01_11.md
    id: 2023-01-11
  - resource: ../../raw/meetings/2023_05_24.md
    id: 2023-05-24
  - resource: ../../raw/meetings/2023_11_22.md
    id: 2023-11-22
  - resource: ../../raw/meetings/2025_02_19.md
    id: 2025-02-19
  - resource: ../../raw/meetings/2026_10_07.md
    id: 2026-10-07
  - resource: ../../raw/meetings/2026_12_02.md
    id: 2026-12-02
  - resource: ../../raw/docs/specs/acp-specification.html
    id: acp-specification
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
    id: layout-and-file-explorer
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#AccessControl
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Access control

## Definition
The legacy guide (old interface) says Solid lets a user control who can access folders and data resources within their Pod and what permission they have: read, create, update and/or delete. [src: raw/user-guide-legacy/views/sharing/userguide.md]

- **Legacy sharing groups (old interface):** permissions are shown per group (Owners, Editors, Posters, Submitters, Viewers), and by default a resource inherits the permissions of its parent folder. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- **Legacy grantees (old interface):** access can go to specific users, groups, bots, authenticated agents, trusted applications or everyone. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- **Meeting, 2026-11 (new interface):** the Sharing pane notes mention “different acp levels”, a community discussion on ownership (a state can sometimes also be an owner), keeping the owner (“owner lock and owner - keep owner”), and renaming roles (Poster to Commenter, Submitter to Appender, Owner Lock to Admin). The meeting does not expand “ACP”; per the Solid Community Group specification it stands for **Access Control Policy** (see below). [src: raw/meetings/2026_11_25.md] [src: raw/docs/specs/acp-specification.html]
- **Open in the meeting:** “Showing folders and files based on permissions, what did we decide” is listed as a question without a recorded answer. [src: raw/meetings/2026_11_25.md]
- **solid-panes README (mixed interface):** the Sharing pane is described as a way "to control the Access Control Lists for any object or folder". [src: raw/docs/solid-panes/README.md]
- **Code (mashlib README):** the ACL helpers `setACLUserPublic` and `fetchACLRel` moved from solid-ui to `solid-logic/src/acl/aclLogic.ts`. [src: raw/docs/mashlib/README.md]
- **Private sites (developer docs):** an app can mark a site as `noAuth`, and the user is then treated as already logged in there; see [Authentication and fetching](../analyses/authentication-and-fetching.md). [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]

- **ACP (specification):** the Access Control Policy Language (ACP) is "a language for describing, controlling, and granting access to resources", published as a Solid Community Group Editor's Draft dated 2022-09-29 (not a W3C endorsement, still subject to change). It defines Access Control Resources, Access Controls, Policies and Matchers, which connect to allowed and denied access modes and are resolved against a context graph (who requests access, with which client and identity provider) to produce the granted access modes. The meetings place ACP next to WAC: most servers use WAC, ESS uses ACP, and ACP has a deny concept (2022-04-06, 2022-09-28 below). [src: raw/docs/specs/acp-specification.html]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-04-06:** apps should support both WAC and ACP; most servers use WAC and ESS uses ACP. [src: raw/meetings/2022_04_06.md]
- **2022-09-28:** a maintainer explored differences between WAC and ACP (ACP has deny) and said one source of truth per pod is needed. [src: raw/meetings/2022_09_28.md]
- **2023-01-11:** a server using ACP advertises WAC headers, so an app should show "ACP is not implemented". [src: raw/meetings/2023_01_11.md]
- **2023-05-24:** a 401 means not authenticated, a 403 means an ACL problem. [src: raw/meetings/2023_05_24.md]
- **2023-11-22:** append-only permission lets new documents be created, via an NSS fix. [src: raw/meetings/2023_11_22.md]
- **2025-02-19:** the NSS to CSS migration left legacy ACL problems: `acl:defaultForNew` used instead of `acl:default` and a missing `acl:Authorization` in some `profile/card.acl`. [src: raw/meetings/2025_02_19.md]
- **2026-10-07:** the pod owner always has control even if not listed in the ACL, so the owner field must be editable; ACLs use relative URLs. [src: raw/meetings/2026_10_07.md]
- **2026-12-02:** SolidOS sharing simplifies read/write/append/control and other combinations need manual `.acl` editing; the notes give two different mappings of "editor". [src: raw/meetings/2026_12_02.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Sharing pane](sharing-pane.md).
Also known as: ACP (Access Control Policy; named in the new-interface meeting notes and defined in the ACP specification)

## Source map
- `raw/docs/specs/acp-specification.html` — The Solid Community Group ACP Editor's Draft that defines the Access Control Policy Language. [src: raw/docs/specs/acp-specification.html]
- `raw/meetings/2026_11_25.md` — The meeting’s Sharing pane discussion refers to ACP levels and role-name changes. [src: raw/meetings/2026_11_25.md]
- `raw/user-guide-legacy/views/sharing/userguide.md` — The legacy guide describes access permissions and sharing groups for resources. [src: raw/user-guide-legacy/views/sharing/userguide.md]
- `raw/docs/solid-panes/README.md` — Says the Sharing pane controls Access Control Lists. [src: raw/docs/solid-panes/README.md]
- `raw/docs/mashlib/README.md` — Records where the ACL helper functions now live. [src: raw/docs/mashlib/README.md]
- `raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md` — Describes `noAuth` private sites. [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]
