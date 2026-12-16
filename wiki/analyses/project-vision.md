# SolidOS vision, goals and hot topics

## Question

What do the SolidOS project-pod pages say about the vision and goals of SolidOS, and about the Chat and UI/UX topics?

## Answer

Scope: four pages on the SolidOS project pod, retrieved 2026-12-16 (`raw/docs/project-pod/`). Interface: not stated by the pages. The "old vision" landing page describes SolidOS as an offshoot of mashlib and is treated as legacy by `config/sources.ttl`; the North Star (modified 2021-10-15 per its own footer) replaces it as the current vision statement. The hot-topic pages carry no date. [src: raw/docs/project-pod/SolidOSNorthStar.html] [src: raw/docs/project-pod/solidos.html]

### Vision (North Star, 2021-10-15)

- **Vision:** like a phone, PC or tablet comes with an operating system that provides basic functionality and can be personalised with apps and content management, SolidOS is envisioned as that layer for Solid. It showcases true data ownership (management of personal data and authorization control), avoidance of vendor lock-in (easy moving to a different Pod or WebID provider) and data reuse between applications (interoperability and discoverability). It should let people create "a web of social-linked data of their work and their play, and their lives". [src: raw/docs/project-pod/SolidOSNorthStar.html]
- **Technical goals:** implement and guide Solid specifications; improve and streamline the UI; improve test coverage; convert the code base to TypeScript; refactor to clean code; let users add their preferred apps. [src: raw/docs/project-pod/SolidOSNorthStar.html]
- **High-level goals:** SolidOS should be a complete web-technology-based operating system for any new computer or Solid-compliant data store, in two flavours: a native app (Data Kitchen) and a web browser app (the SolidOS Databrowser, or "SolidOS" for short). As a native app it should let the user use the local file system much like a Pod and work local first. See [SolidOS](../concepts/solidos.md). [src: raw/docs/project-pod/SolidOSNorthStar.html]
- **Also stated:** it should be very interconnected ("one can do anything with anything": chat with anyone with a WebID, adopt anything as the target of a task, like, flag, keyword or bookmark anything), personalisable (including a customisable public homepage on the Pod), responsive across devices, screen sizes and bandwidth, and modular, dynamically loading new code modules according to the user's preferences for handling different data types, with a new module able to appear as a stand-alone app. See [Pane](../concepts/pane.md). [src: raw/docs/project-pod/SolidOSNorthStar.html]
- **Roadmap:** the team tracks present and future functionality in a "Roadmap" task manager with a table view and two Kanban views. [src: raw/docs/project-pod/SolidOSNorthStar.html]

### Old vision page (legacy)

- The older landing page describes the project as "an offshoot of mashlib" ("a data mashup of linked data") whose repositories "are in need of some TLC". Two goals: bring the code to current best practice (strive for 100% test coverage, convert to TypeScript, refactor for readability, move inline styles to JSX, build examples) and build an operating system that is easy for a user without a technical background. The repositories involved are listed as solid-ui, solid-panes and mashlib. [src: raw/docs/project-pod/solidos.html]
- It defines a mashup as "a web page which is built out of data coming from more than one source", says mashlib started from the drive to build quick visualisations of data from different sources (the original mashlib was developed by the "tabulator" project), and that it evolved to cover personal information management (contacts), social data (chat, shared documents, issue tracking, music, photos) and a file browser for a Solid-compatible personal data store. See [mashlib](../concepts/mashlib.md). [src: raw/docs/project-pod/solidos.html]
- It repeats the overlying goals found in the North Star (local first, responsive design, interconnection, public view, modularity) and adds that the user should be able to configure the data browser to replace itself with another data browser of their choice. [src: raw/docs/project-pod/solidos.html]
- Terminology difference: this page says "data browser"; the North Star says "SolidOS Databrowser" or "SolidOS". The glossary records both. [src: raw/docs/project-pod/solidos.html] [src: raw/docs/project-pod/SolidOSNorthStar.html]

