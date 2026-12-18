---
type: concept
title: Design system
description: Shared visual language and primitive styles for SolidOS, imported into mashlib from solid-ui in v3.0.0.
sources:
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2d-.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/docs/solid-ui/README.md
  - resource: ../../raw/meetings/2026_05_12.md
  - resource: ../../raw/meetings/2026_05_13.md
  - resource: ../../raw/meetings/2026_05_27.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_07_15.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#DesignSystem
---

# Design system

The shared visual language and primitive styles of SolidOS, implemented as reusable Web Components with CSS-variable theming in [solid-ui](solid-ui.md) [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html] [src: raw/docs/solid-ui/README.md]. mashlib v3.0.0 imported the design system and primitive styles from solid-ui [src: raw/releases/mashlib.md].

## Names

Preferred label "Design system"; alternative labels "design-system", "Primitive styles", "Stroybook". "Stroybook" has no hit in the raw files; sources write "Storybook" (the tool that documents the components) [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].

## What the sources say

- **Announcement.** The 2026-07 blog (by-line dated July 2026; file last modified 2026-10-02) says "we now have a Design System for SolidOS": all fundamental building blocks complete, built as Lit Web Components inspired by Web Awesome (adopted as a dependency), accessible by design, usable as drop-in replacements for native elements [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Mindset.** Reuse the pieces to build consistent UIs instead of rebuilding from scratch [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Storybook.** Examples serve as documentation and sandbox (viewport, theme, auth state); highlighted stories are Combobox, Account and Dialogs [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Theming.** Theming is part of each component, using CSS variables that now live in solid-ui, with the remainder moving stepwise from mashlib; icons come from Lucide via unplugin-icons [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. Tokens are generated into `theme.css` [src: raw/docs/solid-ui/README.md].
- **Earlier CSS decision.** The 2026-01 milestone chose a shared SolidOS theme residing in mashlib for panes, with a dedicated theme repository left as a future idea; requirements were longevity (W3C standards), WCAG 2.2 accessibility, reusability and developer adoption [src: raw/blog/2026/NlnetGrantMilestone2d-.html]. The text of that post is dated January 2026 and its file was last modified 2026-05-18.
- **Scope.** Panes adopted components for header, menu, combo boxes, dialogs and photo capture [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## History

- 2026-05-12: team agreed on discipline with defined variants and sizes, two kinds of components (headless Solid-specific and styled SolidOS ones), only a light theme officially designed, and CSS variables interim in mashlib [src: raw/meetings/2026_05_12.md].
- 2026-05-13: a headless-versus-design-system split was proposed: simple generic components such as a button belong to the design system [src: raw/meetings/2026_05_13.md].
- 2026-05-27: mashlib provides design tokens; goal is a unified UI, with the current state transitional [src: raw/meetings/2026_05_27.md].
- 2026-06-10: open question whether complex "molecules and organisms" belong in the core design system package; tabled for an architecture meeting [src: raw/meetings/2026_06_10.md].
- 2026-07-15: a Storybook theme switcher was added and a blog post announced the milestones [src: raw/meetings/2026_07_15.md].
- 2026-09-29: mashlib v3.0.0 [src: raw/releases/mashlib.md].

## Related

[solid-ui](solid-ui.md), [Web Components](web-components.md), [RDF forms](rdf-forms.md), [Toolkit](toolkit.md), [forms and visual language](../analyses/forms-and-visual-language.md), [NLnet grant](nlnet-grant.md).
