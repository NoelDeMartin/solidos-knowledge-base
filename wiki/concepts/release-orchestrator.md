---
type: concept
title: Release orchestrator
description: The automated release process of the 2026 release how-to, which replaces the manual checklist of the 2022 guidelines; whether the 2022 script is still used is not documented.
sources:
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/meetings/2026_02_25.md
  - resource: ../../raw/meetings/2026_03_25.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ReleaseOrchestrator
---

# Release orchestrator

The release orchestrator is `scripts/release-orchestrator.js` in the solidos repository, driven by `.github/workflows/release.yml`; it "publishes the SolidOS package chain from a single manual Actions trigger" (how-to, commit dated 2026-11-24) [src: raw/docs/solidos/RELEASE-HOWTO.md].

## Names

"Release orchestrator", "release-orchestrator", "Orchestrator". The 2022 guidelines call the older tool a "release script" [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].

## What the sources say

- Modes: `test` (prerelease to npm `@test`), `stable` (direct push, orchestrator publishes), `stable-prepare-pr` (opens the release PR only) and `stable-publish` (PR auto-merged, each repo's `ci.yml` publishes `@latest`) [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Order: repositories are processed in the order of the config; mashlib waits for the new solid-panes version to appear on npm [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Dependency locking: for stable releases the installed versions of packages named in `afterInstall` are written as `^<installed>` in `package.json`, so the published package declares the tested versions [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Preconditions: publishing runs only in GitHub Actions and needs `GIT_PUSH_TOKEN` and `NPM_TOKEN`; locally only `--dry-run` is allowed [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Known gotchas listed in the how-to include that a published version cannot be reused, that `staging` is invisible to `stable-publish`, and that one pre-merge guard function is never called [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Predecessor: the 2022 guidelines give a manual checklist and a strict build order (rdflib, solid-logic, solid-ui, the panes, solid-panes, mashlib, NSS, solidos) and mention a release script that updates all dependencies to major versions, so the manual steps had to come first (commit dated 2022-07-22) [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].
- Whether the 2022 release script is still used: not documented. The 2026 how-to does not mention it.

## History

- 2025 (Milestone 1b blog): "Automated Mashlib release orchestration" listed under ideas for the future [src: raw/blog/2025/Milestone1b.html].
- 2026-02-25: improvements to the CI release orchestrator, used to publish test versions [src: raw/meetings/2026_02_25.md].
- 2026-03-25: orchestrator reported working for both test and production publishing [src: raw/meetings/2026_03_25.md].
- 2026-11-25: end-to-end tests to be considered for the orchestrator; a maintainer attributed two fake releases to orchestrator usage and npm, since resolved [src: raw/meetings/2026_11_25.md].

## Related

[CI](ci.md), [Staging branch workflow](staging-branch-workflow.md), [Mashlib](mashlib.md), [Release process](../analyses/release-process.md).
