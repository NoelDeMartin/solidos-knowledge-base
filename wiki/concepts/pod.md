---
type: concept
title: Pod
description: A Solid Pod is where a user's data and resources are stored; the solidos README calls it a personal data store provisioned together with a WebID, and the legacy guide (old interface) describes using SolidOS to browse and maintain it.
sources:
  - resource: ../../raw/docs/solidos/README.md
    id: solidos-readme
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: data-conventions
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/meetings/2022_09_21.md
    id: 2022-09-21
  - resource: ../../raw/meetings/2023_11_15.md
    id: 2023-11-15
  - resource: ../../raw/meetings/2026_05_06.md
    id: 2026-05-06
  - resource: ../../raw/meetings/2026_07_29.md
    id: 2026-07-29
  - resource: ../../raw/meetings/2026_09_09.md
    id: 2026-09-09
  - resource: ../../raw/meetings/2026_09_16.md
    id: 2026-09-16
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Pod
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# Pod

## Definition
The `solidos` README says users get into the Solid ecosystem once they create a WebID and provision their own personal data store, "often called a 'Pod'"; SolidOS then helps them navigate the ecosystem. [src: raw/docs/solidos/README.md] The legacy guide (old interface) speaks of data stored within Solid Pods and says SolidOS can be used to browse and maintain the data within the Pod. [src: raw/user-guide-legacy/README.md]

- **Profile link (data conventions):** a WebID profile links to the Pod with `solid:account` and `pim:storage`, and to its inbox with `ldp:inbox`. See [Data conventions](../analyses/data-conventions.md). [src: raw/docs/solid-panes/docs/conventions.md]
- **Providers (README):** a Pod can be taken at solidcommunity.net or another provider; the README also offers a test Pod for trying SolidOS. [src: raw/docs/solidos/README.md]
- **Legacy guide (old interface), access:** a Pod is accessed by opening its root URL (for example `https://suser.solidcommunity.net`) in a web browser, which shows the public data in the Pod. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface), contents:** folders and data resources are created, viewed and deleted within a Pod, subject to the user’s permissions. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface), account:** deleting a Solid account deletes the Pod’s data, which cannot be restored; the workflow depends on the Solid server. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface), other people’s Pods:** to view another person’s Pod, its origin must be added as a trusted app on the user’s own profile. [src: raw/user-guide-legacy/README.md]

The 2026-11 meeting and the source-pane README do not define Pod. Whether the new interface changes anything about how Pods are presented is not documented. The alternative label “Personal Online Data” is not supported by the raw sources.

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-09-21:** an XSS concern was raised about uploaded HTML or JS files; it matters only if pods share a domain, so per-pod subdomains or disallowing JS were suggested. [src: raw/meetings/2022_09_21.md]
- **2023-11-15:** one identity can have multiple pods in CSS 7. [src: raw/meetings/2023_11_15.md]
- **2026-05-06:** a private pod root without a profile URL gives an error rather than a landing page; the team weighed this against revealing which URLs exist (403 versus 404) and made no decision. [src: raw/meetings/2026_05_06.md]
- **2026-07-29:** the navbar shows "Home" and the pod name on your own profile, and on someone else's profile their WebID and a "Go back to your Pod" button; viewing another user's pod should be read-only. [src: raw/meetings/2026_07_29.md]
- **2026-09-09, 2026-09-16:** users broke pods by deleting the profile-card OIDC issuer triple; a guard was added in Pivot and a CSS component and PR now refuse WebID or issuer deletion. [src: raw/meetings/2026_09_09.md] [src: raw/meetings/2026_09_16.md]
- **2026-11-04:** by default a pod on solidcommunity.net is viewable, and the team wants users told about this at pod creation. [src: raw/meetings/2026_11_04.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Storage](storage.md).
Also known as: Solid Pod; Personal Online Data

## Source map
- `raw/docs/solidos/README.md` — Introduces the Pod as a personal data store provisioned with a WebID. [src: raw/docs/solidos/README.md]
- `raw/docs/solid-panes/docs/conventions.md` — Shows how a profile links to its Pod and inbox. [src: raw/docs/solid-panes/docs/conventions.md]- `raw/user-guide-legacy/README.md` — The guide describes accessing data stored in a Solid Pod and browsing its resources. [src: raw/user-guide-legacy/README.md]
