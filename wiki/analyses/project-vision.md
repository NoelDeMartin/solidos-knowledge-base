---
type: analysis
title: SolidOS project vision, goals and hot topics
description: What the SolidOS project pod and the Solid Symposium 2026 talk say about the project's vision, goals and focus topics, ordered from the oldest to the newest material.
sources:
  - resource: ../../raw/docs/project-pod/solidos.html
  - resource: ../../raw/docs/project-pod/SolidOSNorthStar.html
  - resource: ../../raw/docs/project-pod/Chat.html
  - resource: ../../raw/docs/project-pod/solidosUI.html
  - resource: ../../raw/blog/2026/SoSy26London_FromAppsToAutonomy.html
  - resource: ../../raw/blog/2026/SoSy26London_SolidOSSoSy26.html
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "not documented by the sources"
  period: 2021-10/2026-06
  interface: mixed
---

# SolidOS project vision, goals and hot topics

This page collects the statements of intent in the SolidOS project pod and in the Solid Symposium 2026 talk. None of these sources states which interface (new or old) it describes (`interface: not stated` in every header) [src: raw/docs/project-pod/solidos.html]. They are plans and visions, not descriptions of released behaviour: do not read a goal below as a current feature. For what is released, see [Mashlib](../concepts/mashlib.md) and [Mashlib releases](mashlib-releases.md).

## Which material is older

The pages carry no date in their URL. The dates below come from the page headers (`last_modified`) and from dates written in the body; where they disagree, both are given.

| Order | Page | Dating evidence |
|---|---|---|
| 1 (oldest) | "SolidOS - Operating System for Solid" (`solidos.html`) | header last_modified 2021-10-01 [src: raw/docs/project-pod/solidos.html] |
| 2 | "SolidOS vision & goals" (the North Star) | header last_modified 2022-04-15, but the body says "Modified 2021-10-15" and links to "a previous version of this document" [src: raw/docs/project-pod/SolidOSNorthStar.html]. The two dates conflict. The body date is close to the 2021-10 `solidos.html` page, so 2021-10-15 is probably the content date and 2022-04-15 a later re-save (inference). |
| 3 | Hot topic "SolidOS - Chat" | header last_modified 2023-08-31 [src: raw/docs/project-pod/Chat.html] |
| 4 | Hot topic "SolidOS - UI/UX improvement" | header last_modified 2025-09-29; the body mentions the NLnet grant received "in September 2025" [src: raw/docs/project-pod/solidosUI.html] |
| 5 (newest) | Solid Symposium 2026 talk pages | URL year 2026; session on 2026-05-01 [src: raw/blog/2026/SoSy26London_FromAppsToAutonomy.html] [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html] |

Pages 1 and 2 are the legacy vision. The first page speaks of "the data browser" and of mashlib as the project's base; the North Star later names the two flavours "Data Kitchen" and "SolidOS Databrowser" [src: raw/docs/project-pod/solidos.html] [src: raw/docs/project-pod/SolidOSNorthStar.html]. Where the 2026 talk differs from them, the 2026 talk is the newer statement.

## Legacy vision (2021, project pod)

### "Operating System for Solid" page (2021-10)

- SolidOS is described as an offshoot of mashlib, which is "a data mashup of linked data"; the repositories involved in the clean-up are solid-ui, solid-panes and mashlib [src: raw/docs/project-pod/solidos.html]. See [Mashlib](../concepts/mashlib.md) and [SolidUI](../concepts/solid-ui.md).
- Goal one is a code clean-up: strive for 100% test coverage, convert to TypeScript, refactor for readability, move inline styles to JSX, build examples so others can use the libraries [src: raw/docs/project-pod/solidos.html].
- Goal two is an operating system "easy for a user without a technical background", so that more people benefit from true data ownership, avoidance of vendor lock-in and data reuse between applications [src: raw/docs/project-pod/solidos.html].
- Overlying goals: a complete web-based operating system for any new computer or data store; local-first work when run as a native app (the page says this "currently works with Electron and rdflib"); responsive design; strong interconnection (a chat about anything, tasks, likes and bookmarks on anything); a customisable public home page when used with a Pod; modular, dynamically loaded code modules; the data browser should even be replaceable by the user's own choice [src: raw/docs/project-pod/solidos.html]. See [Pod](../concepts/pod.md) and [DynamicPanes](../concepts/dynamic-panes.md).
- Background on mashlib: it grew out of the "tabulator" project, was motivated by quick visualisations of data from different sources, and evolved to cover personal information management (contacts), social data (chat, shared documents, issue tracking, music, photos) and a file browser for a Pod [src: raw/docs/project-pod/solidos.html].

