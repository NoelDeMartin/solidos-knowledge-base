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
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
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
