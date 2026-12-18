---
type: analysis
title: SolidOS repositories and their roles
description: The five repositories of the SolidOS stack, the pane-registry and other repositories named in their READMEs, and what each is for.
sources:
  - resource: ../../raw/docs/_manifest.csv
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/docs/solid-ui/README.md
  - resource: ../../raw/docs/pane-registry/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "READMEs at the commits listed in raw/docs/_manifest.csv (solid-logic 4.0.1 appears in an example; no other versions stated)"
  period: 2025-11/2026-10
  interface: mixed
---

# SolidOS repositories and their roles

This page maps the repositories that make up [SolidOS](../concepts/solidos.md) and the stack behind it, using the READMEs snapshotted from each repository. The READMEs are marked `interface: mixed`; the page describes code and packaging, not a specific interface. Snapshot commits and dates: solidos 38928e9 (2026-06-12), mashlib 861cf6c (2026-04-23), solid-logic 698e89e (2026-07-05), solid-panes d93f289 (2026-10-25), solid-ui b27d181 (2026-10-19), pane-registry 1fe99ce (2025-11-18) [src: raw/docs/_manifest.csv].

## The five stack repositories

The solidos README lists SolidOS as composed of these repositories [src: raw/docs/solidos/README.md]:

| Repository | Role as stated | Concept page |
|---|---|---|
| rdflib.js | JavaScript RDF library for browsers and Node.js | none (no concept page) |
| solid-logic | core business logic of SolidOS | [solid-logic](../concepts/solid-logic.md) |
| mashlib | a solid-compatible code library of application-level functionality for the world of Solid | [mashlib](../concepts/mashlib.md) |
| solid-panes | a set of core solid-compatible panes based on solid-ui | [solid-panes](../concepts/solid-panes.md) |
| solid-ui | user interface widgets and utilities for Solid; building blocks for solid-based apps | [solid-ui](../concepts/solid-ui.md) |

[src: raw/docs/solidos/README.md]

The stack is described in the same README as Node.js, JavaScript, TypeScript, npm, nvm, Lerna, GitHub CI and bash scripts, with Storybook, Webpack, Jest, Cypress, ESLint, Babel and Travis also named [src: raw/docs/solidos/README.md]. The newer READMEs name other tools: solid-ui builds with Vite and tests with Vitest/Storybook [src: raw/docs/solid-ui/README.md]; solid-logic uses TypeScript, Vite, Vitest and ESLint [src: raw/docs/solid-logic/README.md]. Whether Webpack, Jest or Travis are still in use in every repository is not documented; the mashlib README still mentions webpack resolution modes [src: raw/docs/mashlib/README.md].

See also [SolidOS stack](../concepts/solidos-stack.md).

## What each repository does

**solidos.** The home of the SolidOS code and the monorepo that holds the workspaces (the release orchestrator refers to `workspaces/solid-panes`, `workspaces/mashlib`) [src: raw/docs/solidos/README.md; raw/docs/solidos/RELEASE-HOWTO.md]. It holds the contributor guidelines, the release workflow and the README with team practices: weekly 1h team meeting, a Matrix channel, GitHub discussions and a project board [src: raw/docs/solidos/README.md]. It states that the SolidOS UI refactoring is funded by NLnet [src: raw/docs/solidos/README.md]; see [NLnet grant](../concepts/nlnet-grant.md).

**mashlib.** Compiles solid-logic, pane-registry, solid-ui and solid-panes into `mashlib.js` [src: raw/docs/mashlib/README.md]. Note the difference in scope: the solidos README lists five repositories including rdflib.js and mashlib; the mashlib README lists the four it bundles and does not list rdflib.js, which is exposed as `$rdf` [src: raw/docs/solidos/README.md; raw/docs/mashlib/README.md]. It serves three deployments [src: raw/docs/mashlib/README.md]:
- the SolidOS Databrowser Webapp (`static/browse.html`, stand-alone; see [standalone web app](../concepts/standalone-web-app.md));
- the SolidOS Databrowser Frontend (`src/databrowser.html`), shown for each WebID on solidcommunity.net because that server is configured with SolidOS as front end;
- the SolidOS Data-Kitchen, which imports `mashlib.js` directly (see [Data-Kitchen](../concepts/data-kitchen.md)).

