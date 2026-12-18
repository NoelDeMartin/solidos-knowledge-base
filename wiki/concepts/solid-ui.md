---
type: concept
title: solid-ui
description: Repository and package of UI building blocks in the SolidOS stack, including the Forms code and the design system.
sources:
  - resource: ../../raw/docs/solid-ui/README.md
  - resource: ../../raw/docs/solid-ui/docs/FormsReadme.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_05_12.md
  - resource: ../../raw/meetings/2026_06_26.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidUI
---

# solid-ui

Repository and npm package of "User Interface widgets and utilities for Solid": HTML5 widgets that connect to a Solid store, building blocks for Solid-based apps [src: raw/docs/solid-ui/README.md].

## Names

Preferred label "solid-ui"; alternative labels "SolidUI", "Solid UI". The meetings write "SolidUI" [src: raw/meetings/2026_05_12.md].

## What the sources say

- **Content.** Large widgets (chat, table, matrix, form fields) and small widgets [src: raw/docs/solid-ui/README.md]. It also ships Lit-based Web Components prefixed `solid-ui-` (for example `<solid-ui-button>`, `<solid-ui-account>`, `<solid-ui-provider>`) and a `theme.css` with design-token variables [src: raw/docs/solid-ui/README.md].
- **Forms.** The code that renders the UI ontology as forms lives here; see [RDF forms](rdf-forms.md) [src: raw/docs/solid-ui/docs/FormsReadme.md].
- **Web Component library.** The 2026-07 blog says solid-ui "is now a Web Component library" usable outside the SolidOS stack, with no stable version of the new components released yet at that time [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Build.** Vite, with ESM, CJS and CDN bundles [src: raw/docs/solid-ui/README.md]; the move from Webpack to Vite is reported in the 2026-07 blog [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Storybook.** Serves as documentation and developer sandbox for the components [src: raw/docs/solid-ui/README.md] [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Design system.** mashlib v3.0.0 imported the design system and primitive styles from solid-ui [src: raw/releases/mashlib.md]. Theming CSS variables live in solid-ui, with the remaining ones to move stepwise from mashlib [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. See [Design system](design-system.md).
- **Version numbers.** The README's CDN examples use `solid-ui@^4.0.0` (README commit 2026-10-19) [src: raw/docs/solid-ui/README.md]; the 2026-10 blog lists solid-ui v5.0.0 and v5.0.1 [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. The sources do not reconcile the two numbers.
- **Authentication.** Authentication functions moved from solid-ui into [solid-logic](solid-logic.md); some remain under `solid-ui/login` [src: raw/docs/mashlib/README.md].

## History

- 2026-05-12: the team agreed that web components in solid-ui should be Solid-specific behavioural components, alongside styled design-system components for SolidOS [src: raw/meetings/2026_05_12.md].
- 2026-06-26: Babel configuration duplicated between solid-ui and the panes was to move to the toolkit [src: raw/meetings/2026_06_26.md].
- 2026-09-29: mashlib v3.0.0 imports the design system from solid-ui (release note references solid-ui#769) [src: raw/releases/mashlib.md].

## Related

[SolidOS stack](solidos-stack.md), [Design system](design-system.md), [Web Components](web-components.md), [RDF forms](rdf-forms.md), [solid-logic](solid-logic.md), [solid-panes](solid-panes.md), [Toolkit](toolkit.md), [forms and visual language](../analyses/forms-and-visual-language.md).