### North Star page (2021-10-15 by its body date)

- Vision: like a phone or PC operating system, SolidOS should let people install apps and manage content; it showcases Solid through true data ownership, avoidance of vendor lock-in (easy move to a different Pod or WebID provider) and data reuse between applications [src: raw/docs/project-pod/SolidOSNorthStar.html].
- Technical goals: implement and guide Solid specifications; improve and streamline the UI; improve test coverage; convert the code base to TypeScript; refactor to clean code; let users add their preferred apps [src: raw/docs/project-pod/SolidOSNorthStar.html].
- High-level goals: SolidOS as a complete web-technology-based operating system "for any new computer or Solid compliant data store", in two flavours, a native app (Data Kitchen) and a browser app (SolidOS Databrowser, "SolidOS" for short) [src: raw/docs/project-pod/SolidOSNorthStar.html]. See [SolidOS](../concepts/solidos.md) and [DataKitchen](../concepts/data-kitchen.md).
- It repeats the local-first, interconnection, personalisation, responsive design, public-view and dynamic module loading goals of the earlier page, and adds that a module for a new domain "should be able to appear in SolidOS as a stand-alone App" [src: raw/docs/project-pod/SolidOSNorthStar.html].
- Roadmap: tasks are tracked in a "Roadmap" task manager with a table view and two Kanban views; the page does not list the tasks, and their state is not documented in these sources [src: raw/docs/project-pod/SolidOSNorthStar.html].

## Hot topics (project pod)

### Chat (page header 2023-08-31)

