# FAQ

## What is the purpose of this repo?

This repository acts as a durable knowledge base for project context, concepts, source material, and operational decisions.

## Where should I put raw evidence?

Use `raw/` and preserve provenance. Avoid mutating original data without documenting the reason.

## Where do I record a decision?

Write a dated decision summary under `wiki/decisions/`.

## SolidOS questions

Answers summarise the concept pages; follow the citations for exact wording. Scope: the 2026-11-25 team meeting is period 2026-11, new interface; the legacy guide is the old interface.

### What is a pane, and how are panes registered?

A pane is a view in the Databrowser (the legacy guide says "view"). In the meeting it is described as an interface of name, icon, label and render function; panes are registered with the pane registry at compile time or at runtime through dynamic imports. [src: raw/meetings/2026_11_25.md] [src: raw/user-guide-legacy/appendix/userroles.md] See [Pane](concepts/pane.md).

### What are the three prototype ways to register a dynamic pane, and what is the caveat?

A panes CLI switch at server startup, a query string with a pane URL, and a tool index. The query-string method was acknowledged as a security problem, acceptable for prototyping; a uniform, secure approach was not yet done. Scope: 2026-11, new interface. [src: raw/meetings/2026_11_25.md] See [Pane](concepts/pane.md) and [Pane selection](concepts/pane-selection.md).

### Why were the image and video panes restored as separate panes?

A maintainer explained the human-readable pane is meant for things the browser can handle by itself (via iframe), while the browser does not handle video well. The decision was to move image and video back into their own panes and postpone merging until dynamic panes are worked on. Scope: 2026-11, new interface. [src: raw/meetings/2026_11_25.md] See [Video pane](concepts/video-pane.md), [Image pane](concepts/image-pane.md).

### What stays in the human-readable pane, and what happens to Word (.docx)?

Markdown and PDF improvements stay in the human-readable pane for now. The key decisions say docx rendering should move to a dedicated office pane in a separate branch, outside the grant work goal; the detailed discussion records it as a proposal needing more discussion. Scope: 2026-11, new interface. [src: raw/meetings/2026_11_25.md] See [Human-readable pane](concepts/human-readable-pane.md).

### What did "Your storage" show, and how was another storage added?

Old interface: "Your storage" is a dropdown item that opens a folder view of the storage of the user's own WebID. Another storage can be added through a `space:storage` triple in the profile, or appears after logging in to that Pod and authorizing access. In the new interface the item is called "Storage" and replaces it (maintainer statement, TODO: unsourced; the solid-panes docs describe a Storage navbar item). [src: raw/user-guide-legacy/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md] See [Storage menu item](concepts/storage-menu-item.md).

### How does the source pane plug into the file explorer, and what if the editor fails to start?

The pane returns a headless `source-pane-source-provider`, loads `SourceEditorCard` only when Source is selected, and is mounted beneath `solid-ui-file-explorer-provider`. If the lazy-loaded editor fails, an error state with a user-triggered "Try again" action is shown; it never reloads automatically and the file is unchanged. Scope: source-pane README, mixed interface. [src: raw/docs/source-pane/README.md] See [Source pane](concepts/source-pane.md), [File explorer provider](concepts/file-explorer-provider.md).

### Why is Source preferred for JavaScript files?

The README says `.js`, `.mjs` and `.cjs` files offer and prefer Source even when the server omits MIME metadata or types the file as an LDP container. Scope: mixed interface. [src: raw/docs/source-pane/README.md] See [Source pane](concepts/source-pane.md), [Pane selection](concepts/pane-selection.md).

### Which sharing groups did the old Sharing view have, and which are being renamed?

Old interface: Owners, Editors, Posters, Submitters and Viewers. [src: raw/user-guide-legacy/views/sharing/userguide.md] The 2026-11 notes list renames Poster to Commenter, Submitter to Appender and Owner Lock to Admin; whether they are done is not documented. [src: raw/meetings/2026_11_25.md] See [Sharing pane](concepts/sharing-pane.md).

### How did the legacy guide decide which views a user sees?

Well-known resource types open automatically in their view; otherwise the user clicks the icon. The views offered depend on the resource type and the user's selected role(s). Scope: old interface. [src: raw/user-guide-legacy/README.md] [src: raw/user-guide-legacy/appendix/userroles.md] See [Pane selection](concepts/pane-selection.md).

### When is release 3.2.0 due, and what is the "320 next" tag?

No date is documented. The next release (3.2.0) comes only when the file explorer is completely finished; release-plan tickets for it are tagged "320 next". A maintainer objected that tagging everything 3.2.0 could block a 3.1.x fix release. Scope: 2026-11. [src: raw/meetings/2026_11_25.md] See [File explorer](concepts/file-explorer.md), [mashlib](concepts/mashlib.md).

### Why make staging the default branch, and what is still open?

The decision is to make staging the default branch on GitHub for all repositories after a few more days of checking side effects: PRs from newcomers target staging automatically and Dependabot works against default branches. Open: whether tags and automatic release notes still work, and which branches are connected to GitHub Pages. Scope: 2026-11. [src: raw/meetings/2026_11_25.md]

### What is mashlib and which repositories does it contain?

