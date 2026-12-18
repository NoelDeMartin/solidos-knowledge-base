---
type: concept
title: Web Components
description: Standalone UI elements used to rebuild SolidOS parts, for example a code editor, an access control dialog, an error state widget and the planned standalone navbar.
sources:
  - resource: ../../raw/blog/2026/NLnetGrantMilestone1c.html
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2d-.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/docs/solid-ui/README.md
  - resource: ../../raw/docs/solidos/documentation/guidelines/AI_guidelines.md
  - resource: ../../raw/meetings/2026_05_12.md
  - resource: ../../raw/meetings/2026_05_13.md
  - resource: ../../raw/meetings/2026_05_26.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#WebComponents
---

# Web Components

Standalone UI elements, built with Lit, that the team uses to rebuild SolidOS parts and that other applications can reuse [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html] [src: raw/docs/solid-ui/README.md].

## Names

Preferred label "Web Components"; alternative labels "Web Component", "web-components", "Reusable web components". The last phrase is used for components reusable outside SolidOS [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## What the sources say

- **Decision.** After requirements gathering (2026-01 milestone) the technical solution chosen for the SolidOS needs is Web Components; CSS modules and Shadow DOM prototypes in profile-pane were rejected (modules needed ESM everywhere; Shadow DOM added overhead per pane) [src: raw/blog/2026/NlnetGrantMilestone2d-.html].
- **Three kinds in solid-ui.** Plain HTML Web Components with SolidOS theming and accessibility, Web Components with Solid behaviour such as login, and RDF-driven Solid Web Components [src: raw/blog/2026/NLnetGrantMilestone1c.html].
- **Migration.** The team decided to migrate everything to Lit Web Components, inspired by Web Awesome; components are drop-in replacements for native elements [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html]. Usage: `<solid-ui-button>`, `<solid-ui-account>` inside `<solid-ui-provider>` for authentication state [src: raw/docs/solid-ui/README.md].
- **Components delivered by 2026-10.** Header with login buttons, menu, combo boxes, dialogs, photo capture [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- **Components delivered by 2026-11.** CodeMirror-based Code Editor, Access Control Dialog (integrates a people search and the ACL Logic API), and an Error State Widget; the planned human-readable formats as components [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. The standalone navbar component is a plan (see [Navbar](navbar.md)).
- **Preflight CSS.** An AI-guidelines example commit softens a Tailwind preflight reset because it overrides `:host` styles of nested components [src: raw/docs/solidos/documentation/guidelines/AI_guidelines.md].

## History

- 2026-05-12: components should be Solid-specific and behavioural; Lit continued despite experimental server-side rendering; a first component (button or select) to be built with Storybook as proof of concept [src: raw/meetings/2026_05_12.md].
- 2026-05-13: split proposed between headless components for external developers and styled design-system components for SolidOS [src: raw/meetings/2026_05_13.md].
- 2026-05-26: another team's Solid web-components framework was demonstrated; the SolidOS components are meant to stay low-level and generic, and panes could themselves be implemented as web components [src: raw/meetings/2026_05_26.md].

## Related

[solid-ui](solid-ui.md), [Design system](design-system.md), [RDF forms](rdf-forms.md), [Navbar](navbar.md), [Toolkit](toolkit.md), [NLnet grant](nlnet-grant.md).
