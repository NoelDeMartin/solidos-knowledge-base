---
type: concept
title: mashlib
description: mashlib is the library (`mashlib.js`) that compiles solid-logic, pane-registry, solid-ui and solid-panes and powers the SolidOS Databrowser; in the 2026-11 meeting it is also a versioned release on top of which pane changes are made.
sources:
  - resource: ../../raw/docs/mashlib/README.md
    id: mashlib-readme
  - resource: ../../raw/docs/solidos/README.md
    id: solidos-readme
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
    id: release-howto
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/meetings/2021_11_10.md
    id: 2021-11-10
  - resource: ../../raw/meetings/2022_01_05.md
    id: 2022-01-05
  - resource: ../../raw/meetings/2022_03_16.md
    id: 2022-03-16
  - resource: ../../raw/meetings/2022_04_06.md
    id: 2022-04-06
  - resource: ../../raw/meetings/2022_11_23.md
    id: 2022-11-23
  - resource: ../../raw/meetings/2023_03_01.md
    id: 2023-03-01
  - resource: ../../raw/meetings/2024_04_03.md
    id: 2024-04-03
  - resource: ../../raw/meetings/2025_02_05.md
    id: 2025-02-05
  - resource: ../../raw/meetings/2026_02_25.md
    id: 2026-02-25
  - resource: ../../raw/meetings/2026_04_01.md
    id: 2026-04-01
  - resource: ../../raw/meetings/2026_08_26.md
    id: 2026-08-26
  - resource: ../../raw/meetings/2026_11_04.md
    id: 2026-11-04
  - resource: ../../raw/meetings/2026_11_18.md
    id: 2026-11-18
  - resource: ../../raw/meetings/2026_12_16.md
    id: 2026-12-16
  - resource: ../../raw/releases/mashlib.md
    id: mashlib-releases
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Mashlib
x-solidos-status: current
x-solidos-scope:
  versions: "latest release v3.1.2 (2026-11-23) per the GitHub release list; README version not stated"
  period: "2026-11"
  interface: mixed
---
# mashlib

## Definition
The mashlib README defines mashlib as "a solid-compatible code library of application-level functionality for the world of Solid", which compiles solid-logic, pane-registry, solid-ui and solid-panes into `mashlib.js`. [src: raw/docs/mashlib/README.md]

- **Uses:** one major use is as a "databrowser" for a personal data store. It backs the SolidOS Databrowser Frontend (the frontend of Solid servers such as solidcommunity.net), the stand-alone SolidOS Databrowser Webapp (`static/browse.html`) and the SolidOS Data-Kitchen desktop app, and can be added directly to an app as `mashlib.js`. [src: raw/docs/mashlib/README.md]
- **Names:** the `solidos` README says SolidOS is also known as Data Browser or Databrowser and at times as mashlib, depending on which flavour is meant. [src: raw/docs/solidos/README.md]
- **Databrowser mechanism:** the server returns a placeholder `databrowser.html` that loads `mashlib.js`, which re-requests the data in data formats and renders an editable, live view; the documented limitation is browser cross-domain restrictions. [src: raw/docs/mashlib/README.md]
- **Globals:** `SolidLogic` (solid-logic), `UI` (solid-ui), `panes` (solid-panes) and `$rdf`; old paths such as `UI.store`, `panes.UI.store` and `UI.authn.currentUser()` no longer work. See [Authentication and fetching](../analyses/authentication-and-fetching.md). [src: raw/docs/mashlib/README.md]
- **Development:** webpack has two resolution modes: `package` (default, resolves solid-ui and solid-panes from `node_modules`) and `workspace` (opt-in, resolves from sibling workspace trees; `npm run build:workspace`, `watch:workspace`, `start:workspace`). [src: raw/docs/mashlib/README.md]
- **Release:** in the automated release, mashlib is released after solid-panes, once `solid-panes@<version>` appears on npm. See [Release process](../analyses/release-process.md). [src: raw/docs/solidos/RELEASE-HOWTO.md]

Meeting, 2026-11 (new interface):

