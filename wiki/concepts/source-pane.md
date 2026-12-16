---
type: concept
title: Source pane
description: The source pane is a Solid-compatible source code editor that creates, displays and edits source files; the legacy guide (old interface) calls the same function the Source view.
sources:
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/views/source/userguide.md
    id: legacy-source-view
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: data-conventions
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SourcePane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# Source pane

## Definition
The source pane is a Solid-compatible source code editor for the solid-panes system, extracted from the solid-panes monolithic repository. It can mint a new source code file and display and edit an existing one. [src: raw/docs/source-pane/README.md]

**Source-pane README (mixed interface)**
- **Editing:** once the pane is selected as a view of a file, the pen icon switches to editing mode, the check mark saves the file back, and the cancel (X) button aborts editing. [src: raw/docs/source-pane/README.md]
- **Validation:** if the user edits a data file such as Turtle, the syntax is checked before it is saved back. [src: raw/docs/source-pane/README.md]
- **Selection:** JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when a server omits MIME metadata or types the file as an LDP container. [src: raw/docs/source-pane/README.md]
- **Explorer integration:** the pane returns a headless `source-pane-source-provider` and loads `SourceEditorCard` only when Source is selected; it is mounted beneath `solid-ui-file-explorer-provider`. [src: raw/docs/source-pane/README.md]
- **Startup failure:** if the lazy-loaded editor fails to start, the pane shows an error state with a user-triggered **Try again** action; it never reloads automatically, and a startup failure does not change the file. [src: raw/docs/source-pane/README.md]

**Legacy guide (old interface)**
- The Source view displays the source of data resources (for example Turtle or HTML) and lets the user edit it with the edit icon below the view panel. [src: raw/user-guide-legacy/views/source/userguide.md]
- On save the source is syntax checked, an error message is shown if it is invalid, and write access to the resource is required. [src: raw/user-guide-legacy/views/source/userguide.md]
- Source can also be chosen in the create menu to make a text file such as Turtle, JSON, RDF, ShEx or SHACL shapes. [src: raw/user-guide-legacy/README.md]

**Data conventions (mixed interface)**
- Adding a "Source" tool to a container creates an empty document as an LDP resource, with its content type guessed from the extension. See [Data conventions](../analyses/data-conventions.md). [src: raw/docs/solid-panes/docs/conventions.md]

The meeting of 2026-11-25 does not mention the source pane. The labels “code pane” and “code viewer” are not found in the raw sources.

## Related concepts
Broader: [Pane](pane.md).
Also known as: Source view (old interface); code pane; code viewer

## Source map
- `raw/docs/source-pane/README.md` — The README describes a source-code editor, syntax checking before save, and integration with the file explorer. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/views/source/userguide.md` — The legacy guide describes the Source view for displaying and editing data-resource source. [src: raw/user-guide-legacy/views/source/userguide.md]
- `raw/docs/solid-panes/docs/conventions.md` — Describes the Source tool creating an empty LDP resource. [src: raw/docs/solid-panes/docs/conventions.md]
