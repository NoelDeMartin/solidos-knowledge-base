---
type: concept
title: toolkit
description: Package with shared build and development configuration for panes.
sources:
  - resource: ../../raw/meetings/2026_06_26.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Toolkit
---

# toolkit

The `solidos-toolkit` package: shared build and development configuration (Vite plugins, Babel setup, a pane development sandbox) so panes and solid-ui do not duplicate it [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html] [src: raw/meetings/2026_06_26.md].

## Names

Preferred label "toolkit"; alternative labels "solidos-toolkit", "SolidOS toolkit", "toolkit repo". The meetings mostly say "toolkit" or "panes-toolkit" (an agenda heading on 2026-06-17 and 2026-06-24) [src: raw/meetings/2026_06_24.md].

## What the sources say

- **Purpose.** It consolidates reusable tooling shared across panes and the stack. A single "solid pane" plugin configures build, dev environment and sandbox; the per-pane `dev/` folders were removed in favour of a central sandbox [src: raw/meetings/2026_06_26.md]. The 2026-07 blog says it should also simplify third-party pane development [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- **Defaults.** Pane sandbox, Babel configuration for Lit decorators, `.ttl` files imported as raw strings, CSS injected into JavaScript, and `.styles.css` handled for Lit [src: raw/meetings/2026_06_26.md].
- **Peer dependencies.** Toolkit was introduced with strict peer dependencies as a security measure and was the last package still using them (2026-10-14) [src: raw/meetings/2026_10_14.md].
- **Use in navigation docs.** solid-panes' build notes mention the toolkit's Babel step [src: raw/docs/solid-panes/docs/navigation-design.md].

## History

- 2026-06-26: presented; it was in use in contacts-pane (migrated to Vite), partly in profile-pane, and for Babel configuration in solid-ui. Location was debated; putting it in the solidos repository was rejected because of a cyclic dependency with mashlib. Action: merge the pull request, transfer npm permissions and set up CI, in a meeting the following Monday. The repository "exists in SolidOS organization but is empty" [src: raw/meetings/2026_06_26.md]. This is the basis of the taxonomy statement that the team decided in 2026-06 to merge it into the SolidOS organisation.
- 2026-10-07: pointing all panes to the toolkit caused solid-panes problems that needed a workspaces configuration entry [src: raw/meetings/2026_10_07.md].
- 2026-10-14: peer dependency limits caused trouble at a new toolkit version; removing them was judged possible but needing care [src: raw/meetings/2026_10_14.md].

## Related

[SolidOS stack](solidos-stack.md), [solid-ui](solid-ui.md), [solid-panes](solid-panes.md), [Design system](design-system.md), [Web Components](web-components.md).
