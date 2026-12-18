# FAQ

Short answers that point to the pages and raw files behind them. For exact details follow the citations. Each answer states its interface scope. Unanswered points are in [known issues](known-issues.md).

## What is the latest mashlib release?

v3.1.2, published 2026-11-23, is the latest of the 48 GitHub releases held in `raw/` (releases list fetched 2026-12-16) [src: raw/releases/mashlib.md]. A "mashlib 3.7.2" in the 2026-11-25 notes has no release and is read as a slip for 3.1.2 (inference) [src: raw/meetings/2026_11_25.md]. See [mashlib releases](analyses/mashlib-releases.md) and [Mashlib](concepts/mashlib.md).

## Is "Storage" the same as "Your storage"?

Yes for the menu entry: "Storage" is the new-interface name and "Your storage" the old-interface name (legacy guide, 2022-11-19) [src: raw/docs/solid-panes/docs/navigation-design.md], [src: raw/user-guide-legacy/README.md]. See [Storage menu item](concepts/storage-menu-item.md). The Pod as the place where data lives is a different concept: [Pod](concepts/pod.md).

## Where do I delete a resource in the new interface?

A decision of 2026-12-09 moved Delete out of the Under the hood pane into the three-dot menu, and the 2026-12-16 round table reports it as added (new interface) [src: raw/meetings/2026_12_09.md], [src: raw/meetings/2026_12_16.md]. In the old interface the legacy guide describes deleting via the Under the Hood view (old interface, guide 2022-11-19) [src: raw/user-guide-legacy/README.md]. See [Delete](concepts/delete.md) and [Three-dot menu](concepts/file-actions-menu.md).

## How is SolidOS released?

The 2026 release how-to describes an orchestrated, configuration-driven release (new tooling, 2026-11-24); the 2022 guideline describes a manual checklist (2022-07-22). The sources do not say which parts of the 2022 process still apply [src: raw/docs/solidos/RELEASE-HOWTO.md], [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]. See [release process](analyses/release-process.md) and [Release orchestrator](concepts/release-orchestrator.md).

## Which branch do pull requests target?

A decision of 2026-11-25 makes `staging` the default branch so that newcomers' pull requests target it and Dependabot can be enabled; whether this has been carried out is not documented [src: raw/meetings/2026_11_25.md]. See [Staging branch workflow](concepts/staging-branch-workflow.md).

## Is the source pane editable?

The sources conflict: Edit, Save and Cancel were decided on 2026-06-10, while on 2026-07-29 the pane was to become a read-only viewer without Edit (new interface) [src: raw/meetings/2026_06_10.md], [src: raw/meetings/2026_07_29.md]. See [Source pane](concepts/source-pane.md).

## When does the NLnet grant end?

The blog posts do not give an end date. The meeting of 2026-07-29 says the grant runs to the end of 2026 and the meeting of 2026-12-16 says "end of March" without a year, read as March 2027 (inference); the follow-up grant was not awarded [src: raw/meetings/2026_07_29.md], [src: raw/meetings/2026_12_16.md]. See [NLnet grant](concepts/nlnet-grant.md) and [grant milestones](analyses/nlnet-grant-milestones.md).

## Which Solid specifications are in the knowledge base?

Solid Protocol 0.11.0 (dated 2024-05-12) and the Access Control Policy Editor's Draft (2022-09-29) [src: raw/docs/specs/solid-protocol-0.11.0.html], [src: raw/docs/specs/acp-specification.html]. See [Solid specifications](analyses/solid-specs.md). Whether SolidOS supports ACP is not documented.

## Does a user guide exist for the new interface?

No; a maintainer said on 2026-12-16 that no user documentation exists yet for the new interface. The legacy guide describes the old interface only [src: raw/meetings/2026_12_16.md], [src: raw/user-guide-legacy/README.md]. See [legacy user guide](analyses/legacy-user-guide.md).

## Does "mashlib" mean the library or the app?

Both occur in the sources. The taxonomy keeps two concepts: [Mashlib](concepts/mashlib.md) for the repository and package, and [SolidOS](concepts/solidos.md) for the app, as the stack README says SolidOS is "at times" called mashlib [src: raw/docs/solidos/README.md].
