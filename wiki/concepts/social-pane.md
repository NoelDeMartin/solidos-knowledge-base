---
type: concept
title: Social pane
description: Pane for a user's friends; social designs are not covered by the NLnet grant.
sources:
  - resource: ../../raw/user-guide-legacy/views/friends/userguide.md
  - resource: ../../raw/docs/solid-panes/README.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone2k.html
  - resource: ../../raw/meetings/2026_04_22.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_10_14.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SocialPane
---

# Social pane

Pane for a user's friends. The team lists social designs (with the dashboard and preference pane) as not covered by the NLnet grant [src: raw/meetings/2026_11_25.md].

## Names

Social pane (prefLabel), `social-pane`. "Friends" ("Friends pane", "Friends list") is the legacy guide name (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/views/friends/userguide.md]. The 2026 meetings use "friends page", "friends pane" and "social pane" for the new interface [src: raw/meetings/2026_10_14.md].

## What the sources say

- New interface: on one's own editable profile, dropping a WebID anywhere on the friends list adds a `foaf:knows` link; other people's lists are read-only. Remove-friend confirmations appear as compact popups with Cancel focused (solid-panes README, commit date 2026-10-25) [src: raw/docs/solid-panes/README.md].
- Old interface: the Friends view lists friends, adds one by dragging the WebID icon from the address bar, and removes one via the hover remove icon; friends are stored with `foaf:knows` (old interface, legacy guide) [src: raw/user-guide-legacy/views/friends/userguide.md].
- New interface, 2026-05: the social pane received an initial visual refresh to match the profile pane; fuller designs exist but were not yet implemented [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].
- The friends pane code resides in solid-panes (2026-06-03) [src: raw/meetings/2026_06_03.md].

## History

- 2026-04-22: social pane redesigned to match profile pane styling; friend cards expanded; an edit dialogue for homepage and workplace fields added; CSS variables not yet used [src: raw/meetings/2026_04_22.md].
- 2026-08-19: the Friends pane would be released as is [src: raw/meetings/2026_08_19.md].
- 2026-10-14: goals before the next release: restore the drag-and-drop for adding friends, and open a friend's WebID inside the current SolidOS window [src: raw/meetings/2026_10_14.md].

## Related

[Pane](pane.md), [Profile pane](profile-pane.md), [Profile heading](profile-heading.md), [Dashboard](dashboard.md), [Preference pane](preference-pane.md)
