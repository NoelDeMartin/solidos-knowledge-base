---
type: concept
title: SolidOS
description: SolidOS is the operating system layer for Solid that the solidos README presents (a Databrowser frontend, webapp, desktop app and a software stack) and that the legacy guide calls the SolidOS Databrowser Frontend; the team was still developing it in November 2026.
sources:
  - resource: ../../raw/docs/solidos/README.md
    id: solidos-readme
  - resource: ../../raw/docs/mashlib/README.md
    id: mashlib-readme
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/user-guide-legacy/_source.md
    id: legacy-user-guide-source
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/meetings/2022_03_02.md
    id: 2022-03-02
  - resource: ../../raw/meetings/2022_04_13.md
    id: 2022-04-13
  - resource: ../../raw/meetings/2022_10_12.md
    id: 2022-10-12
  - resource: ../../raw/meetings/2024_11_13.md
    id: 2024-11-13
  - resource: ../../raw/meetings/2026_04_01.md
    id: 2026-04-01
  - resource: ../../raw/meetings/2026_05_18.md
    id: 2026-05-18
  - resource: ../../raw/meetings/2026_05_20.md
    id: 2026-05-20
  - resource: ../../raw/meetings/2026_07_29.md
    id: 2026-07-29
  - resource: ../../raw/meetings/2026_09_23.md
    id: 2026-09-23
  - resource: ../../raw/meetings/2026_12_16.md
    id: 2026-12-16
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
status: stable
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidOS
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# SolidOS

## Definition

The `solidos` README states: "SolidOS is an Operating System for Solid." The team's reasoning is that the Solid ecosystem (specifications, tech stack, servers, apps) also needs an operating system that helps users navigate it once they have a WebID and a Pod. [src: raw/docs/solidos/README.md]

- **Showcases (README):** true data ownership (management of personal data and authorization control), avoidance of vendor lock-in to services, and data reuse between applications. [src: raw/docs/solidos/README.md]
- **Names and flavours (README):** SolidOS is also known as Data Browser or Databrowser, and at times as mashlib. The README distinguishes the SolidOS Databrowser Frontend (a frontend for Solid servers such as solidcommunity.net), the SolidOS Databrowser Webapp (stand-alone, served from mashlib), the SolidOS Data-Kitchen (stand-alone desktop app) and the SolidOS software stack (libraries usable independently of the databrowser). [src: raw/docs/solidos/README.md] [src: raw/docs/mashlib/README.md]
- **Stack (README):** the stack is composed of rdflib.js, solid-logic, mashlib, solid-panes and solid-ui, deployed on Node Solid Server, Community Solid Server or any Solid-compliant server. See [SolidOS repositories](../analyses/repositories.md). [src: raw/docs/solidos/README.md]
- **Features today (README):** create a personal webpage, manage the WebID and data about oneself, manage personal data and files on the Pod, connect with other people (friends, chat), and use interconnected apps. [src: raw/docs/solidos/README.md]
- **Team (README):** the team meets weekly for one hour and keeps minutes on the SolidOS pod; tasks are tracked on a GitHub project board and the longer-term roadmap in a Solid task manager. [src: raw/docs/solidos/README.md]
- **Funding (README):** the refactoring of the SolidOS UI is funded by NLnet (project "Solid Data Modules"). [src: raw/docs/solidos/README.md]
- **Legacy guide (old interface):** it calls the “SolidOS Databrowser Frontend” SolidOS for simplicity and describes it as an interface for managing data stored on Solid Pods, the “de-facto default interface to Solid”, used to create, share and collaborate on data in an interface that can be configured and extended. [src: raw/user-guide-legacy/README.md]
- **Legacy guide (old interface):** a Pod is accessed by opening its root URL in a web browser; the data is then shown through views that are chosen with icons below the header. [src: raw/user-guide-legacy/README.md]
- **Meeting, 2026-11 (new interface):** the SolidOS team meeting discusses final designs, the file explorer, panes, a mashlib release and the next release 3.2.0. [src: raw/meetings/2026_11_25.md]
- **Meeting, 2026-11 (new interface):** the stated focus is on finishing the SolidOS UX with its current features rather than adding new features. [src: raw/meetings/2026_11_25.md]
- **Source-pane README (mixed interface):** the source pane was extracted from the solid-panes monolithic repository and is a code editor for the solid-panes system. [src: raw/docs/source-pane/README.md]

Which SolidOS versions the legacy guide describes is not documented in the guide text; the snapshot header records only a 2022-11-19 commit. [src: raw/user-guide-legacy/_source.md]

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2022-03-02:** the team took on working towards SolidOS running on the Community Solid Server (CSS) during the year; missing CSS support for trusted apps and notifications was flagged as a problem. [src: raw/meetings/2022_03_02.md]
- **2022-04-13:** solidweb.me (a CSS instance) has SolidOS as its frontend, and discussion started on moving the SolidOS stack to a SolidOS GitHub organisation. [src: raw/meetings/2022_04_13.md]
- **2022-10-12:** the one-year review said the team grew 62% and cited CI, the discovery code and the DPoP authentication upgrade. [src: raw/meetings/2022_10_12.md]
- **2024-11-13:** SolidOS was described as effectively a front end: the server sends it as HTML, which loads the pod data, and it can run as a web app at `solidos.github.io/mashlib/dist/browse.html`. [src: raw/meetings/2024_11_13.md]
- **2026-04-01:** the NLnet plan has 6 milestones; milestone 3M is the first implementation of the final designs (profile pane and first login page, with edit-in-place). [src: raw/meetings/2026_04_01.md]
- **2026-05-18, 2026-05-20:** branching model agreed: `main` is stable, `staging` is the always-deployable integration branch, feature branches merge into `staging` only. [src: raw/meetings/2026_05_18.md] [src: raw/meetings/2026_05_20.md]
- **2026-07-29:** NLnet extended the grant to the end of the year, and the chat, meeting and issue panes were dropped from its scope. [src: raw/meetings/2026_07_29.md]
- **2026-09-23:** the team was past its NLnet plan deadline with under half the work reported; NLnet reviews the next funding round in early November. [src: raw/meetings/2026_09_23.md]
- **2026-11-25:** staging becomes the default branch on all repositories. [src: raw/meetings/2026_11_25.md]
- **2026-12-16:** professional interface and theming for solidcommunity.net were given priority over dynamic panes because of a late January/February pilot. [src: raw/meetings/2026_12_16.md]
