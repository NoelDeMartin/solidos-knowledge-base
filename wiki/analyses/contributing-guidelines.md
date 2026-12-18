---
type: analysis
title: Contributing guidelines (coding, testing, AI)
description: Contributor rules for the SolidOS repositories from the coding, testing and AI guidelines.
sources:
  - resource: ../../raw/docs/_manifest.csv
  - resource: ../../raw/docs/solidos/documentation/guidelines/coding_guidelines.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/testing_guidelines.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/AI_guidelines.md
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/docs/solid-ui/README.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/docs/pane-registry/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "coding guideline commit 39df885 (2022-04-28), testing guideline 3ec2a5d (2022-04-27), AI guideline 0317b33 (2026-07-31)"
  period: 2022-04/2026-07
  interface: mixed
---

# Contributing guidelines (coding, testing, AI)

Three guideline files in `documentation/guidelines/` of the solidos repository. The coding and testing files date from April 2022, the AI file from July 2026; the dates are the commit dates in the manifest [src: raw/docs/_manifest.csv]. The solidos README points to the guidelines folder and to a `CONTRIBUTING.md` (not part of this snapshot) [src: raw/docs/solidos/README.md]. Related repositories: [repositories](repositories.md).

## Coding guidelines (2022)

- **General rules.** A branch or PR should modify no more than a couple of files, ideally one (two if one is the test); branch naming is free; put **WIP** in the PR title to request a review.
- **Comments.** Comment only where clean code does not explain itself; JSDoc-style blocks and one-line `//` comments are shown.
- **TODOs.** When code cannot easily be changed, create a follow-up issue and add a comment of the form `/* @@ TODO [what and why]. See [link to issue]`.
- **TypeScript conversion** is a long-term goal. Steps: rename to `.ts`; add types to public methods (`any` plus a TODO comment if difficult); add a comment that the file was previously JavaScript; no logic changes; review by at least one other engineer and merge to `main`; then write unit tests, write examples, refactor.
- **Windows developers.** Single quotes cannot be used in scripts (use `\"`); builds must run under `bash`.

[src: raw/docs/solidos/documentation/guidelines/coding_guidelines.md]

## Testing guidelines (2022)

- **Rules.** When fixing a bug, first write a test that reproduces it. Tests live in dedicated `test` folders.
- **Strategy (as of April 2022).** More integration tests at first because unit tests are hard to write on the original code, flipping over time as code is made more modular; both kinds in all repos; no end-to-end tests currently (maybe outside the repos); add rdflib to the repos to be tested.
- **Know-how.** Export a function for testing with the comment `@ignore exporting this only for the unit test` so Typedoc skips it; if that is not enough, add a `@@ TODO` comment (an example issue is solid-ui issue 215 for DOM-heavy code). Fixtures: add triples to the store in the test and clear the store `afterEach`. Custom matchers (defined in `test/setup.ts`): `toEqualGraph` (same set of triples) and `toContainGraph`.
- Workshop videos on testing are linked from the SolidOS team videos page.

[src: raw/docs/solidos/documentation/guidelines/testing_guidelines.md]

Whether the strategy has changed since 2022 is not stated in this file. Newer READMEs mention Vitest (solid-ui, solid-logic) and Jest (pane-registry) as test tools [src: raw/docs/solid-ui/README.md; raw/docs/solid-logic/README.md; raw/docs/pane-registry/README.md].

## AI guidelines (2026-07-31)

- The team uses AI to code; as of June 2026 "Copilot in VS Code seems to be the preferred way".
- Contributors are asked to add a co-author line to a commit when code is 100% AI-written. It is not needed for tests, refactoring (unless very heavy) or bug fixes (unless they add or change a lot of code).
- Two example commits show a prompt, a summary of changes and a co-author line naming the AI tool; the GitHub multiple-author commit documentation is linked.
- The mashlib, solid-panes and solid-ui READMEs each have a "Generative AI usage" section that says code written 100% by AI is marked with comments, and list prompt history with model names.

[src: raw/docs/solidos/documentation/guidelines/AI_guidelines.md; raw/docs/mashlib/README.md; raw/docs/solid-panes/README.md; raw/docs/solid-ui/README.md]

## Related

[repositories](repositories.md), [release process](release-process.md), [authentication and fetching](authentication-and-fetching.md), [CI](../concepts/ci.md).