- Defines Chat as text messaging between individuals or groups, including rich text, multimedia, threads and one-person chats such as a "Note to self"; blog publishing is excluded [src: raw/docs/project-pod/Chat.html]. See [ChatPane](../concepts/chat-pane.md).
- To get Solid Chat used it needs the functionality people expect, enough performance, enough beauty, a few things others cannot do, and an adoption path [src: raw/docs/project-pod/Chat.html].
- The "vision of Solid Chat": scale from a 3-message chat in a tracker issue to a community forum; be functionally compatible with Matrix; adapt the UI from small to large screens; mobile notifications; be very customisable [src: raw/docs/project-pod/Chat.html].
- Breakdown of work: add direct replies ("last bit of matrix compat"), add tests, export the message toolbar as a re-usable toolbar; a Matrix-Solid bridge (test it, archive the team's Matrix chat on the project pods, other bridges such as Slack with "code started", Mastodon via ActivityPub); a specification, with a new repository for the Solid Chat spec (marked done) and a diagram (marked done), shapes tested against real chats, a spec document and reviews [src: raw/docs/project-pod/Chat.html]. Only those two items are marked done; whether the rest happened is not documented in this source.
- Whether this plan is still current is not documented; the page header (2023-08-31) is its only date.

### UI/UX improvement (page header 2025-09-29)

- The "vision of Solid-UI" has three points: use RDF as component descriptors as well as user data; use the Solid protocol live so apps built with it are collaborative editors out of the box; avoid a large traditional UX framework (Vue, React, jQuery) and be "its own framework" [src: raw/docs/project-pod/solidosUI.html]. See [SolidUI](../concepts/solid-ui.md).
- Problems are tracked in three GitHub boards: UI improvements discussion, UI bugs, UX bugs [src: raw/docs/project-pod/solidosUI.html].
- The page states that SolidOS received an NLnet grant in September 2025 to improve the UI/UX [src: raw/docs/project-pod/solidosUI.html]. See [NLnetGrant](../concepts/nlnet-grant.md) and [NLnet grant milestones](nlnet-grant-milestones.md).

## Solid Symposium 2026 (London, 2026-05-01)

### Session "From Apps to Autonomy: Operating Systems for True Data Ownership"

- A 13:40 to 15:10 session on 2026-05-01 with two speakers [src: raw/blog/2026/SoSy26London_FromAppsToAutonomy.html].
- Its abstract says users of open ecosystems like Solid face a choice between specialised apps and direct data manipulation, and that Solid-based operating systems and toolboxes aim to bridge this with a continuum between generic data editing and domain-specific experiences [src: raw/blog/2026/SoSy26London_FromAppsToAutonomy.html].
- Agenda: introduction on the role and vision of operating systems (10 min); "SolidOS: Latest advancements and next steps" (25 min); "PodOS: From generic access to tailor-made dashboards" (25 min, a separate project); a 30-minute hands-on session [src: raw/blog/2026/SoSy26London_FromAppsToAutonomy.html].

### Talk "SolidOS: Latest Advancements and Next Steps" (slides dated 01.05.2026)

- SolidOS for users: an operating environment for a Pod, a full file system that can display any file, basic tooling such as WebID editing, domain apps such as an address book, and the frontend to solidcommunity.net. For developers: community-built and open source since 2018, an app builder through its panes system, raw data control, and a UI design system with web components [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. See [Pane](../concepts/pane.md), [DesignSystem](../concepts/design-system.md), [WebComponents](../concepts/web-components.md).
- "Where we started": powerful functionality behind a steep learning curve, a UI with many errors, accessibility as an afterthought. The stated aim is a SolidOS "that anyone can use", not only people who understand Linked Data [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].
- Funders named: NLnet Foundation and Open Data Institute [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].
- Milestone status as shown on 2026-05-01: modernization of the stack "Done"; redesign of main pages and panes "In progress"; a SolidOS design system and UI components "In progress"; developer and user documentation "To do" [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. Later status is in [NLnet grant milestones](nlnet-grant-milestones.md) and the meeting digests; this talk is no newer than its date.
- Accessibility is stated as an aim: keyboard navigation for every action, screen reader support with ARIA landmarks, roles and live regions, WCAG AA contrast "across all UI surfaces" [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. Whether each pane meets this is not documented here.
- Design system: CSS design tokens shared across panes, light and dark tokens, an icon library [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].
- "The 5 levels an OS supports you at": raw access; generic data browsers; data mashups; basic tooling; domain-specific apps [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].
- Calls to action: test and give feedback, file issues on github.com/solidos/solidos, join the weekly community calls [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].

## How the visions relate

- The 2021 pages describe a "complete web-technology-based operating system" with local-first use, deep interconnection and module loading [src: raw/docs/project-pod/SolidOSNorthStar.html]. The 2026 talk frames SolidOS as "the reference implementation of what a Solid-based OS can feel like", with usability, accessibility and a design system as the current emphasis [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. The 2026 talk does not mention the Data Kitchen native-app flavour, local-first work or the Roadmap task manager; whether those goals still stand is not documented.
- The 2021 pages list "convert to TypeScript" and "improve test coverage" [src: raw/docs/project-pod/solidos.html]; the 2026 talk reports "Modernization of stack" as done, without detail [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. Do not assume the two refer to the same list.

## Related

- [SolidOS](../concepts/solidos.md), [DataKitchen](../concepts/data-kitchen.md), [Mashlib](../concepts/mashlib.md), [SolidUI](../concepts/solid-ui.md), [ChatPane](../concepts/chat-pane.md), [NLnetGrant](../concepts/nlnet-grant.md)
- [NLnet grant milestones](nlnet-grant-milestones.md), [Blog posts on Linked Data frontends](blog-posts-linked-data-frontends.md), [Mashlib releases](mashlib-releases.md)
