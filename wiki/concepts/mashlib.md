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
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Mashlib
x-solidos-status: current
x-solidos-scope:
  versions: "mashlib 3.7.2 published per the 2026-11 meeting; README version not stated"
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

- **Release:** a maintainer reports having published mashlib 3.7.2. [src: raw/meetings/2026_11_25.md]
- **Publishing process:** the maintainer had to publish the folder pane and then the solid panes, waiting for an npm approval of 5–10 minutes after each, before publishing mashlib. [src: raw/meetings/2026_11_25.md]
- **Dynamic panes:** a contributor says a pull request and a patch for mashlib exist that implement pane registration in 10–20 lines, and that one pane can be changed on top of the existing mashlib (his demo added a calendar view button to Solid meetings). [src: raw/meetings/2026_11_25.md]
- **Release planning:** a dependency-update release is to be a dedicated mashlib release without features, and the next release is 3.2.0, "theoretically for mashlib—to be confirmed". [src: raw/meetings/2026_11_25.md]
- **Repositories:** a maintainer notes that mashlib involves many repositories rather than one; the README lists four. [src: raw/meetings/2026_11_25.md] [src: raw/docs/mashlib/README.md]

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Pane](pane.md).
## Source map
- `raw/docs/mashlib/README.md` — Defines mashlib, lists the compiled repositories, uses, globals and webpack modes. [src: raw/docs/mashlib/README.md]
- `raw/docs/solidos/README.md` — Says mashlib is one of the names for SolidOS and lists it in the stack. [src: raw/docs/solidos/README.md]
- `raw/docs/solidos/RELEASE-HOWTO.md` — Places mashlib after solid-panes in the release order. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- `raw/meetings/2026_11_25.md` — The meeting reports that mashlib 3.7.2 was published and says a pull request and patch for dynamic pane registration exist for mashlib. [src: raw/meetings/2026_11_25.md]
