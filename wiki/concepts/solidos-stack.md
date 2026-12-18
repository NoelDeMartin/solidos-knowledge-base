---
type: concept
title: SolidOS stack
description: The set of repositories that SolidOS is built from, with mashlib compiling the others into one library.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_06_26.md
  - resource: ../../raw/meetings/2026_07_01.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidOSStack
---

# SolidOS stack

The repositories that SolidOS is built from. The solidos README names five: rdflib.js, solid-logic, mashlib, solid-panes and solid-ui [src: raw/docs/solidos/README.md]. The mashlib README says mashlib compiles its sub-repositories into `mashlib.js` [src: raw/docs/mashlib/README.md].

## Names

- Preferred label: "SolidOS stack". Alternative labels in the taxonomy: "Solid stack", "SolidOS repositories", "stack".
- The solidos README also speaks of "The SolidOS software stack - a set of libraries that may be used independently of the databrowser" [src: raw/docs/solidos/README.md].

## What the sources say

- **The five repositories.** rdflib.js (JavaScript RDF library), solid-logic (core business logic), mashlib (application-level code library), solid-panes (core panes based on solid-ui), solid-ui (UI widgets and utilities) [src: raw/docs/solidos/README.md].
- **What mashlib compiles.** The mashlib README lists solid-logic, pane-registry, solid-ui and solid-panes as the repositories compiled into `mashlib.js`; rdflib is not in that list, and pane-registry is not in the solidos README list [src: raw/docs/mashlib/README.md] [src: raw/docs/solidos/README.md].
- **Size.** A 2025-09 blog post says SolidOS consists of around 13 active repositories [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html]; the 2025-11 post speaks of 13 repositories with unified configuration and of 12 underlying repositories of a mashlib release [src: raw/blog/2025/Milestone1b.html].
- **Dependency order.** The build must follow a strict order because repositories depend on each other: rdflib, solid-logic, solid-ui, the individual panes (activitystreams, chat, contacts, folder, issue, meeting, profile, source), solid-panes, mashlib, NSS, solidos [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]. That file's commit date is 2022-07-22, so the list may not match the 2026 stack (not documented).
- **Release chain.** A release orchestrator publishes the package chain from one manual trigger; mashlib is started only after `solid-panes@<version>` appears on npm [src: raw/docs/solidos/RELEASE-HOWTO.md] (file commit date 2026-11-24).
- **Shared build tooling.** On 2026-06-26 the team discussed a package to consolidate reusable tooling "throughout the SolidOS stack" (see [Toolkit](toolkit.md)) [src: raw/meetings/2026_06_26.md].
- **Whole-stack testing.** On 2026-06-26 a contributor argued the only way to catch downstream breakage is an "ecosystem CI" that runs the entire stack, for example daily [src: raw/meetings/2026_06_26.md]. On 2026-07-01 a nightly goal was noted: build the stack and deploy it to all test servers [src: raw/meetings/2026_07_01.md].

## History

- 2025-09-24 (date of mashlib v1.11.1): Milestone 1.a moved all repositories to Node 20 and updated dependencies [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html] [src: raw/releases/mashlib.md].
- 2026-06-26: toolkit and ecosystem-CI discussion [src: raw/meetings/2026_06_26.md].
- 2026-07-01: nightly build-and-deploy goal [src: raw/meetings/2026_07_01.md].

## Related

[SolidOS](solidos.md), [Mashlib](mashlib.md), [solid-ui](solid-ui.md), [solid-panes](solid-panes.md), [solid-logic](solid-logic.md), [Toolkit](toolkit.md), [Pane registry](pane-registry.md), [Release orchestrator](release-orchestrator.md), [repositories](../analyses/repositories.md), [release process](../analyses/release-process.md).
