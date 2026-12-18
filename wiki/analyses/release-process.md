---
type: analysis
title: Release process (2026 orchestrator and 2022 guideline)
description: Two descriptions of how the SolidOS stack is released, the 2026 release orchestrator how-to and the 2022 manual dependency and release guideline, with their differences noted.
sources:
  - resource: ../../raw/docs/_manifest.csv
  - resource: ../../raw/docs/solidos/RELEASE-HOWTO.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md
  - resource: ../../raw/releases/mashlib.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "orchestrator how-to at solidos commit d881231 (2026-11-24); guideline at commit 6bc755e (2022-07-22); mashlib v3.1.2 is the latest release cited"
  period: 2022-07/2026-11
  interface: mixed
---

# Release process (2026 orchestrator and 2022 guideline)

Two documents in the solidos repository describe releasing the stack. They come from different times and describe different mechanisms. Both are kept; this page does not decide which one is "the" process. Commits and dates: RELEASE-HOWTO.md at d881231, 2026-11-24; dependencies_and_release_guidelines.md at 6bc755e, 2022-07-22 [src: raw/docs/_manifest.csv]. Both files are labelled `status: current` in their headers [src: raw/docs/solidos/RELEASE-HOWTO.md; raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].

## A. The 2026 release orchestrator (RELEASE-HOWTO)

`scripts/release-orchestrator.js`, driven by `.github/workflows/release.yml`, publishes the SolidOS package chain from a single manual Actions trigger (`workflow_dispatch`); the repo list and mode defaults live in `release.config.json` [src: raw/docs/solidos/RELEASE-HOWTO.md]. See [release orchestrator](../concepts/release-orchestrator.md).

**Modes** [src: raw/docs/solidos/RELEASE-HOWTO.md]:

| Mode | Who runs `npm publish` | npm tag |
|---|---|---|
| `test` | orchestrator | `test` |
| `stable` (direct push to target) | orchestrator | `latest` |
| `stable-prepare-pr` (PR, not auto-merged, no publish) | nobody | none |
| `stable-publish` (PR, auto-merged) | each repo's `ci.yml` on `main` | `latest` |

**`stable-publish` in outline.** Per repo, in config order: switch to the target branch; create `release/<pkg>-<timestamp>`; `npm install` and the `afterInstall` steps (this is where released dependencies are pulled in); lock tested dependency versions; run tests and build; bump the patch version (commit `Release <v> [skip ci]`); push and open a PR (required); wait for the PR to merge (auto-merge, up to 20 min); wait for `ci.yml` on the target; poll npm for `name@version` (10 min). It never runs `npm publish` itself: each repository's `ci.yml` publishes `@latest` when a version bump lands on `main`, so only one publisher exists for `latest` [src: raw/docs/solidos/RELEASE-HOWTO.md]. `mashlib` is listed after `solid-panes`, and the orchestrator waits for `solid-panes@<version>` on npm before starting it [src: raw/docs/solidos/RELEASE-HOWTO.md].

**Branches.** `staging` is `main` plus a prerelease version, with the invariant that `origin/main` is an ancestor of `origin/staging`; release changes never go to `main` directly but via a branch and PR; `update-solidos-deps.yml` pins `dev` builds only on non-released branches (`main` and `release/*` are exempt) [src: raw/docs/solidos/RELEASE-HOWTO.md]. `stable-publish` never reads the source branch, so a fix that lives only on `staging` must be released through npm first and then pulled in by `afterInstall` [src: raw/docs/solidos/RELEASE-HOWTO.md]. See [staging branch workflow](../concepts/staging-branch-workflow.md) and [CI](../concepts/ci.md).

**Details worth knowing** (all from the same file): write `@latest` explicitly in `afterInstall` when an upgrade is wanted, because a bare name is a no-op if `package.json` pins an exact version; for `stable` and `stable-publish` the dependencies named in `afterInstall` are rewritten to `^<installed>` and the lockfile refreshed in a commit `chore(release): lock tested dependency versions [skip ci]`; a published npm version cannot be overwritten, so fix forward; prereleases do not satisfy `^` ranges; locally only `--dry-run` is allowed, publishing runs only in GitHub Actions; tokens are `GIT_PUSH_TOKEN`, `GITHUB_TOKEN` and `NPM_TOKEN`; the document lists "known gotchas", among them that the pre-merge guard `ensureMainContainsStableChanges` is defined but never called [src: raw/docs/solidos/RELEASE-HOWTO.md].

**Evidence the flow was used.** The mashlib GitHub releases list entries such as "Release: merge release/mashlib-202611231804 into main" for v3.1.2, published 2026-11-23, matching the `release/<pkg>-<timestamp>` branch pattern (inference from the naming; the releases file does not say the orchestrator produced them) [src: raw/releases/mashlib.md].

## B. The 2022 dependency and release guideline

Written in 2022 (commit date 2022-07-22), it covers Node versions, dependency upgrades and a manual release checklist [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md].

- **Node versions.** Use `nvm use` to match `.nvmrc`; upgrade the Node version once a year after the April even-numbered release becomes LTS, changing CI in each affected repo (including `release.yml` if present) and `.nvmrc`.
- **Dependency upgrades.** Check with `npm outdated`, `npx npm-check-updates` or `npx npm-check`; `npm update` is safe for patch updates only when `package.json` uses tilde (`~`); with caret (`^`) minor updates also arrive. `npx npm-check-updates -u` also updates major versions. Run `npm audit` from time to time. Follow semantic versioning; start new modules at 1.0.0.
- **Checklist upon release of a new stack.** In each repository run `npx npm-check-updates -u`, make sure it builds and tests pass, and that `main` is green in GitHub CI. Build in strict order because repositories depend on each other: rdflib, solid-logic, solid-ui, activitystreams-pane, chat-pane, contacts-pane, folder-pane, issue-pane, meeting-pane, profile-pane, source-pane, solid-panes, mashlib, NSS, solidos. A change in solid-ui means the dependent panes, then solid-panes, then mashlib must all change version.
- A `scripts/release` script is mentioned, which "also updates ALL dependencies in ALL repos to major versions", so the checklist steps must be done beforehand.

[src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]

## Differences (not reconciled)

- **Mechanism.** 2022: manual per-repo checklist plus a release script. 2026: a manually triggered GitHub Actions workflow with four modes [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md; raw/docs/solidos/RELEASE-HOWTO.md].
- **Dependency upgrades.** 2022: upgrade everything to major versions with `npm-check-updates -u` beforehand. 2026: `afterInstall` installs the named packages at `@latest` and locks the tested versions; major upgrades of all dependencies are not mentioned (not documented) [same sources].
- **Ordering.** 2022: a fixed list of 15 items including rdflib, the individual pane repositories, NSS and solidos. 2026: the order is the `repos` array of the config, with an explicit wait for `solid-panes` before `mashlib`; the config example shows only solid-panes, and the full repo list is not in the document [same sources].
- **Publisher.** 2022: not stated who runs `npm publish`. 2026: the orchestrator (`test`, `stable`) or each repo's CI (`stable-publish`).
- **Node version policy** (yearly LTS update) appears only in the 2022 document; the 2026 document does not mention Node versions.
- The 2022 document is not marked superseded in its header, and the 2026 document does not mention it. Which parts of the 2022 guideline still apply is not documented.

## Related

[release orchestrator](../concepts/release-orchestrator.md), [mashlib](../concepts/mashlib.md), [mashlib releases](mashlib-releases.md), [repositories](repositories.md), [contributing guidelines](contributing-guidelines.md).
