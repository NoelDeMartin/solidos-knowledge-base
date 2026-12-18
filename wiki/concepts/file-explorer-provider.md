---
type: concept
title: File explorer provider
description: solid-ui component under which the storage is mounted (via composeExplorer) so that provider and pane share the store, the resource URI and the editor registration.
sources:
  - resource: ../../raw/docs/source-pane/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#FileExplorerProvider
---

# File explorer provider

A solid-ui component, `solid-ui-file-explorer-provider`, beneath which a pane is mounted using `composeExplorer`, so that provider and pane receive the shared store, the resource URI and the editor registration contract [src: raw/docs/source-pane/README.md]. Thin concept: only two raw files mention it.

## Names

Preferred label "File explorer provider"; alternative labels "solid-ui-file-explorer-provider", "composeExplorer". Both appear in the source-pane README. A "FileExplorerProvider" class also appears in solid-panes (new interface) [src: raw/docs/solid-panes/docs/navigation-design.md].

## What the sources say

- **Source pane.** It returns a headless `source-pane-source-provider` and loads the editor card only when Source is selected; the editor waits for both the subscribed explorer context and fetched content (new interface, source-pane README commit 2022-11-04, text describes later behaviour) [src: raw/docs/source-pane/README.md]. The README's commit date is older than the described provider behaviour, so the date of the integration is not documented.
- **solid-panes.** `FileExplorerProvider` applies the file explorer header rule, deciding per provider whether the header shows; a unit test covers the provider (new interface, solid-panes commit 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- **Not documented.** How other panes use the provider, its API and its release history.

## History

No dated entries in the sources.

## Related

[File explorer](file-explorer.md), [Source pane](source-pane.md), [solid-panes](solid-panes.md), [solid-ui](solid-ui.md), [navigation design](../analyses/navigation-design.md).
