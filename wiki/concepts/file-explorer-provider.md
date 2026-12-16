---
type: concept
title: File explorer provider
description: The file explorer provider is `solid-ui-file-explorer-provider`, beneath which the source pane is mounted so that it receives the shared store, resource URI and editor registration contract.
sources:
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/meetings/2026_09_02.md
    id: 2026-09-02
  - resource: ../../raw/meetings/2026_09_23.md
    id: 2026-09-23
generated:
  by: agent/copilot
  at: "2026-12-16T16:30:00+01:00"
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

## Team meeting history (2021-2026)
Interface: not stated by the meeting notes unless the bullet says so. See the meeting digests in [wiki/index.md](../index.md).

- **2026-09-02:** the file explorer redesign uses web components with a provider/consumer pattern. [src: raw/meetings/2026_09_02.md]
- **2026-09-23:** "providers" are root components for authentication and the store; lazy providers were suggested for later. [src: raw/meetings/2026_09_23.md]

## Related concepts
Broader: [File explorer](file-explorer.md).
Also known as: solid-ui-file-explorer-provider (mixed interface); composeExplorer (mixed interface)

## Source map
- `raw/docs/source-pane/README.md` — The README says to mount the returned pane beneath solid-ui-file-explorer-provider using composeExplorer. [src: raw/docs/source-pane/README.md]
- `raw/docs/solid-panes/docs/navigation-design.md` — Says `FileExplorerProvider` applies the explorer header rule. [src: raw/docs/solid-panes/docs/navigation-design.md]