mashlib (`mashlib.js`) is "a solid-compatible code library of application-level functionality for the world of Solid" that compiles solid-logic, pane-registry, solid-ui and solid-panes. It backs the SolidOS Databrowser Frontend, the stand-alone Databrowser Webapp and the Data-Kitchen desktop app. Scope: README snapshot 2026-12-15, mixed interface. [src: raw/docs/mashlib/README.md] See [mashlib](concepts/mashlib.md), [SolidOS repositories](analyses/repositories.md).

### What is SolidOS, and which names does it go by?

"SolidOS is an Operating System for Solid." It is also known as Data Browser or Databrowser and at times as mashlib, depending on the flavour: Databrowser Frontend, Databrowser Webapp, Data-Kitchen, or the software stack. Scope: README snapshot 2026-12-15, mixed interface. [src: raw/docs/solidos/README.md] See [SolidOS](concepts/solidos.md).

### In which order are the SolidOS repositories released?

The 2022 checklist gives a strict order: rdflib, solid-logic, solid-ui, the pane repositories, solid-panes, mashlib, NSS, solidos. The 2026 release how-to describes an orchestrator that publishes the chain from one manual GitHub Actions trigger and releases mashlib after solid-panes. Which of the two is authoritative today is not documented. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md] [src: raw/docs/solidos/RELEASE-HOWTO.md] See [Release process](analyses/release-process.md).

### When was the NLnet grant awarded, and what did it deliver?

The solidosUI hot-topic page says SolidOS received an NLnet grant in September 2025; the milestone posts then report the Node 20 and dependency update (1.a), code modernization with mashlib 2.0.0 (1.b), CSS and accessibility (2.d), profile editor and address book (2.e, 2.j), profile pane refactor (2.k), RDF forms decision (1.c), a Web Components design system with Storybook (3.m, 3.p), components in panes and theming (3.n, 3.o, mashlib 3.0.0) and the new layout and file explorer (2026-11). Scope: 2025-09 to 2026-11. [src: raw/docs/project-pod/solidosUI.html] [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html] See [NLnet grant milestones](analyses/nlnet-grant-milestones.md).

### What is the branching model of the SolidOS repositories?

`main` is stable, `staging` is the always-deployable integration branch, and feature branches merge into `staging` only (agreed 2026-05-18 and 2026-05-20); on 2026-11-25 the team decided to make staging the default branch on all repositories. Scope: 2026-05 to 2026-11. [src: raw/meetings/2026_05_18.md] [src: raw/meetings/2026_05_20.md] [src: raw/meetings/2026_11_25.md] See [Release process](analyses/release-process.md).

### What happened to the Sharing pane between 2026-06 and 2026-12?

It was renamed "manage access" (2026-08-26), reworked from a pane into a standalone dialog in the NLnet layout work, deferred from release 3.1.0 (2026-11-04) and reported merged on 2026-12-02 with general access limited to "folder and contents". Scope: 2026, new interface. [src: raw/meetings/2026_08_26.md] [src: raw/meetings/2026_11_04.md] [src: raw/meetings/2026_12_02.md] [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html] See [Sharing pane](concepts/sharing-pane.md).

### Which formats does the human-readable pane support?

Dokieli, HTML, plain text, PDF, MP4, Markdown, JSON and Word, according to the 2026-11 layout post; the 2026-11-18 meeting says Markdown and document panes were merged into it. Scope: 2026-11, new interface. [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html] [src: raw/meetings/2026_11_18.md] See [Human-readable pane](concepts/human-readable-pane.md).

A pane is registered in the pane registry. In the standard setup all normal panes are loaded into it in one place in solid-panes, and a pane repository can be imported in solid-panes' `src/registerPanes.js` or added under its `src/` tree; other apps can insert their own panes. Scope: README snapshots 2026-12-15. [src: raw/docs/pane-registry/README.md] [src: raw/docs/solid-panes/README.md] See [Pane](concepts/pane.md).

### How does a SolidOS app check whether the user is logged in?

Use `authn.currentUser()` to decide whether the user should have access; use `authSession.info.webId` only during operations on the session itself, and `await authn.checkUser()` to activate a session after login. Scope: developer doc dated 2022-08, may be outdated. [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md] See [Authentication and fetching](analyses/authentication-and-fetching.md).

### How does the databrowser store a chat or an address book on a Pod?

As RDF documents with typed subjects, for example a chat is a `mee:LongChat` and an address book a `vcard:AddressBook`. Scope: conventions document 2025-09. [src: raw/docs/solid-panes/docs/conventions.md] See [Data conventions](analyses/data-conventions.md).

### What decides whether the navbar and profile heading are shown?

Pure rules in solid-panes: the navbar is hidden for the logged-in viewer's own profile and URLs inside their storages, and by the account menu; the heading is full on the profile pane and compact elsewhere, showing the pod owner unless the owner is the viewer. Scope: solid-panes docs 2026-11, interface not stated. [src: raw/docs/solid-panes/docs/navigation-design.md] See [Navigation in solid-panes](analyses/navigation.md).

### Where do contributors find the rules for AI-assisted commits?

Code that is 100% AI-written needs attribution in the commit (prompt, summary, co-author line); tests, refactoring and small bug fixes do not. As of June 2026 Copilot in VS Code is the preferred tool. [src: raw/docs/solidos/documentation/guidelines/AI_guidelines.md] See [Contributing guidelines](analyses/contributing-guidelines.md).
