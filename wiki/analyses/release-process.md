# Release process

## Question

How is the SolidOS package chain released, in which order, and what must be done beforehand?

## Answer

Scope: `solidos` repository docs at the commits recorded in `raw/docs/_manifest.csv` (RELEASE-HOWTO last changed 2026-11-24; the dependency and release guidelines last changed 2022-07-22). Interface: not applicable (developer process). The two sources differ in age; where they differ, the newer release how-to describes the automated orchestrator and the 2022 guideline describes the manual checklist. Whether the 2022 `scripts/release` is still the one in use is not documented.

### Release orchestrator (current how-to)

- `scripts/release-orchestrator.js`, driven by `.github/workflows/release.yml`, "publishes the SolidOS package chain from a single manual Actions trigger" (`workflow_dispatch` only). Per-repo behaviour is configured in `release.config.json` and variant configs. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Modes:** `test` (prerelease to npm `@test`), `stable` (direct push to the target branch, orchestrator publishes), `stable-prepare-pr` (opens a release PR that a human merges, no publish) and `stable-publish` (PR that is auto-merged; each repo's `ci.yml` on `main` publishes `@latest`). Use `stable-publish` when `main` is protected. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **`stable-publish` steps per repo:** fetch and fast-forward the target branch, create `release/<pkg>-<timestamp>`, `npm install` plus `afterInstall` steps (where released dependencies are pulled in), lock the installed dependency versions, test and build, patch-bump the version as `Release <v> [skip ci]`, push and open a PR (required), wait for the PR to merge, wait for `ci.yml` on the target HEAD, then poll npm up to 10 minutes for the new version. The orchestrator itself does not run `npm publish` in this mode. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Ordering:** mashlib is listed after solid-panes, and the orchestrator waits for `solid-panes@<version>` to appear on npm before it starts mashlib. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Write `@latest` explicitly in `afterInstall`:** a bare package name installs whatever `package.json` already pins, so an exact pin makes the command a no-op and the release ships the old dependency. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Branch hygiene:** `staging` is `main` plus a prerelease version, and `origin/main` must be an ancestor of `origin/staging`. Release changes never go to `main` directly; they go to a branch and then a PR. [src: raw/docs/solidos/RELEASE-HOWTO.md]
- **Preconditions:** publishing is only allowed in GitHub Actions (a non-dry-run locally throws); a fine-grained token for the SolidOS organisation is stored as `GIT_PUSH_TOKEN`, plus `NPM_TOKEN`. Token values are not in the source. [src: raw/docs/solidos/RELEASE-HOWTO.md]

### Manual checklist (2022 guideline)

- In each repository to be released, upgrade dependencies with `npx npm-check-updates -u`, then make sure it builds and tests pass; `main` of each repository should be green in GitHub CI. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]
- **Build order (strict):** rdflib, solid-logic, solid-ui, activitystreams-pane, chat-pane, contacts-pane, folder-pane, issue-pane, meeting-pane, profile-pane, source-pane, solid-panes, mashlib, NSS, solidos. A change in solid-ui means all panes that use it must be upgraded, then solid-panes, and because solid-panes changes, mashlib changes too. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]
- A release script in the `solidos` repository upgrades all dependencies of all repos to major versions, so the dependency upgrade must be done beforehand. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]
- **Versioning:** Semantic Versioning; a new module starts at 1.0.0. `npm update` only applies safe updates, and only patch-level if dependencies use `~`; with `^` it also updates minors. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]
- **Node:** use `nvm use` (reads `.nvmrc`); once a year, after the even-numbered Node LTS release in April, update the Node version in each repo's CI (including `release.yml`) and `.nvmrc`. [src: raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md]

### Per-repository notes

- solid-logic: change the version and push directly to main to trigger the npm release in CI. [src: raw/docs/solid-logic/README.md]
- solid-panes and mashlib: mashlib pins `solid-panes` to an exact version, so the two release together. [src: raw/docs/solid-panes/docs/navigation-design.md]
- Extra configs named `release.config.<variant>.json` can be selected at trigger time; their content is not ingested. [src: raw/docs/solidos/RELEASE-HOWTO.md]

## Evidence

- `raw/docs/solidos/RELEASE-HOWTO.md`
- `raw/docs/solidos/documentation/guidelines/dependencies_and_release_guidelines.md`
- `raw/docs/solid-logic/README.md`
