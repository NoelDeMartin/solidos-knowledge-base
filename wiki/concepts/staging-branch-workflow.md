---
type: concept
title: Staging branch workflow
description: A workflow in which staging is main plus a prerelease version and the integration branch; staging was decided as the default branch so newcomers' PRs target it and Dependabot can be enabled.
sources:
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/meetings/2026_05_18.md
  - resource: ../../raw/meetings/2026_05_27.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_12_02.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#StagingBranchWorkflow
---

# Staging branch workflow

In this workflow pull requests are merged into a `staging` branch, which is the integration branch and the source of test deployments; releases are promoted from staging to `main`. The release how-to defines the branch precisely: "`staging` = `main` + a prerelease version", with the invariant that `origin/main` is an ancestor of `origin/staging` [src: raw/docs/solidos/RELEASE-HOWTO.md].

## Names

"Staging branch workflow" (no exact hit in the sources), "staging branch", "staging", "default branch", "default-branch". "Staging" is used throughout the 2026 meetings.

## What the sources say

- Definition agreed on 2026-05-18: staging is the integration branch; PRs target it; it must always be buildable and deployable; feature branches are small and merged into staging only; no direct commits to staging or main [src: raw/meetings/2026_05_18.md].
- Set-up (2026-05-27): staging created from main as a protected branch on the SolidOS repositories, PRs retargeted, releases promoted from staging to main [src: raw/meetings/2026_05_27.md].
- Board label "Ready" means approved and merged to staging, awaiting testing (2026-06-10) [src: raw/meetings/2026_06_10.md].
- Releases: the stable-publish mode of the orchestrator never reads the source branch, so commits only on `staging` cannot reach a `stable-publish` release; a fix living only on staging must be released through npm first [src: raw/docs/solidos/RELEASE-HOWTO.md]. See [Release orchestrator](release-orchestrator.md).
- Mashlib releases carry staging sync pull requests (for example "Sync staging", "Staging version", "Sync/main from staging" in v3.0.0, published 2026-09-29) [src: raw/releases/mashlib.md].
- Dependabot cannot target staging, only the default branch (2026-06-10) [src: raw/meetings/2026_06_10.md].
- Default-branch decision (2026-11-25): make staging the default branch on GitHub for all repositories after a few more days checking side effects. Nothing changes for current developers; PRs from newcomers target staging automatically and Dependabot can work. GitHub Pages use was tied to main and could stay [src: raw/meetings/2026_11_25.md].
- Whether the switch was carried out: not documented. On 2026-12-02 a maintainer was reviewing an AI-checked "change of using staging against main"; this does not say the default was changed [src: raw/meetings/2026_12_02.md].
- A daily build of staging is deployed to test servers (2026-12-02) [src: raw/meetings/2026_12_02.md].
- Grant report: "Moving to a staging development process" was done in 2026 outside the grant (October 2026) [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## History

- 2026-05-18: workshop sets the definition [src: raw/meetings/2026_05_18.md].
- 2026-05-27: staging branches set up [src: raw/meetings/2026_05_27.md].
- 2026-06-10: a merge of main into staging was planned to resolve branch divergence [src: raw/meetings/2026_06_10.md].
- 2026-11-25: decision to make staging the default branch [src: raw/meetings/2026_11_25.md].

## Related

[CI](ci.md), [Release orchestrator](release-orchestrator.md), [Mashlib](mashlib.md), [Release process](../analyses/release-process.md).
