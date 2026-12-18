---
okf_version: "0.3"
title: SolidOS knowledge base
description: LLM-maintained map and synthesis of public SolidOS sources (docs, issues, meetings, legacy user guide). Start here for SolidOS questions, then follow citations to raw sources.
license: MIT
---
# Wiki index

Canonical entry point. Read this first, then the pages, then follow each page's citations to `raw/`. Every page is a map and synthesis layer; exact details are in the cited raw files.

## Concept pages

One page per concept of `config/taxonomy.ttl`. Concept pages carry no scope block; version, period and interface are stated on each claim.

- [Access control](concepts/access-control.md): The access control standards (Web Access Control and Access Control Policy) that decide who may read or change a resource.
- [Account menu](concepts/account-menu.md): Menu of the logged-in user in the page chrome, described together with the navbar in the solid-panes navigation design.
- [Authentication](concepts/authentication.md): Identifying a user to a server so that access can be granted; in the SolidOS stack it is handled by the authentication library.
- [Authentication library](concepts/authentication-library.md): The library the SolidOS stack uses for login and sessions (the authn and authSession exports of solid-logic).
- [Chat pane](concepts/chat-pane.md): Pane for chats stored in a Pod (mee:LongChat; messages in one document or in dated documents).
- [CI](concepts/ci.md): Automation around building, testing and releasing the SolidOS repositories, such as the release orchestrator, dependency updates and end-to-end tests.
- [Community Solid Server](concepts/css.md): A Solid server whose strict N3 Patch handling led rdflib.js to prefer SPARQL update; meeting notes name the CSS versions in use but state no test matrix.
- [Contacts pane](concepts/contacts-pane.md): Pane that displays a personal contact and address books (vcard:AddressBook).
- [Container](concepts/container.md): A container resource is a hierarchical collection of resources that contains other resources, including containers.
- [Dashboard](concepts/dashboard.md): Start view of the databrowser that designers rank among their priorities; its design is not part of the NLnet grant.
- [Data-Kitchen](concepts/data-kitchen.md): Flavour of SolidOS that is a stand-alone desktop app which imports mashlib.js.
- [Delete](concepts/delete.md): Action that removes a resource or container; in 2026-12 it moved out of the Under the hood pane into the three-dot menu with a single "cannot be undone" confirmation.
- [Design system](concepts/design-system.md): Shared visual language and primitive styles for SolidOS, imported into mashlib from solid-ui in v3.0.0.
- [Dynamic panes](concepts/dynamic-panes.md): Idea that panes are loaded dynamically by user preference instead of being bundled; the current pane registry is judged sufficient for now.
- [Fetcher](concepts/fetcher.md): Authenticated fetching inside the stack; stack code should use fetcher.webOperation() and not window.fetch or cross-fetch directly.
- [File explorer](concepts/file-explorer.md): SolidOS feature made of a tree on the left and, on the right, a pane that renders the selected item; rendered when the Storage menu item is clicked.
- [File explorer provider](concepts/file-explorer-provider.md): solid-ui component under which the storage is mounted (via composeExplorer) so that provider and pane share the store, the resource URI and the editor registration.
- [File tree](concepts/file-tree.md): Tree on the left side of the file explorer.
- [Human-readable pane](concepts/human-readable-pane.md): Pane for text-oriented content types (HTML, Markdown, JSON, plain text, iframe) whose scope is under discussion.
- [Image pane](concepts/image-pane.md): Pane for image resources, kept separate from the human-readable pane by a 2026-11-25 decision.
- [Issue tracker](concepts/issue-tracker.md): Pane for issue trackers and bug editing, configured by a Turtle config file typed wf:Tracker, with no UI to create a tracker yet.
- [JavaScript Solid Server](concepts/jss.md): A Solid server reported in 2026 to run SolidOS, with ACL conditions and payment conditions; documented only in meetings.
- [Linked Web Storage](concepts/lws.md): An emerging standard expected to stay compatible with Solid, in its first phase and using a different patch format; documented only in meetings.
- [Manage access](concepts/manage-access.md): The interface to change the access of a Solid resource or container.
- [mashlib](concepts/mashlib.md): The repository and package that aggregates all the panes; releases are created from it and it is the package installed on the server.
- [Navbar](concepts/navbar.md): Navigation bar at the top of the page that the team wants to become a standalone web component.
- [Navigation](concepts/navigation.md): The parts of the page that let a user move around SolidOS and decide what it shows when a URL is opened or the page is reloaded.
- [NLnet grant](concepts/nlnet-grant.md): Grant that funds the 2025 and 2026 SolidOS work (layout, file explorer, RDF forms); the current grant runs to the end of March and the follow-up was not awarded.
- [Node Solid Server](concepts/nss.md): An older Solid server released together with mashlib and still named in the SolidOS stack README.
- [Office pane](concepts/office-pane.md): Planned dedicated pane for Word (.docx) rendering; whether it will exist is still a proposal.
- [Pane](concepts/pane.md): UI component registered in solid-panes that displays data according to its type.
- [Pane registry](concepts/pane-registry.md): Index that holds all loaded panes, whether statically or dynamically loaded.
- [Pane selection](concepts/pane-selection.md): Choice of which pane renders the selected item; the sources document the pane-asks-whether-it-renders mechanism, not a fixed container-then-content-type rule.
- [Pin](concepts/pin.md): Proposed action to pin files, containers and trackers into a public or private index.
- [Pivot](concepts/pivot.md): A server the team builds and uses for tests, bundling a Community Solid Server version with the latest mashlib.
- [Pod](concepts/pod.md): Where a user's data is stored; created together with a WebID, and the profile links to it.
- [Preference pane](concepts/preference-pane.md): Pane for a user's preferences; its styling was moved into separate CSS files in 2026-12.
- [Profile heading](concepts/profile-heading.md): Heading area of the page that shows the profile of what is currently displayed, full or compact depending on context.
- [Profile pane](concepts/profile-pane.md): Pane that shows and edits a person's WebID profile, with an explicit Edit mode that the source pane copied.
- [RDF forms](concepts/rdf-forms.md): Forms rendered by solid-ui from descriptions in the UI ontology; the 2026 NLnet work keeps them in solid-ui and rebuilds them as RDF-driven Web Components.
- [Release orchestrator](concepts/release-orchestrator.md): The automated release process of the 2026 release how-to, which replaces the manual checklist of the 2022 guidelines; whether the 2022 script is still used is not documented.
- [Resource](concepts/resource.md): A resource is the target of an HTTP request identified by a URI.
- [Social pane](concepts/social-pane.md): Pane for a user's friends; social designs are not covered by the NLnet grant.
- [Solid Desktop App](concepts/solid-desktop-app.md): SolidOS packaged as a stand-alone desktop application; the sources name only Data-Kitchen for it and say little else.
- [Solid server](concepts/solid-server.md): A server that hosts Pods and serves SolidOS; the SolidOS stack runs on Node Solid Server, Community Solid Server or any Solid-compliant server.
- [Solid standards](concepts/solid-standard.md): Specifications of the Solid ecosystem that SolidOS implements or relies on, such as the Solid Protocol, authentication and access control.
- [solid-logic](concepts/solid-logic.md): Core business logic of SolidOS, usable by any web app, separated from UI components.
- [solid-panes](concepts/solid-panes.md): Repository and package that loads the standard panes into the pane registry and holds the navigation, navbar and layout code.
- [solid-ui](concepts/solid-ui.md): Repository and package of UI building blocks in the SolidOS stack, including the Forms code and the design system.
- [SolidOS](concepts/solidos.md): SolidOS is the browser-based user interface and project name for the Solid data browser, previously marketed as the Databrowser.
- [SolidOS stack](concepts/solidos-stack.md): The set of repositories that SolidOS is built from, with mashlib compiling the others into one library.
- [Source pane](concepts/source-pane.md): Pane for viewing and editing the source of a resource, with syntax checking of data files before saving.
- [Staging branch workflow](concepts/staging-branch-workflow.md): A workflow in which staging is main plus a prerelease version and the integration branch; staging was decided as the default branch so newcomers' PRs target it and Dependabot can be enabled.
- [Stand-alone web app](concepts/standalone-web-app.md): SolidOS as a stand-alone web app (static/browse.html) that is not tied to one Solid server's frontend.
- [Storage menu item](concepts/storage-menu-item.md): Menu item that renders the file explorer when clicked; called "Your storage" in the old interface.
- [Three-dot menu](concepts/file-actions-menu.md): Explorer menu where the meeting notes plan to place delete and, later, the setting of public and private indexes.
- [toolkit](concepts/toolkit.md): Package with shared build and development configuration for panes.
- [Trash](concepts/trash.md): Folder in the new file explorer prototype to which items are moved before they can be permanently deleted.
- [Type index](concepts/type-index.md): A Solid registry in the profile that lists where data of a type is stored in the Pod; meetings of 2026 say only four panes use type indexes.
- [Video pane](concepts/video-pane.md): Pane for video resources, kept separate from the human-readable pane by a 2026-11-25 decision; only one source covers it.
- [Web Components](concepts/web-components.md): Standalone UI elements used to rebuild SolidOS parts, for example a code editor, an access control dialog, an error state widget and the planned standalone navbar.
- [WebID](concepts/webid.md): The identity a user creates together with a Pod; the profile document returned when it is dereferenced holds the links to the Pod.

