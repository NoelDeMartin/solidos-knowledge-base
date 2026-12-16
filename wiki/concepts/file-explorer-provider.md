---
type: concept
title: File explorer provider
description: The file explorer provider is `solid-ui-file-explorer-provider`, beneath which the source pane is mounted so that it receives the shared store, resource URI and editor registration contract.
sources:
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileExplorerProvider
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  interface: mixed
---
# File explorer provider

## Definition
The source-pane README (mixed interface) names `solid-ui-file-explorer-provider`, beneath which the pane returned by the source pane is mounted (using `composeExplorer`) so that the provider and the editor card receive the shared store, resource URI and editor registration contract. [src: raw/docs/source-pane/README.md]

- **Not the same provider:** the source pane itself returns a headless `source-pane-source-provider` and loads `SourceEditorCard` only when Source is selected. [src: raw/docs/source-pane/README.md]
- **Timing:** the editor waits for both the subscribed explorer context and the fetched content, either of which may arrive after its first render. [src: raw/docs/source-pane/README.md]
- **Implementation note:** context accessors used by Lit lifecycle change checks must also be reactive properties. [src: raw/docs/source-pane/README.md]

- **Header rule (solid-panes docs):** `FileExplorerProvider` applies the file explorer header rule (`deriveExplorerHeader` / `explorerHeaderForPane`) and has its own unit test. See [Navigation in solid-panes](../analyses/navigation.md). [src: raw/docs/solid-panes/docs/navigation-design.md]

Other uses of the provider and its relation to the 2026-11 file-explorer work: not documented.

## Related concepts
Broader: [File explorer](file-explorer.md).
Also known as: solid-ui-file-explorer-provider (mixed interface); composeExplorer (mixed interface)

## Source map
- `raw/docs/source-pane/README.md` — The README says to mount the returned pane beneath solid-ui-file-explorer-provider using composeExplorer. [src: raw/docs/source-pane/README.md]
- `raw/docs/solid-panes/docs/navigation-design.md` — Says `FileExplorerProvider` applies the explorer header rule. [src: raw/docs/solid-panes/docs/navigation-design.md]
