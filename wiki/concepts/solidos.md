---
type: concept
title: SolidOS
description: SolidOS is the browser-based user interface and project name for the Solid data browser, previously marketed as the Databrowser.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/project-pod/SolidOSNorthStar.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidOS
---

# SolidOS

SolidOS is described as "an Operating System for Solid" that helps a person navigate the Solid ecosystem once they have a WebID and a Pod [src: raw/docs/solidos/README.md]. It is the current name of the project and its user interface, and it acts as the frontend of Solid servers such as solidcommunity.net [src: raw/docs/mashlib/README.md]. The code is delivered through the packaging described in [Mashlib](mashlib.md); this page is about the application the user sees.

## Names

- **SolidOS** is the prefLabel. The solidos README says SolidOS "is also known by names like Data Browser (default) or Databrowser, and at times as mashlib" [src: raw/docs/solidos/README.md].
- Flavour names used in the README and the mashlib README: "SolidOS Databrowser Frontend" (frontend of a Solid server), "SolidOS Databrowser Webapp" (stand-alone web app) and "SolidOS Data-Kitchen" (stand-alone desktop app) [src: raw/docs/solidos/README.md] [src: raw/docs/mashlib/README.md]. See [Stand-alone web app](standalone-web-app.md) and [Data-Kitchen](data-kitchen.md).
- **Databrowser Frontend** is the title of the legacy user guide (old interface, legacy guide, commit 9b7b02b7, 2022-11-19), which says "which we name SolidOS for simplicity" [src: raw/user-guide-legacy/README.md].
- The label "mashlib" is used loosely for the application too. This page uses it only where the text means the interface; packaging and releases are on the [Mashlib](mashlib.md) page.

## What the sources say

- Goals named for SolidOS: true data ownership, avoiding vendor lock-in, and data reuse between applications [src: raw/docs/solidos/README.md] [src: raw/docs/project-pod/SolidOSNorthStar.html].
- The vision document describes two flavours: a native app (also known as Data Kitchen) and a web browser app (SolidOS Databrowser, or short SolidOS). It also wants SolidOS to be modular and to load code modules dynamically according to user preferences [src: raw/docs/project-pod/SolidOSNorthStar.html]. That document is dated by its file header 2022-04-15 and says it was modified 2021-10-15.
- Implemented features listed in the README: a personal webpage, managing the WebID and personal data, managing files on a Pod, connecting with other people (friends, chat) and using interconnected apps [src: raw/docs/solidos/README.md].
- The repository is meant as the documentation entry point and lists the stack repositories rdflib.js, solid-logic, mashlib, solid-panes and solid-ui [src: raw/docs/solidos/README.md].
- How it reaches a user who only has a normal web browser: the server returns a placeholder `databrowser.html`, which loads `mashlib.js`, which re-requests the data and shows an editable, live view [src: raw/docs/mashlib/README.md].
- The 2026 NLnet work changed the layout: the interface moved from inline resource displays to a dedicated viewing area on the right, and the earlier collapsible left-side menu no longer exists (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- The legacy guide describes the old interface: view icons below the header, a Folder view, a top-right profile dropdown menu and a "Your storage" item (old interface, legacy guide) [src: raw/user-guide-legacy/README.md]. Whether each pane is already updated to the new interface is not documented as a whole; each pane page states what is known.

## History

- 2026-06-03: the team described the old representation model: a selected resource offers action icons for human-readable, content-editor, machine (RDF) and sharing views [src: raw/meetings/2026_06_03.md].
- 2026-09-29: mashlib v3.0.0 was published; its notes list "New layout" and "Remove legacy header" [src: raw/releases/mashlib.md].
- 2026-11-16: mashlib v3.1.0 was published; its notes list "Display storage from new design" and mobile styles for browse.html [src: raw/releases/mashlib.md].
- 2026-11-25: a meeting decided the next release (3.2.0) waits until the file explorer is finished [src: raw/meetings/2026_11_25.md].

## Related

[Mashlib](mashlib.md), [Pane](pane.md), [Navigation](navigation.md), [Stand-alone web app](standalone-web-app.md), [Solid Desktop App](solid-desktop-app.md), [Data-Kitchen](data-kitchen.md), [Dashboard](dashboard.md), [Project vision](../analyses/project-vision.md), [Legacy user guide](../analyses/legacy-user-guide.md)