- **Release:** a maintainer reports having published mashlib "3.7.2"; the GitHub release list has no 3.7.2 and its latest release is v3.1.2 (2026-11-23), so the notes most likely mean 3.1.2 (inference). See [mashlib releases](../analyses/mashlib-releases.md). [src: raw/meetings/2026_11_25.md] [src: raw/releases/mashlib.md]
- **Publishing process:** the maintainer had to publish the folder pane and then the solid panes, waiting for an npm approval of 5–10 minutes after each, before publishing mashlib. [src: raw/meetings/2026_11_25.md]
- **Dynamic panes:** a contributor says a pull request and a patch for mashlib exist that implement pane registration in 10–20 lines, and that one pane can be changed on top of the existing mashlib (his demo added a calendar view button to Solid meetings). [src: raw/meetings/2026_11_25.md]
- **Release planning:** a dependency-update release is to be a dedicated mashlib release without features, and the next release is 3.2.0, "theoretically for mashlib—to be confirmed". [src: raw/meetings/2026_11_25.md]
- **Repositories:** a maintainer notes that mashlib involves many repositories rather than one; the README lists four. [src: raw/meetings/2026_11_25.md] [src: raw/docs/mashlib/README.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2021-11-10:** the new mashlib was judged ready for production and the team agreed to push it. [src: raw/meetings/2021_11_10.md]
- **2022-01-05:** the header moved from mashlib into solid-ui and solid-panes. [src: raw/meetings/2022_01_05.md]
- **2022-03-16:** a new mashlib without node-sass, with authentication code moved to solid-logic, went to the test server. [src: raw/meetings/2022_03_16.md]
- **2022-04-06:** mashlib 1.8.1 was released with issue pane fixes. [src: raw/meetings/2022_04_06.md]
- **2022-11-23:** mashlib 1.8.5 was published (each pane redone) and bundled in NSS 5.7.4, installed on solidcommunity, solidweb and inrupt.net. [src: raw/meetings/2022_11_23.md]
- **2023-03-01:** mashlib 1.8.7, with JSON-LD kept at the old version after an upgrade broke solid-logic and solid-ui tests. [src: raw/meetings/2023_03_01.md]
- **2024-04-03:** mashlib 1.8.10 was published. [src: raw/meetings/2024_04_03.md]
- **2025-02-05:** mashlib 1.10.3 was released; it renders private HTML on CSS servers in the human-readable pane. [src: raw/meetings/2025_02_05.md]
- **2026-02-25:** mashlib 2.1.3 ran on solidcommunity.net. [src: raw/meetings/2026_02_25.md]
- **2026-04-01:** mashlib 2.1.5 was released with the profile-edit and address-book milestones. [src: raw/meetings/2026_04_01.md]
- **2026-08-26:** mashlib 2.3.2 worked with the new authentication library and pre-release 2.3.3-0 fixed login with non-public routes; the publish target is written both as "2.3.3" and "3.3.3" in the notes. [src: raw/meetings/2026_08_26.md]
- **2026-11-04, 2026-11-18:** the next release was planned as the minor version 3.1.0 with the new layout; on 2026-11-18 a team member said 3.1.0 had been published the day before but staging was not updated yet; the GitHub release is dated 2026-11-16, followed by 3.1.1 (2026-11-18) and 3.1.2 (2026-11-23). [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_11_18.md]
- **2026-11-25:** a maintainer reported having published mashlib "3.7.2"; this is most likely 3.1.2 (published 2026-11-23, see [mashlib releases](../analyses/mashlib-releases.md)), and the next planned release is 3.2.0. [src: raw/meetings/2026_11_25.md]
- **2026-12-16:** automated deployment of the latest mashlib on push to main or npm prerelease was agreed for the Azure test container. [src: raw/meetings/2026_12_16.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Pane](pane.md).
## Source map
- `raw/docs/mashlib/README.md` — Defines mashlib, lists the compiled repositories, uses, globals and webpack modes. [src: raw/docs/mashlib/README.md]
- `raw/docs/solidos/README.md` — Says mashlib is one of the names for SolidOS and lists it in the stack. [src: raw/docs/solidos/README.md]
- `raw/docs/solidos/RELEASE-HOWTO.md` — Places mashlib after solid-panes in the release order. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- `raw/meetings/2026_11_25.md` — The meeting reports that mashlib "3.7.2" was published (probably 3.1.2) and says a pull request and patch for dynamic pane registration exist for mashlib. [src: raw/meetings/2026_11_25.md]
- `raw/releases/mashlib.md` — The GitHub release list: tags, publication dates and notes; the authority for when a version was published. [src: raw/releases/mashlib.md]
