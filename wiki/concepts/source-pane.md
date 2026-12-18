---
type: concept
title: Source pane
description: Pane for viewing and editing the source of a resource, with syntax checking of data files before saving.
sources:
  - resource: ../../raw/docs/source-pane/README.md
  - resource: ../../raw/user-guide-legacy/views/source/userguide.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_11_18.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SourcePane
---

# Source pane

Pane for viewing and editing the source of a resource. Data files are syntax-checked before saving, and write access is needed to save [src: raw/docs/source-pane/README.md] [src: raw/user-guide-legacy/views/source/userguide.md].

## Names

Source pane (prefLabel); "Source view", "code pane", "code viewer" (taxonomy). "Source view" is the name in the legacy guide (old interface, legacy guide) [src: raw/user-guide-legacy/views/source/userguide.md].

## What the sources say

- README: a Solid-compatible source code editor extracted from solid-panes; it can mint a new source file and display and edit an existing one; the pen icon switches to edit, the check mark saves, cancel (X) aborts [src: raw/docs/source-pane/README.md].
- File explorer integration: the pane returns a headless `source-pane-source-provider` and loads `SourceEditorCard` only when Source is selected; it is mounted under `solid-ui-file-explorer-provider` via `composeExplorer` [src: raw/docs/source-pane/README.md] (new interface; README retrieved 2026-12-08).
- JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when the server omits MIME metadata [src: raw/docs/source-pane/README.md].
- If the lazy-loaded editor fails, the pane shows an error state with a "Try again" action; the pane never reloads automatically [src: raw/docs/source-pane/README.md].
- 2026-11 blog: new layout and a code editor with syntax highlighting done; JSON not working yet, error styles and accessibility in progress (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Old interface: select the Source view for a folder or data resource, edit, save (syntax-checked, saved if valid) or cancel; write access is required (old interface, legacy guide) [src: raw/user-guide-legacy/views/source/userguide.md].

## History

- 2026-06-03: the source pane is described as the content editor for text content types or RDF [src: raw/meetings/2026_06_03.md].
- 2026-06-10: decision to use CodeMirror, lazy-loaded, and an explicit Edit mode with Save and Cancel instead of auto-save, replicating the profile pane's pattern [src: raw/meetings/2026_06_10.md].
- 2026-07-29: a meeting agreed to make the pane a read-only data viewer, remove Edit, sharing and three-dot menu from it and move file actions to the file explorer; the Edit button removal was "tentatively agreed" [src: raw/meetings/2026_07_29.md].
- 2026-11-18: the source pane remains separate from the human-readable pane [src: raw/meetings/2026_11_18.md].

## Conflicts

- Editing: the README and the 2026-06-10 decision describe an editable pane with Edit, Save and Cancel (new interface, 2026-06-10 and README retrieved 2026-12-08). The 2026-07-29 meeting aims at a read-only viewer without Edit (new interface, 2026-07-29). The sources do not say which was finally implemented. The taxonomy definition (viewing and editing) is kept unchanged.

## Related

[Pane](pane.md), [Human-readable pane](human-readable-pane.md), [File explorer](file-explorer.md), [File explorer provider](file-explorer-provider.md), [Profile pane](profile-pane.md), [Pane docs catalog](../analyses/pane-docs-catalog.md)
