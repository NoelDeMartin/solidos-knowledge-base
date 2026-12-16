# Contributing guidelines

## Question

What coding, testing, accessibility and AI-usage rules do the SolidOS repositories state for contributors?

## Answer

Scope: `solidos` repository guidelines (coding and testing last changed 2022-04; AI guidelines 2026-07-31) and the pane READMEs. Interface: not applicable (developer process). The `solidos` README points to `CONTRIBUTING.md`, which is not ingested, for the full contribution workflow. [src: raw/docs/solidos/README.md]

### Coding

- In any branch or PR, modify no more than a couple of files; ideally one, plus one for its test. Branch names are free; put **WIP** in the PR title to request a review. [src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]
- Comment only where clean code does not explain itself; for refactoring leftovers add a follow-up issue and a `@@ TODO` comment that links it. [src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]
- **TypeScript conversion** is a long-term goal. Steps: rename to `.ts`, type public methods (`any` plus a TODO if hard), comment that the file was JavaScript, no logic changes, review by at least one other engineer, then tests, examples and refactor. [src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]
- Windows: builds must be run with `bash`, and single quotes cannot be used in scripts. [src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]
- Inside the stack, do not use `window.fetch` or `cross-fetch` directly; use `fetcher.webOperation()`. See [Authentication and fetching](authentication-and-fetching.md). [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]

### Testing

- When fixing a bug, first write a test that reproduces it. Tests live in dedicated `test` folders. [src: raw/docs/solidos/documentation/guidelines/testing_guidelines.md]
- Strategy (2022 guideline): more integration tests at first because unit tests are hard on the original code; both kinds in all repos; no end-to-end tests inside the repos. Whether this still holds is not documented; some READMEs now mention E2E tests (activitystreams-pane) and `jest-axe` accessibility tests (contacts-pane). [src: raw/docs/solidos/documentation/guidelines/testing_guidelines.md] [src: raw/docs/activitystreams-pane/README.md] [src: raw/docs/contacts-pane/README.md]
- Custom Jest matchers `toEqualGraph` and `toContainGraph` compare RDF graphs; the solid-ui tests show how to seed data with `store.add` and `clearStore` afterwards. [src: raw/docs/solidos/documentation/guidelines/testing_guidelines.md]
- Test tooling differs per repo: issue-pane runs only ESLint; solid-logic and solid-ui use Vitest; pane-registry reports 100% coverage with Jest. [src: raw/docs/issue-pane/README.md] [src: raw/docs/solid-logic/README.md] [src: raw/docs/solid-ui/README.md] [src: raw/docs/pane-registry/README.md]

### Accessibility (profile-pane)

- Run the focused axe test after markup changes (`npm test -- test/profile-view.accessibility.test.ts`); it is not sufficient alone, so also verify keyboard-only use, VoiceOver output and 200% and 400% zoom, because browser-level audits are not wired into the repo scripts. [src: raw/docs/profile-pane/README.md] [src: raw/docs/profile-pane/docs/accessibility-smoke-test.md]
- Baseline markup rules: semantic headings without skipped levels or empty headings, valid ARIA only (no `aria-label` on a generic element without a role), `alt` text or `aria-hidden` for images and icons, named controls, null-safe rendering of optional data. [src: raw/docs/profile-pane/docs/accessibility-baseline-checklist.md]
- Several profile-pane test suites are temporarily skipped during a refactor; the list and follow-up checklist are in the refactor test plan. [src: raw/docs/profile-pane/docs/refactor-test-plan.md]

### AI usage

- The team uses AI to code; as of June 2026 GitHub Copilot in VS Code is the preferred tool. Code that is 100% AI-written needs an attribution in the commit (prompt, summary and a co-author line); tests, refactoring (unless heavy) and small bug fixes do not. [src: raw/docs/solidos/documentation/guidelines/AI_guidelines.md]
- Several READMEs (contacts-pane, issue-pane, meeting-pane, profile-pane, mashlib, solid-panes, solid-ui) carry a "Generative AI usage" section stating that fully AI-written parts are marked in code comments, with prompt histories. [src: raw/docs/contacts-pane/README.md] [src: raw/docs/issue-pane/README.md] [src: raw/docs/meeting-pane/README.md] [src: raw/docs/profile-pane/README.md] [src: raw/docs/mashlib/README.md] [src: raw/docs/solid-panes/README.md] [src: raw/docs/solid-ui/README.md]

## Evidence

- `raw/docs/solidos/documentation/guidelines/`
- `raw/docs/profile-pane/docs/`
- the READMEs cited above
