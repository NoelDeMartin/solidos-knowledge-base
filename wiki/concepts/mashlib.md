---
type: concept
title: mashlib
description: The repository and package that aggregates all the panes; releases are created from it and it is the package installed on the server.
sources:
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/project-pod/solidos.html
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_11_18.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Mashlib
---

# mashlib

The package and repository `mashlib` (the library `mashlib.js`): application-level code for Solid that compiles several stack repositories into one bundle [src: raw/docs/mashlib/README.md]. This page covers the package, repository, releases and version numbers. For the application the user sees, see [SolidOS](solidos.md); the word "mashlib" is used loosely for both.

## Names

- Preferred label: "mashlib". It is also used as another name for SolidOS: the solidos README says SolidOS is "at times" known as mashlib [src: raw/docs/solidos/README.md]. This page is used only where the text means the package, library, repository, a release or version number, or installing or building it.
- Transcripts also spell it "MASHlib" and "Meshlib"; these are the same package [src: raw/meetings/2026_11_18.md].

## What the sources say

- **Contents.** It compiles solid-logic, pane-registry, solid-ui and solid-panes into `mashlib.js` [src: raw/docs/mashlib/README.md].
- **Uses.** As a databrowser for a personal data store; as the base of the SolidOS Databrowser Frontend, of Data-Kitchen, and of the stand-alone Databrowser Webapp (`static/browse.html`); and as a script added to applications [src: raw/docs/mashlib/README.md].
- **How the frontend works.** The server sends a placeholder `databrowser.html`, which loads `mashlib.js`, which re-requests the data and renders an editable view [src: raw/docs/mashlib/README.md].
- **Globals.** `SolidLogic`, `UI` and `panes` are exported to the window; several older access paths (for example `UI.store`, `UI.authn.currentUser`) no longer work [src: raw/docs/mashlib/README.md].
- **Build modes.** Webpack `package` mode (default) and `workspace` mode for linked local development [src: raw/docs/mashlib/README.md].
- **Origin.** The SolidOS pod page (last modified 2021-10-01) says SolidOS is an offshoot of mashlib, that the "tabulator" project developed the original mashlib, and that it grew from data visualisation to personal information management and a file browser [src: raw/docs/project-pod/solidos.html].
- **Publishing.** The release orchestrator starts mashlib only after `solid-panes@<version>` is on npm [src: raw/docs/solidos/RELEASE-HOWTO.md].
- **Authentication code move.** `UI.authn.loginStatusBox` stopped working from v1.8.0 because authn moved to solid-logic [src: raw/docs/mashlib/README.md]; v1.8.0 was published 2022-04-01 [src: raw/releases/mashlib.md].

## History

Dates are `published_at` values in the release list [src: raw/releases/mashlib.md].

- 2025-09-24: v1.11.1, updated Inrupt authentication library; the blog says it pulls in new releases of the 12 underlying repositories [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].
- 2025-11-29: v2.0.0. The blog describes a decision not to bundle rdflib, solid-logic and solid-ui inside Mashlib and a bundle size drop from 5.67 MiB to 4.33 MiB [src: raw/blog/2025/Milestone1b.html].
- 2026-01-31: v2.1.0 (HTML5 and ARIA start with profile-pane, rdflib 2.3.5).
- 2026-04-24: v2.2.0. 2026-05-27: v2.2.1. 2026-06-04: v2.2.2.
- 2026-08-19 to 2026-08-26: v2.3.0 to v2.3.3, the new authentication library (see [Authentication library](authentication-library.md)).
- 2026-09-29: v3.0.0. Notes include "Import design system and primitive styles", "New layout" and "Turn on chunking".
- 2026-11-16: v3.1.0 (refactored solid-pane navigation, "Display storage from new design", mobile styles for browse.html). 2026-11-18: v3.1.1 (depends on solid-panes 5.1.1). 2026-11-23: v3.1.2.
- 2026-11-18: a contributor reported a mashlib patch that lets `browse.html` load dynamic panes [src: raw/meetings/2026_11_18.md]; see [Dynamic panes](dynamic-panes.md).
- 2026-11-25: the meeting notes mention "mashlib 3.7.2" as published and "3.2.0" as the next version [src: raw/meetings/2026_11_25.md]. The release list shows v3.1.2 as the latest on 2026-11-23, so "3.7.2" is probably a transcript slip (inference) [src: raw/releases/mashlib.md].

## Conflicts

- Does mashlib bundle the other repositories? The 2025-11 blog describes a decision not to bundle rdflib, solid-logic and solid-ui inside Mashlib, with developers importing them explicitly [src: raw/blog/2025/Milestone1b.html]. The mashlib README (commit 2026-04-23) says mashlib compiles solid-logic, pane-registry, solid-ui and solid-panes into `mashlib.js` [src: raw/docs/mashlib/README.md]. The sources do not reconcile this.

## Related

[SolidOS](solidos.md), [SolidOS stack](solidos-stack.md), [solid-panes](solid-panes.md), [solid-ui](solid-ui.md), [solid-logic](solid-logic.md), [Pane registry](pane-registry.md), [Data Kitchen](data-kitchen.md), [Release orchestrator](release-orchestrator.md), [mashlib releases](../analyses/mashlib-releases.md).
