---
type: concept
title: Profile pane
description: Pane that shows and edits a person's WebID profile, with an explicit Edit mode that the source pane copied.
sources:
  - resource: ../../raw/docs/profile-pane/README.md
  - resource: ../../raw/docs/profile-pane/docs/refactor-test-plan.md
  - resource: ../../raw/docs/profile-pane/docs/accessibility-smoke-test.md
  - resource: ../../raw/docs/profile-pane/docs/accessibility-baseline-checklist.md
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone2k.html
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2eAnd2j.html
  - resource: ../../raw/user-guide-legacy/views/profile/userguide.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_06_24.md
  - resource: ../../raw/meetings/2026_03_11.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ProfilePane
---

# Profile pane

Pane that shows and edits a person's WebID profile. It uses an explicit Edit mode with Save and Cancel, which the source pane copied [src: raw/meetings/2026_06_10.md].

## Names

Profile pane (prefLabel), `profile-pane` (repository), "Profile view" (legacy guide name, old interface) [src: raw/user-guide-legacy/views/profile/userguide.md].

## What the sources say

- README: "SolidOS pane that displays a personal profile page" [src: raw/docs/profile-pane/README.md] (commit date 2026-10-08).
- The Add as friend control is now owned by the solid-panes profile heading, not by profile-pane. After a section editor saves, the pane emits a `profile-pane-saved` event; it re-renders on a `profile-heading-saved` event [src: raw/docs/profile-pane/README.md]. See [Profile heading](profile-heading.md).
- Accessibility: a baseline checklist and manual smoke test (keyboard, VoiceOver, 200% and 400% zoom) are kept in the repository, and an axe test runs [src: raw/docs/profile-pane/docs/accessibility-baseline-checklist.md] [src: raw/docs/profile-pane/docs/accessibility-smoke-test.md].
- Some test suites are skipped during the refactor (add-me-to-your-friends, chat-with-me, edit-profile, profile-card, qrcode, cv) [src: raw/docs/profile-pane/docs/refactor-test-plan.md] (2026-04-05).
- Milestone 2.k (2026-05): the pane was restructured into sections following the new design; editing moved away from the RDF forms workflow for now, to be revisited. Data decisions remain open (education, header phone/email/address, job title, country codes, languages, skills) [src: raw/blog/2026/NLnet-Grant-Milestone2k.html] (new interface).
- Milestone 2.e (2026-03): profile editor uses the same card style, with `profileForm.ttl` split into `resumeForm.ttl` and `otherPreferencesForm.ttl` (new interface) [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- Old interface: the Profile view shows a public profile and its friends; with edit permission, it can be edited in the Contact and Person views (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/views/profile/userguide.md].

## History

- 2026-03-11: nickname and pronouns moved from profile pane to contacts-pane RDF forms [src: raw/meetings/2026_03_11.md].
- 2026-06-24: decision that the heading has a full version on the Profile tab and a compact one elsewhere [src: raw/meetings/2026_06_24.md].

## Related

[Pane](pane.md), [Profile heading](profile-heading.md), [Contacts pane](contacts-pane.md), [Social pane](social-pane.md), [Navbar](navbar.md), [WebID](webid.md), [RDF forms](rdf-forms.md), [Source pane](source-pane.md)