It also documents the "databrowser hack": a server sends a placeholder `databrowser.html`, which loads `mashlib.js`, which re-requests the data and renders an editable view [src: raw/docs/mashlib/README.md]. Its webpack build has `package` (default) and `workspace` resolution modes [src: raw/docs/mashlib/README.md].

**solid-logic.** Core business logic of SolidOS, usable by any web app. Exports include `solidLogicSingleton`, `store`, `authn`, `authSession`, `createTypeIndexLogic` and error classes [src: raw/docs/solid-logic/README.md]. Its history section says it separates business logic from UI so people using different UI frameworks can reuse it, and that it was created when the "chat with me" feature needed logic shared between chat-pane and profile-pane [src: raw/docs/solid-logic/README.md]. Release: change the version and push to main, which triggers the npm release script in CI (stated in the 2026-07-05 README) [src: raw/docs/solid-logic/README.md].

**solid-panes.** "A set of core solid-compatible applets based on solid-ui", called panes, each displaying a data object of a certain class; the pane system asks each pane in turn whether it wants to render the object and typically the most specific is chosen [src: raw/docs/solid-panes/README.md]; see [pane](../concepts/pane.md) and [pane selection](../concepts/pane-selection.md). The README also documents the profile heading component, the friends list drag-and-drop and a development sandbox [src: raw/docs/solid-panes/README.md]. Panes such as meeting-pane, issue-pane and chat-pane are imported in `src/registerPanes.js` [src: raw/docs/solid-panes/README.md].

**solid-ui.** HTML5 widgets connected to a Solid store, "vanilla JS", including large widgets (chat, table, matrix, form fields) and small ones; the 2026 README documents `solid-ui-*` web components (button, combobox, provider, account) and a theme CSS file [src: raw/docs/solid-ui/README.md]. See [solid-ui](../concepts/solid-ui.md), [web components](../concepts/web-components.md) and [design system](../concepts/design-system.md).

**pane-registry.** "An index to hold all loaded solid panes, whether statically or dynamically loaded"; in the standard working of SolidOS all normal panes are registered in one place in solid-panes, and other apps or new-pane developers can insert their own [src: raw/docs/pane-registry/README.md]. See [pane registry](../concepts/pane-registry.md).

## Other repositories named in the READMEs

- **Node Solid Server (NSS)** and **Community Solid Server (CSS)**: servers SolidOS can run on; the solidos README says an NSS is installed locally when the code is compiled [src: raw/docs/solidos/README.md]. See [NSS](../concepts/nss.md), [CSS](../concepts/css.md).
- **data-kitchen**: stand-alone desktop app [src: raw/docs/solidos/README.md; raw/docs/mashlib/README.md].
- **userguide**: the user guide repository, snapshotted in `raw/user-guide-legacy/`; see [legacy user guide](legacy-user-guide.md) [src: raw/docs/solidos/README.md].
- **Pane repositories** named in the build order: activitystreams-pane, chat-pane, contacts-pane, folder-pane, issue-pane, meeting-pane, profile-pane, source-pane [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]. Their READMEs are in `raw/docs/<pane>/README.md`.
- **solid-rest**, **solid-auth-client**, **solid-client-authn-js**: named in the fetcher and auth documents; see [authentication and fetching](authentication-and-fetching.md) [src: raw/docs/solidos/documentation/SolidOS_fetcher.md; raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- The mashlib README states that solid-ui authentication code moved to solid-logic [src: raw/docs/mashlib/README.md].

## Related

[solidos](../concepts/solidos.md), [mashlib](../concepts/mashlib.md), [release process](release-process.md), [contributing guidelines](contributing-guidelines.md), [mashlib releases](mashlib-releases.md).
