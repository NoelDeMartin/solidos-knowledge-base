---
type: concept
title: Data-Kitchen
description: Flavour of SolidOS that is a stand-alone desktop app which imports mashlib.js.
sources:
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/project-pod/SolidOSNorthStar.html
  - resource: ../../raw/meetings/2026_05_26.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/meetings/2022_10_19.md
  - resource: ../../raw/meetings/2022_03_02.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#DataKitchen
---

# Data-Kitchen

Data-Kitchen is the desktop flavour of SolidOS: a stand-alone app that uses `mashlib.js` as a direct import in its source code [src: raw/docs/mashlib/README.md]. It lives in the repository `solidos/data-kitchen` [src: raw/docs/solidos/README.md].

## Names

Data-Kitchen (prefLabel), "SolidOS Data-Kitchen" (README), "Data Kitchen" (meetings), "DataKitchen" [src: raw/docs/mashlib/README.md] [src: raw/meetings/2026_05_26.md].

## What the sources say

- The README lists it as "the SolidOS Data-Kitchen - a stand-alone desktop app" [src: raw/docs/solidos/README.md].
- The vision document calls the native app "Data Kitchen" and wants it to work local-first on the file system (vision, file header 2022-04-15) [src: raw/docs/project-pod/SolidOSNorthStar.html].
- A 2026-05-26 demo showed it running locally through Electron or in a browser; the browser version can be hosted remotely, one limitation being feed functionality that needs a proxy, and a deployment inside a pod can discover that pod's storage [src: raw/meetings/2026_05_26.md].
- Whether it adopts the new (2026) SolidOS interface is not documented.

## History

- 2022-03-02: a contributor noted that the then-current way of using Data Kitchen was not compliant with OIDC [src: raw/meetings/2022_03_02.md].
- 2022-10-19: work on help pages for Data-Kitchen with a content-manager frontend was reported [src: raw/meetings/2022_10_19.md].
- 2026-05-26: architecture demo (above) [src: raw/meetings/2026_05_26.md].
- 2026-11-11: the team suggested a contributor look at the sharing pane built for Data Kitchen before restarting sharing work [src: raw/meetings/2026_11_11.md].

## Related

[Solid Desktop App](solid-desktop-app.md), [SolidOS](solidos.md), [Mashlib](mashlib.md), [Manage access](manage-access.md)
