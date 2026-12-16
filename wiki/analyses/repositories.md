# SolidOS repositories

## Question

Which repositories make up SolidOS, what does each one contain, and how do they depend on each other?

## Answer

Scope: the repository READMEs and docs as snapshotted in `raw/docs/` on 2026-12-15 (interface: mixed; the sources do not say which interface a pane README describes). The `solidos` README names five repositories as the SolidOS stack: rdflib.js, solid-logic, mashlib, solid-panes and solid-ui. [src: raw/docs/solidos/README.md] The release order adds the individual pane repositories and NSS. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]

### Stack libraries

- **solid-logic:** "core business logic of SolidOS which can be used for any webapp". It was created to separate core Solid logic from UI components, so that other UI libraries or non-web apps such as CLI tools can reuse it; the "chat with me" feature, which needed logic shared between chat-pane and profile-pane, prompted its creation. Common exports include `solidLogicSingleton`, `store`, `authn`, `authSession`, `createTypeIndexLogic` and error classes. Stack: TypeScript, Vite, Vitest, ESLint. A release is made by changing the version and pushing directly to main, which triggers the npm release in CI. [src: raw/docs/solid-logic/README.md]
- **solid-ui:** "User Interface widgets and utilities for Solid"; HTML5 widgets connected to a Solid store, including large widgets (chat, table, matrix, form fields) and small ones. It also ships `solid-ui-*` web components (for example button, combobox, account, header) with a theme CSS, a Storybook, and the Forms system (see [Forms and visual language](forms-and-visual-language.md)). Build uses Vite. [src: raw/docs/solid-ui/README.md]
- **pane-registry:** "an index to hold all loaded solid panes, whether statically or dynamically loaded". In the standard setup one place in solid-panes (`registerPanes.js`) loads all normal panes into it; other apps and pane developers can insert their own panes, with dynamic loading by user preference as the stated hope. [src: raw/docs/pane-registry/README.md]
- **solid-panes:** "a set of core solid-compatible applets based on solid-ui" called panes; see [Pane](../concepts/pane.md), [Pane selection](../concepts/pane-selection.md) and [Navigation in solid-panes](navigation.md). [src: raw/docs/solid-panes/README.md]
- **mashlib:** compiles solid-logic, pane-registry, solid-ui and solid-panes into `mashlib.js`; see [mashlib](../concepts/mashlib.md). [src: raw/docs/mashlib/README.md]
- **rdflib.js:** named as a stack repository (JavaScript RDF library for browsers and Node.js) but no rdflib documentation is in `raw/`. [src: raw/docs/solidos/README.md]

### Pane repositories

| Repository | What the README says | Source |
|---|---|---|
| activitystreams-pane | A visualization of Activity Streams types for solid-panes; only the Note type is supported at the time of the snapshot. TypeScript, React, Jest, ESLint; built with `tsc`, webpack only as dev server. | [src: raw/docs/activitystreams-pane/README.md] |
| chat-pane | Solid-compatible chat discussion applet for the solid-panes framework, extracted from the solid-panes monolithic repository; can be deployed stand-alone. | [src: raw/docs/chat-pane/README.md] |
| contacts-pane | Displays a personal contact and address books. JavaScript, Jest, ESLint; dev server on Vite; accessibility tests use `axe-core`/`jest-axe`. | [src: raw/docs/contacts-pane/README.md] |
| folder-pane | Folder browser for a Solid file system: traverse, add folders and objects, upload files by dragging onto the green "+". Dragging a resource shares its URL and does not move or copy it. Deleting a file is done in the Internals pane (cogwheel button). | [src: raw/docs/folder-pane/README.md] |
| issue-pane | Issue tracker and bug editor pane, "very configurable". A tracker is started by writing a Turtle config file; there is no UI to create one yet. See [Data conventions](data-conventions.md). Only ESLint is active as test tooling. | [src: raw/docs/issue-pane/README.md] [src: raw/docs/issue-pane/docs/Configuration.md] |
| markdown-pane | A pane to render, create and edit markdown files. TypeScript, React, Jest, ESLint, Prettier. | [src: raw/docs/markdown-pane/README.md] |
| meeting-pane | "Bring together schedule, people, materials, discussion around a meeting." | [src: raw/docs/meeting-pane/README.md] |
| profile-pane | Displays a personal profile page. TypeScript, lit-html, Jest, ESLint. Emits a `profile-pane-saved` event after a successful section save and reacts to a host-dispatched `profile-heading-saved` event. Has accessibility checklists (see [Contributing guidelines](contributing-guidelines.md)). | [src: raw/docs/profile-pane/README.md] |
| source-pane | Source code editor pane; see [Source pane](../concepts/source-pane.md). | [src: raw/docs/source-pane/README.md] |

### Dependencies

- mashlib compiles solid-logic, pane-registry, solid-ui and solid-panes into one library. [src: raw/docs/mashlib/README.md]
- Panes such as meeting-pane, issue-pane and chat-pane are imported in solid-panes' `src/registerPanes.js`; a new pane can alternatively be added under solid-panes' `src/` tree. [src: raw/docs/solid-panes/README.md]
- A colourful dependency tree is kept as `documentation/solidos_dependencies.svg` in the `solidos` repository; the SVG is not ingested. [src: raw/docs/mashlib/README.md] [src: raw/docs/solidos/README.md]
- The release build order is: rdflib, solid-logic, solid-ui, activitystreams-pane, chat-pane, contacts-pane, folder-pane, issue-pane, meeting-pane, profile-pane, source-pane, solid-panes, mashlib, NSS, solidos. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md] See [Release process](release-process.md).

### Not in `raw/docs/`

The repositories `data-kitchen` (stand-alone desktop app that imports `mashlib.js`), `userguide` (legacy guide, ingested under `raw/user-guide-legacy/`) and `form-playground` are mentioned by the READMEs but are not ingested here. [src: raw/docs/solidos/README.md] [src: raw/docs/mashlib/README.md] [src: raw/docs/solid-ui/docs/FormsReadme.md]

## Evidence

- `raw/docs/solidos/README.md`
- `raw/docs/mashlib/README.md`
- `raw/docs/solid-logic/README.md`, `raw/docs/solid-ui/README.md`, `raw/docs/solid-panes/README.md`, `raw/docs/pane-registry/README.md`
- the pane READMEs under `raw/docs/*-pane/README.md`