## Analyses

Synthesis across sources. Each carries `x-solidos-scope`.

- [Authentication and fetching in SolidOS](analyses/authentication-and-fetching.md): How SolidOS code handles login (the 2021 authentication upgrade filed as "DPoP"), the rdflib fetcher, private resources, and where authentication logic lives in solid-logic.
- [Blog posts on Linked Data frontends and forms](analyses/blog-posts-linked-data-frontends.md): What the 2021 public-data post (three versions), the four 2022 posts and the 2026 Solid Symposium SolidOS talk argue, and what each says about SolidOS or forms.
- [Contributing guidelines (coding, testing, AI)](analyses/contributing-guidelines.md): Contributor rules for the SolidOS repositories from the coding, testing and AI guidelines.
- [Data conventions of the databrowser and the issue tracker](analyses/data-conventions.md): How the databrowser stores profile, address book, notepad, chat, meeting and other tool data as RDF on a Pod, and how an issue tracker is configured.
- [Forms and the visual language of the databrowser](analyses/forms-and-visual-language.md): What the solid-ui Forms documents, the form ecosystem note, the forms intro, the Forms talk and the solid-panes Visual Language note say.
- [Legacy user guide (old interface feature map)](analyses/legacy-user-guide.md): Feature and naming map of the legacy SolidOS Databrowser Frontend user guide, which describes the old interface, with the old names stated and the gaps for the new interface.
- [Mashlib releases](analyses/mashlib-releases.md): All 48 GitHub releases of mashlib from v0.7.19 (2019-06-06) to v3.1.2 (2026-11-23), with a check of version numbers named in team meetings against the list.
- [Team meetings 2021-10-20 to 2022-06-22](analyses/meetings-2021-10-20-to-2022-06-22.md): Digest of 33 SolidOS team meeting notes from October 2021 to June 2022, with decisions, versions, monthly topics and open items.
- [SolidOS team meetings, 2022-06-29 to 2023-02-22](analyses/meetings-2022-06-29-to-2023-02-22.md): Digest of 32 SolidOS team meeting notes from late June 2022 to late February 2023, covering discovery code, the CSS migration, contacts data model, mashlib releases and team planning.
- [SolidOS team meetings, 2023-03-01 to 2023-12-13](analyses/meetings-2023-03-01-to-2023-12-13.md): Digest of 33 SolidOS team meeting notes from March to December 2023, covering decisions, version numbers, monthly topics and open items.
- [Team meetings 2024-01-10 to 2026-05-13](analyses/meetings-2024-01-10-to-2026-05-13.md): Digest of 41 SolidOS team meeting notes from January 2024 to May 2026, covering decisions, versions and topics by month.
- [SolidOS team meetings, 2026-05-18 to 2026-06-17](analyses/meetings-2026-05-18-to-2026-06-17.md): Digest of seven SolidOS team meetings held between 18 May and 17 June 2026, covering the staging branch workflow, authentication library migration, web components and design system, and file explorer design.
- [SolidOS team meetings, 2026-06-24 to 2026-09-09](analyses/meetings-2026-06-24-to-2026-09-09.md): Digest of 13 weekly SolidOS team meetings from late June to early September 2026, covering the new navigation layout, CI and dependency policy, the File Explorer and Source Pane redesign, UVDSL authentication releases and delete semantics.
- [SolidOS team meetings, 2026-09-16 to 2026-11-25](analyses/meetings-2026-09-16-to-2026-11-25.md): Digest of eight SolidOS team meeting notes covering the mashlib 3.0.0 to 3.1.2 releases, the File Explorer redesign, the 3.1.0 release scope, LWS and CSS discussions, dynamic panes and the staging-default-branch decision.
- [SolidOS team meetings, 2026-12-02 to 2026-12-16](analyses/meetings-2026-12-02-to-2026-12-16.md): Digest of the three SolidOS team meetings held in December 2026, covering decisions on sharing, delete, pin, hosting, theming and releases.
- [Navigation design in solid-panes](analyses/navigation-design.md): How the databrowser decides what the page shows, with the rules for the navbar, account menu, profile heading and file explorer header, and the documented limits.
- [NLnet grant milestones](analyses/nlnet-grant-milestones.md): Milestone-by-milestone summary of the NLnet grant work on SolidOS as reported in the team's 2025 and 2026 milestone blog posts, with the grant's end date and follow-up status as the meeting notes state them.
- [Pane documentation catalog](analyses/pane-docs-catalog.md): One cited paragraph per pane README (meeting, folder, activitystreams, markdown, contacts, source, profile) and what each says about tests and tooling.
- [SolidOS project vision, goals and hot topics](analyses/project-vision.md): What the SolidOS project pod and the Solid Symposium 2026 talk say about the project's vision, goals and focus topics, ordered from the oldest to the newest material.
- [Release process (2026 orchestrator and 2022 guideline)](analyses/release-process.md): Two descriptions of how the SolidOS stack is released, the 2026 release orchestrator how-to and the 2022 manual dependency and release guideline, with their differences noted.
- [SolidOS repositories and their roles](analyses/repositories.md): The five repositories of the SolidOS stack, the pane-registry and other repositories named in their READMEs, and what each is for.
- [Solid specifications (Solid Protocol and Access Control Policy)](analyses/solid-specs.md): What the two specification snapshots in raw/docs/specs are (Solid Protocol 0.11.0 of 2024-05-12 and the ACP Editor's Draft of 2022-09-29), their main sections and key terms.

## Other

- [Known issues](known-issues.md): what the sources leave open, undocumented or unsourced.
- [FAQ](faq.md): short cited answers.
- [Glossary](glossary.md): terms and old names mapped to concept pages.
- [Decisions](decisions/README.md): repository decisions.
- [Log](log.md): ingest, query and lint history.
- Raw evidence: `raw/`. RDF metadata: `config/`.
