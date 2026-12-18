---
type: concept
title: Preference pane
description: Pane for a user's preferences; its styling was moved into separate CSS files in 2026-12.
sources:
  - resource: ../../raw/meetings/2026_12_09.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_08_12.md
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#PreferencePane
---

# Preference pane

Pane for a user's preferences. Its styling was moved into separate CSS files in 2026-12 [src: raw/meetings/2026_12_09.md]. The sources are meetings only; no README documents the pane.

## Names

Preference pane (prefLabel), "preferences pane", "User preferences". In the legacy guide the same area is the **Preferences** view reached from the profile dropdown or the Solid logo (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md]. The registry name `basicPreferences` appears in the navigation design for apps panes [src: raw/docs/solid-panes/docs/navigation-design.md].

## What the sources say

- New interface: a Figma design for the preference pane exists (2026-06-24 meeting links) [src: raw/meetings/2026_06_24.md].
- The team lists social, dashboard and preference pane designs as not covered by the NLnet grant (2026-11-04 to 2026-11-25) [src: raw/meetings/2026_11_25.md].
- Old interface: the Preferences view sets roles (Developer, Power User), manages trusted applications and links to deleting the Solid account (old interface, legacy guide) [src: raw/user-guide-legacy/README.md].
- Meetings mention that the preferences panel does not give granular control for a specific delete-menu case (2026-08-12) [src: raw/meetings/2026_08_12.md].
- The file explorer header is never shown for preferences panes (new interface, solid-panes navigation design, 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].

## History

- 2026-11-25: a contributor started work on the preference view pane, helped by an AI tool working from a design screenshot; a maintainer would review the PR the following week [src: raw/meetings/2026_11_25.md].
- 2026-12-09: the latest change moved all style information of the preference pane into separate CSS files; status "in progress" for the profile, friends and preference pane styling [src: raw/meetings/2026_12_09.md].

## Related

[Pane](pane.md), [Social pane](social-pane.md), [Dashboard](dashboard.md), [Account menu](account-menu.md), [NLnet grant](nlnet-grant.md)
