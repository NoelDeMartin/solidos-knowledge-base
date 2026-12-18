---
type: analysis
title: Pane documentation catalog
description: One cited paragraph per pane README (meeting, folder, activitystreams, markdown, contacts, source, profile) and what each says about tests and tooling.
sources:
  - resource: ../../raw/docs/meeting-pane/README.md
  - resource: ../../raw/docs/folder-pane/README.md
  - resource: ../../raw/docs/activitystreams-pane/README.md
  - resource: ../../raw/docs/markdown-pane/README.md
  - resource: ../../raw/docs/contacts-pane/README.md
  - resource: ../../raw/docs/source-pane/README.md
  - resource: ../../raw/docs/profile-pane/README.md
  - resource: ../../raw/docs/chat-pane/README.md
  - resource: ../../raw/docs/issue-pane/docs/Configuration.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "not documented by the sources"
  period: 2020-12/2026-11
  interface: mixed
---

# Pane documentation catalog

Every README below has `interface: mixed` in its header, so none says which interface its pane belongs to: for the new interface this is "not documented". Commit dates are given per pane. For what a pane is, see [Pane](../concepts/pane.md) and [solid-panes](../concepts/solid-panes.md).

## meeting-pane

Brings together schedule, people, materials and discussion around a meeting. README commit 2026-05-26. It documents Generative AI usage (GitHub Copilot, with example prompts about toggling tool icons) and no tests or build [src: raw/docs/meeting-pane/README.md]. Data format: [Data conventions](data-conventions.md).

## folder-pane

A folder browser for a Solid file system: traverse, add folders and objects, upload files. Drag files onto the green "+" to upload; resources in the content area and sidebar tree can be dragged to targets that accept links, which shares the URL and does not move or copy; to delete a file use the Internals pane; to create a folder click "+" and then the folder icon. Commit 2026-11-10. No tests or tooling are described [src: raw/docs/folder-pane/README.md]. See [File explorer](../concepts/file-explorer.md) and [Container](../concepts/container.md).

## activitystreams-pane

Visualises Activity Streams types for solid-panes; only `Note` is supported. Commit 2025-10-22. Tech stack: TypeScript, React, Jest, Eslint; unit tests (`*.spec.ts` in `test/unit`) and end-to-end tests (`./e2e-tests`) via `npm run test` and `npm run test-e2e`; a Storybook demo; dev server on port 8080; build with `tsc` [src: raw/docs/activitystreams-pane/README.md].

## markdown-pane

Renders, creates and edits markdown files. Commit 2020-12-04, the oldest README here. Tech stack: TypeScript, React, Jest, Eslint, Prettier; unit tests as `*.test.ts(x)` next to the code; webpack only as dev server (port 8080); build with `tsc` [src: raw/docs/markdown-pane/README.md].

## contacts-pane

Displays a personal contact and address books. Commit 2026-06-24. JavaScript, Jest, Eslint; unit tests in `test`; accessibility is verified with `axe-core`/`jest-axe`; Vite dev server on port 5173; a Windows 10 note suggests `npm audit fix` for webpack or jest package issues; AI usage notes mention replacing `alert()`/`confirm()` with accessible modals [src: raw/docs/contacts-pane/README.md]. See [Contacts pane](../concepts/contacts-pane.md).

## source-pane

A source code editor that mints a new file or edits an existing one; data files such as Turtle are syntax-checked before saving back; the pen icon switches to editing, the check mark saves, X cancels. Header commit 2022-11-04, though the text covers a headless `source-pane-source-provider` mounted under `solid-ui-file-explorer-provider`, JavaScript files preferring Source, and an error state with a **Try again** action if the lazy-loaded editor fails (a startup failure does not change the file). Tooling: JavaScript, Vite, Eslint; `npm test`; dev server on port 5173 [src: raw/docs/source-pane/README.md]. The header gives status `mixed` and a commit date older than the content, so the date of the file explorer text is not documented. See [Source pane](../concepts/source-pane.md) and [File explorer provider](../concepts/file-explorer-provider.md).

## profile-pane

Displays a personal profile page. Commit 2026-10-08. The Add as friend control is now owned by the standalone profile heading of solid-panes; after a section editor saves, the pane emits a `profile-pane-saved` event, and it re-renders on a `profile-heading-saved` event from the host. Tech stack: TypeScript, lit-html, Jest, Eslint; unit tests as `*.spec.ts`; a focused accessibility test and a manual checklist (keyboard, VoiceOver, 200% and 400% zoom); Lighthouse or axe browser audits are "not yet wired" into scripts; legacy refactor files are kept in `src/legacy`; webpack dev server on port 8080; build with `tsc` [src: raw/docs/profile-pane/README.md]. See [Profile pane](../concepts/profile-pane.md) and [Profile heading](../concepts/profile-heading.md).

## issue-pane and chat-pane (documented in Data conventions)

issue-pane's document is a configuration guide (commit 2025-10-28) [src: raw/docs/issue-pane/docs/Configuration.md]. chat-pane's README (commit 2023-03-08) gives build, debug and stand-alone deploy steps only [src: raw/docs/chat-pane/README.md]. Details: [Data conventions](data-conventions.md), [Issue tracker](../concepts/issue-tracker.md), [Chat pane](../concepts/chat-pane.md).

## Related

[Navigation design](navigation-design.md), [Forms and visual language](forms-and-visual-language.md)
