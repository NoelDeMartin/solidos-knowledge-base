# Known issues

This file tracks unresolved issues and caveats discovered during maintenance.

## Current status

Open items from the 2026-11-25 team meeting (period 2026-11, new interface). Each is unresolved in the source; check newer sources before treating it as current. [src: raw/meetings/2026_11_25.md]

- **Dynamic pane registration:** the query-string method is acknowledged as a security problem, and a uniform, secure, well-defined approach is not done. The team plans to look into dynamically loaded panes before the Solid Symposium in May 2027. Related: [Pane](concepts/pane.md).
- **Image/video vs human-readable pane:** separate panes restored; merging or splitting postponed until dynamic panes. Related: [Human-readable pane](concepts/human-readable-pane.md).
- **docx:** key decisions say move to an office pane in a separate branch; the detailed discussion calls it a proposal needing more discussion, and a maintainer noted docx cannot be deleted because of an old XML issue. Related: [Human-readable pane](concepts/human-readable-pane.md).
- **Sharing pane:** ownership and ACP levels to be put to the community; folder versus contents default; role renames; "showing folders and files based on permissions" has no recorded decision. Implementation status of the listed items is not documented. Related: [Sharing pane](concepts/sharing-pane.md), [Access control](concepts/access-control.md).
- **Three-dot menu:** Delete and later public/private index settings are planned for it; "internal" is not defined in the source. Related: [Three-dot menu](concepts/three-dot-menu.md).
- **Default branch:** tags, automatic release notes and GitHub Pages branches must be confirmed before staging becomes the default.
- **Release 3.2.0:** waits for the file explorer to be finished; a maintainer objected to the "320 next" tagging because it could block a 3.1.x fix release. Related: [File explorer](concepts/file-explorer.md).
- **Dependencies:** minor updates are done on staging; major production dependency updates (especially TypeScript) are deferred.

## Open items from the team meetings (to 2026-12-16)

Taken from the latest meeting digests; see the digest pages in [index.md](index.md) for earlier periods. Scope: 2026, new interface unless stated.

- **Grant status:** the NLnet follow-up grant was not awarded; the current grant runs through the end of March (2027, resolved from the 2026-12-16 reference date). [src: raw/meetings/2026_12_16.md]
- **Dynamic panes:** registration and permissions need consensus and a dedicated meeting was agreed; the interface and theming for solidcommunity.net take priority. Related: [Pane](concepts/pane.md). [src: raw/meetings/2026_12_16.md]
- **Sharing:** the first release limits general access to "folder and contents"; the notes give two different mappings of "editor", and anyone-with-the-link edit for contents only cannot yet be expressed. Related: [Sharing pane](concepts/sharing-pane.md). [src: raw/meetings/2026_12_02.md]
- **mashlib versions (resolved):** the GitHub release list shows 3.1.0 on 2026-11-16, 3.1.1 on 2026-11-18 and 3.1.2 on 2026-11-23, and no 3.7.2; the "3.7.2" in the 2026-11-25 notes is most likely 3.1.2 (inference). Related: [mashlib](concepts/mashlib.md), [mashlib releases](analyses/mashlib-releases.md). [src: raw/releases/mashlib.md] [src: raw/meetings/2026_11_25.md]
- **Solid Symposium year (resolved):** the 2026-12-16 notes say "May 2026", but they are dated 2026-12-16 and the symposium is held each May; the 2026-11-04 notes place the next edition in St. Gallen in May of the following year, so May 2027 is meant (inference from the URL date, rule in AGENTS.md section 11.1). The 2026 edition took place in London on 2026-05-01. [src: raw/meetings/2026_12_16.md] [src: raw/meetings/2026_11_04.md] [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]
- **Moving and deleting resources:** "move" and drag-and-drop URL moves are deferred because changing URLs breaks incoming links. Related: [Resource](concepts/resource.md). [src: raw/meetings/2026_09_23.md] [src: raw/meetings/2026_12_09.md]
- **File explorer:** still the largest open grant item (2026-11-25: about 1 to 2 months). Related: [File explorer](concepts/file-explorer.md). [src: raw/meetings/2026_11_25.md]

