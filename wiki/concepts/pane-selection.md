---
type: concept
title: Pane selection
description: Choice of which pane renders the selected item; the sources document the pane-asks-whether-it-renders mechanism, not a fixed container-then-content-type rule.
sources:
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/docs/pane-registry/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_06_03.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#PaneSelection
---

# Pane selection

The choice of which pane renders a selected item. The taxonomy definition says: first by whether it is a container or a resource and, for a resource, by its content type. The raw sources describe the selection differently (see What the sources say); the definition itself is not stated in any raw file.

## Names

Preferred label "Pane selection"; no alternative labels. The exact phrase does not occur in the raw files.

## What the sources say

- **Pane asks whether it can render.** The pane system calls each potential pane in order with the object and asks whether it wants to render it; typically the most specific pane is chosen, so a hand-written UI wins over a generic one [src: raw/docs/solid-panes/README.md].
- **Label function.** A pane is given an RDF object and must work out whether it can render it; its label function returns a label if yes and null if no (2026-11-04 meeting). The "label is what actually helps select the pane" [src: raw/meetings/2026_11_04.md].
- **Pane interface.** A pane exposes name, icon, label and render (2026-11-25) [src: raw/meetings/2026_11_25.md]. Panes register in the [pane registry](pane-registry.md) [src: raw/docs/pane-registry/README.md].
- **Roles.** The README says roles (linked to the user guide) are used to limit the number of panes presented to new users [src: raw/docs/solid-panes/README.md]. Which interface this applies to is not documented.
- **Saved preferences.** A stated goal: let a user save preferences for which panes are used for which data types; not documented as implemented [src: raw/docs/solid-panes/README.md]. A 2026-06-03 discussion noted the absence of a "default app" setting per file type [src: raw/meetings/2026_06_03.md].
- **Direct resource URLs (new interface).** `getRelevantPanes` chooses the full-page resource view; with no pane requested, a container containing `index.ttl` resolves to `index.ttl#this` before its pane is selected; ordinary containers keep their contents view [src: raw/docs/solid-panes/docs/navigation-design.md]. On 2026-06-03 `index.html` (server convention) and `index.turtle` (client convention) were said to override the default file list [src: raw/meetings/2026_06_03.md].
- **Container versus resource, then content type.** The two-step rule in the definition is not documented in these sources (not documented).
- **Human-readable pane content types.** In 2026-11-25 the human-readable pane was meant to hold text content types [src: raw/meetings/2026_11_25.md].

## History

- 2026-06-03: current representations (human-readable, RDF serialisations, sharing, source, delete) inventoried [src: raw/meetings/2026_06_03.md].
- 2026-11-04: pane interface and label function explained [src: raw/meetings/2026_11_04.md].
- 2026-11-25: pane interface document and registration discussed [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Pane registry](pane-registry.md), [Dynamic panes](dynamic-panes.md), [File explorer](file-explorer.md), [Container](container.md), [Resource](resource.md).
