---
type: concept
title: CI
description: Automation around building, testing and releasing the SolidOS repositories, such as the release orchestrator, dependency updates and end-to-end tests.
sources:
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
  - resource: ../../raw/blog/2025/Milestone1b.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_06_17.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_06_26.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_02.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#CI
---

# CI

CI covers the automation around building, testing and releasing the SolidOS repositories. Its parts in the sources are repository `ci.yml` workflows, a shared dependency-sync workflow, the [Release orchestrator](release-orchestrator.md), the [Staging branch workflow](staging-branch-workflow.md) and, planned, end-to-end tests.

## Names

"CI"; altLabels "Continuous integration", "CI/CD", "Release automation". "CI/CD" is used in the grant blog posts [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].

## What the sources say

- Repository CI: each repository's `ci.yml` runs tests and build, and publishes `@latest` to npm when a version bump lands on `main` [src: raw/docs/solidos/RELEASE-HOWTO.md]. The 2022 guidelines say the `main` branch of each repository should be green in GitHub CI before a release [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].
- Dependency sync: a shared `update-solidos-deps.yml` pins declared SolidOS dependencies to the `dev` build when newer, else `latest`, and commits the change [src: raw/docs/solidos/RELEASE-HOWTO.md].
- Node versions: all CI/CD actions moved to Node 20 in the first grant milestone (2025) [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html]; the guidelines say the Node version in CI should stay at least one version behind the latest release while still in LTS [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].
- Milestone 1b (2025): unified GitHub Actions publishing, Dependabot updates merged on green builds, and "Automated Mashlib release orchestration" listed as a future idea [src: raw/blog/2025/Milestone1b.html].
- October 2026: "Orchestrating CI and CD" and "Moving to a staging development process" are listed as work done outside the grant [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Dependabot: on 2026-06-10 it was confirmed that Dependabot cannot target `staging` and only works on the default branch [src: raw/meetings/2026_06_10.md]. This is one reason for the default-branch decision of 2026-11-25 [src: raw/meetings/2026_11_25.md].
- Staging CI: in 2026-06 a CI workflow update was meant to keep `staging` from breaking [src: raw/meetings/2026_06_24.md]; a request for CI builds of the staging branch across all repositories was raised on 2026-06-17 [src: raw/meetings/2026_06_17.md].
- Ecosystem CI (2026-06-26): a nightly build of the whole stack was proposed; the maintainer in charge agreed to work on automating it, with deployment to test servers [src: raw/meetings/2026_06_26.md]. A daily build of staging on test servers is listed in the 2026-12-02 notes [src: raw/meetings/2026_12_02.md].
- End-to-end tests: decided on 2026-11-25 to eventually run in the orchestration before test-server deployment and fail the deployment on error; a maintainer was to assess how plausible this is [src: raw/meetings/2026_11_25.md]. Not yet documented as done.

## History

- 2026-06-17: priority on an authentication and build-system release; staging CI requested [src: raw/meetings/2026_06_17.md].
- 2026-06-26: ecosystem CI and nightly builds decided [src: raw/meetings/2026_06_26.md].
- 2026-11-25: end-to-end tests planned to join the orchestration [src: raw/meetings/2026_11_25.md].

## Related

[Release orchestrator](release-orchestrator.md), [Staging branch workflow](staging-branch-workflow.md), [Mashlib](mashlib.md), [Release process](../analyses/release-process.md).