## Open items in the developer docs

Documented in `raw/docs/` (READMEs and docs snapshotted 2026-12-15); check newer sources before treating them as current.

- **Navigation limits:** pod discovery is heuristic (assumes `profile/card#me`); pods without a `pim:Storage` triple in the profile are not recognised as the viewer's pod; the Navigation API gap affects Safari and iOS 16.4 to 26.1 and Firefox 114 to 146; a real browser and mashlib's tests are not covered by automated tests. Related: [Navigation in solid-panes](analyses/navigation.md). [src: raw/docs/solid-panes/docs/navigation-design.md]
- **profile-pane refactor:** seven test suites are temporarily skipped during the refactor and the follow-up checklist is open. [src: raw/docs/profile-pane/docs/refactor-test-plan.md]
- **Accessibility audits:** browser-level audits (Lighthouse, Playwright or Cypress with axe) are not wired into the profile-pane scripts, so manual checks are required. Related: [Contributing guidelines](analyses/contributing-guidelines.md). [src: raw/docs/profile-pane/README.md]
- **issue-pane:** a tracker can only be created by writing a Turtle config file; a `mintNew` method for the UI is wished for. Only ESLint runs as tests. Related: [Data conventions](analyses/data-conventions.md). [src: raw/docs/issue-pane/README.md] [src: raw/docs/issue-pane/docs/Configuration.md]
- **Dynamic panes:** the pane registry and solid-panes README state the goal of panes loaded according to user preference or advertised in Turtle data; the sources do not say it is done. Related: [Pane](concepts/pane.md). [src: raw/docs/pane-registry/README.md] [src: raw/docs/solid-panes/README.md]
- **Release docs of different age:** the 2022 dependency and release guideline and the 2026 release how-to describe different mechanisms (manual checklist and release script versus orchestrator); which one is authoritative today is not documented. Related: [Release process](analyses/release-process.md). [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md] [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Event and Link conventions:** the data conventions document marks both as `TODO`. Related: [Data conventions](analyses/data-conventions.md). [src: raw/docs/solid-panes/docs/conventions.md]

## Documentation gaps

Documented only in the legacy guide (old interface); the new-interface meaning is not documented: [File tree](concepts/file-tree.md). [src: raw/user-guide-legacy/README.md]

Documented in the legacy guide and, in general terms, in the 2026 developer docs, with no statement of how the interface changed: [Pod](concepts/pod.md), [Storage](concepts/storage.md). [src: raw/user-guide-legacy/README.md] [src: raw/docs/solid-panes/docs/navigation-design.md]

The 2026-06-24 and 2026-08-19 meetings label the new-interface [Storage menu item](concepts/storage-menu-item.md) "Storage"; that it replaces "Your storage" everywhere is a maintainer statement not yet in any raw source (TODO: unsourced). [src: raw/meetings/2026_06_24.md] [src: raw/meetings/2026_08_19.md]

Not documented in any raw source: what the image pane does. ACP is expanded and described in the ACP specification (see [Access control](concepts/access-control.md)); the `mashlib` README defines [mashlib](concepts/mashlib.md). [src: raw/docs/specs/acp-specification.html] [src: raw/docs/mashlib/README.md]

No user documentation for the new interface exists yet: the 2026-11 layout post says "A user guide will follow", the 2026-05 Solid Symposium slides list developer and user documentation as "To do", and a maintainer confirmed on 2026-12-16 that none exists. The only user guide in `raw/` is the legacy one (old interface). [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html] [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]

Alternative labels in `config/taxonomy.ttl` that no raw source supports (proposed for human review, not removed): Data pane, Personal Online Data, code pane, code viewer, Resource tree, Sharing tool.