### Hot topic: Chat (undated)

- **Definition:** text messaging between individuals or within groups, including rich text, multimedia messages and threads, plus one-person chats such as a private "Note to self" or a public stream of thoughts; blog publishing is excluded. [src: raw/docs/project-pod/Chat.html]
- **Needed to get Solid Chat used:** functionality people expect from other chats, enough performance and beauty, a few things others cannot do, and an adoption path. Because Solid is linked data, chat should connect to other domains: start a chat about anything, find or create the 1:1 chat with any person or the group chat of any group; outgoing links include making a message the seed of a to-do task, bookmarking or liking, basing a group on a chat's participants and adding a participant to contacts. [src: raw/docs/project-pod/Chat.html]
- **Vision:** scales from a 3-message chat in a tracker issue to a long-running community forum; functionally compatible with Matrix and covering features of Slack and similar tools; UI adapts from a small mobile screen to a multi-column large screen; notifications on mobile; very customizable. [src: raw/docs/project-pod/Chat.html]
- **Breakdown of problems:** client code (direct replies as the last bit of Matrix compatibility, tests, export of the message toolbar as a reusable toolbar), a Matrix-Solid bridge (test, run on project pods to archive the Matrix chat, other bridges such as Slack with code started, and Activity Pub for Mastodon), and a specification (new repository for the Solid Chat spec and a diagram done; shapes, tests against real chats and reviews open). [src: raw/docs/project-pod/Chat.html]

### Hot topic: UI/UX (undated)

- Problems are taken from user feedback and the team's experience; bugs and discussions are collected on GitHub as "UI improvements", "UI bugs" and "UX bugs". [src: raw/docs/project-pod/solidosUI.html]
- **Vision of Solid-UI:** use RDF as component descriptors as well as user data; use the Solid protocol live so apps built with it are collaborative editors out of the box; avoid a large traditional UX framework such as Vue, React or jQuery and be "its own framework" in that sense. [src: raw/docs/project-pod/solidosUI.html]
- States that SolidOS received an NLnet grant in September 2025 to improve the UI/UX. See [NLnet grant milestones](nlnet-grant-milestones.md). [src: raw/docs/project-pod/solidosUI.html]
- The SolidOS UI page's vision (no UX framework, RDF component descriptors) can be compared with the later design decision to build solid-ui as Web Components with Lit: the sources do not say whether the earlier vision was formally replaced. [src: raw/docs/project-pod/solidosUI.html] [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html]

### Presentation at the Solid Symposium (2026-05-01)

- The talk "SolidOS: Latest advancements and next steps" describes SolidOS for users as an operating environment for a Solid Pod: a full file system that can display any file, basic tooling such as WebID editing, domain-specific apps such as an address book, and the frontend to solidcommunity.net. For developers it is community-built and open source since 2018, an app builder through its panes system, raw data control, and a UI design system with web components. [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]
- Starting point named in the talk: powerful functionality buried under a steep learning curve, a UI with many errors, and accessibility as an afterthought; the stated aim is an OS that anyone can use. Funders named: NLnet Foundation and Open Data Institute. Milestone status in the talk: modernization of the stack done; redesign of main pages and panes in progress; design system and UI components in progress; developer and user documentation to do. [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]
- It lists five levels an OS supports a user at: raw access, generic data browsers, data mashups, basic tooling, and domain-specific apps. A companion session description at the same conference pairs SolidOS with PodOS and a hands-on session. [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html] [src: raw/blog/2026/SoSy26London_FromAppsToAutonomy.html]

## Evidence

- `raw/docs/project-pod/SolidOSNorthStar.html`, `raw/docs/project-pod/solidos.html`, `raw/docs/project-pod/Chat.html`, `raw/docs/project-pod/solidosUI.html`
- `raw/blog/2026/SoSy26London_SolidOSSoSy26.html`, `raw/blog/2026/SoSy26London_FromAppsToAutonomy.html`
