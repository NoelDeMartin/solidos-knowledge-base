---
type: concept
title: Contacts pane
description: Pane that displays a personal contact and address books (vcard:AddressBook).
sources:
  - resource: ../../raw/docs/contacts-pane/README.md
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/user-guide-legacy/views/addressbook/userguide.md
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2eAnd2j.html
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2026_03_11.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ContactsPane
---

# Contacts pane

Pane that displays a personal contact and address books (`vcard:AddressBook`) [src: raw/docs/contacts-pane/README.md].

## Names

Contacts pane (prefLabel), `contacts-pane`. "Address book" (also "Address Book view") is the name in the legacy guide (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/views/addressbook/userguide.md]. The 2026 blog also says "address book" for the new design [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].

## What the sources say

- Data convention: an address book is a document typed `vcard:AddressBook`, with people and group indexes; a person is a `vcard:Individual` and a group a `vcard:Group` [src: raw/docs/solid-panes/docs/conventions.md].
- The pane tests use axe-core/jest-axe accessibility checks [src: raw/docs/contacts-pane/README.md].
- New interface (2026-03 milestone 2.e/2.j): the address book got a modern look using the SolidOS theme; individual and organization forms were consolidated into `individualAndOrganizationForm.ttl`; nickname and pronouns are now in contacts-pane; the pane also renders the individual form used in the profile editor; a Turtle file of type `vcard:Group` is displayed as a regular Turtle file; a new address book cannot be created from inside an existing type index [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- New interface (2026-11): the updated address book design uses the new solid-ui web components and was released outside the NLnet grant scope [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Old interface: contacts and groups, search, new contact (must belong to at least one group), group sharing, and tools such as finding duplicate cards and statistics; a contact opens in a Profile view (old interface, legacy guide) [src: raw/user-guide-legacy/views/addressbook/userguide.md].

## History

- 2026-03-11: decision to move nickname and pronouns to contacts-pane RDF forms so contacts without a WebID can have them; contacts pane to be released separately [src: raw/meetings/2026_03_11.md].

## Related

[Pane](pane.md), [Profile pane](profile-pane.md), [RDF forms](rdf-forms.md), [Type index](type-index.md), [Data conventions](../analyses/data-conventions.md), [Pane docs catalog](../analyses/pane-docs-catalog.md)
