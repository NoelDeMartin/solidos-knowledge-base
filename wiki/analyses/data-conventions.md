---
type: analysis
title: Data conventions of the databrowser and the issue tracker
description: How the databrowser stores profile, address book, notepad, chat, meeting and other tool data as RDF on a Pod, and how an issue tracker is configured.
sources:
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: solid-panes-conventions
  - resource: ../../raw/docs/issue-pane/docs/Configuration.md
    id: issue-pane-configuration
  - resource: ../../raw/docs/chat-pane/README.md
    id: chat-pane-readme
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "not documented by the sources"
  period: 2023-03/2025-10
  interface: mixed
---

# Data conventions of the databrowser and the issue tracker

Scope: the three files carry `interface: mixed` in their headers [src: raw/docs/solid-panes/docs/conventions.md] [src: raw/docs/issue-pane/docs/Configuration.md] [src: raw/docs/chat-pane/README.md]. They describe data on a [Pod](../concepts/pod.md), not screens, so no claim below is tied to one interface. Which interface a given tool belongs to is not documented there.

## Purpose of the conventions document

The databrowser conventions document says it describes how the databrowser stores data as triples in RDF documents on a Pod, and that it is a starting point for third-party app developers, because most Pods hold some data edited through the databrowser [src: raw/docs/solid-panes/docs/conventions.md]. It also says it may grow into a participatory wiki of data shape conventions for Solid [src: raw/docs/solid-panes/docs/conventions.md]. The file is the `docs/conventions.md` of [solid-panes](../concepts/solid-panes.md), at the commit dated 2025-09-17 [src: raw/docs/solid-panes/docs/conventions.md]. Each tool section links to a matching description on pdsinterop.org [src: raw/docs/solid-panes/docs/conventions.md].

It covers the tools that the databrowser "+" button can create: Addressbook, Notepad, Chat, LongChat, Meeting, Event, Link, Document, Folder and Source [src: raw/docs/solid-panes/docs/conventions.md].

## Profile

- The profile document is the document a [WebID](../concepts/webid.md) dereferences to. For a WebID `/profile/card#me` the document is `/profile/card`, typed `foaf:PersonalProfileDocument`, with `foaf:maker` and `foaf:primaryTopic` pointing to the WebID [src: raw/docs/solid-panes/docs/conventions.md].
- A person is typed `foaf:Person` and `schema:Person` and has a `foaf:name` [src: raw/docs/solid-panes/docs/conventions.md].
- The link from identity to Pod uses `solid:account`, `pim:storage` and `ldp:inbox` (the LDN inbox) [src: raw/docs/solid-panes/docs/conventions.md].
- Generic preferences are published with `pim:preferencesFile`, `solid:publicTypeIndex` and `solid:privateTypeIndex` [src: raw/docs/solid-panes/docs/conventions.md]. See [Type index](../concepts/type-index.md).

## Address book

An address book is a document with a subject typed `vcard:AddressBook`, a `dc:title` and an `acl:owner`. The people index and group index may be separate documents, linked with `vcard:nameEmailIndex` and `vcard:groupIndex`. A person is `vcard:Individual` with `vcard:fn` and `vcard:inAddressBook`; a group is `vcard:Group`, linked with `vcard:includesGroup` [src: raw/docs/solid-panes/docs/conventions.md]. The person and group triples must sit in the people and group index documents respectively [src: raw/docs/solid-panes/docs/conventions.md]. See [Contacts pane](../concepts/contacts-pane.md).

## Notepad

A notepad is typed `pim:Notepad` with `dc:author`, `dc:created` and `dc:title`. Lines form a linked list through `pim:next`; the last line points back to the notepad itself. Each line has `dc:author` and `dc:content`. A participation node (`flow:participation`, `flow:participant`, `ical:dtstart`, `ui:backgroundColor`) records who is editing [src: raw/docs/solid-panes/docs/conventions.md].

## Chat and long chat

- Chat: one document whose subject is typed `mee:LongChat` (the document uses that type for plain Chat too), with `dc:author`, `dc:created`, `dc:title`. A message has `dct:created`, `sioc:content` and `foaf:maker` [src: raw/docs/solid-panes/docs/conventions.md].
- The document notes that, for historical reasons, the conversation uses `dc:created` and `dc:author` while the messages use `dct:created` and `foaf:maker` [src: raw/docs/solid-panes/docs/conventions.md].
- Long chat: the same, except that LDP containers are used to discover the triples. An index document (for example `/long-chat/index.ttl`) describes the chat, and messages go in date-based documents such as `/long-chat/2019/04/17/chat.ttl`, each linked from the index with `flow:message`. Those documents need not be listed in the index, because they are found by following container member listings [src: raw/docs/solid-panes/docs/conventions.md]. See [Container](../concepts/container.md).
- The `chat-pane` README describes the pane as a Solid-compatible chat applet for the solid-panes framework, extracted from the solid-panes monolith, built with `npm install && npm run build && cd dist && npx serve`, and deployable as a stand-alone app; it invites wishlists in the issue list. The file is dated 2023-03-08 [src: raw/docs/chat-pane/README.md]. See [Chat pane](../concepts/chat-pane.md).

## Meeting

A meeting is a document with a subject typed `mee:Meeting`, with `dc:author`, `dc:created`, a participation node, `ui:backgroundColor` and `mee:toolList`. Details use the `ical` namespace (`ical:summary` rather than `dc:title`, plus `ical:comment`, `ical:dtstart`, `ical:dtend`, `ical:location`). Material is added as a `mee:Tool` node with `mee:target`, `rdf:label` and `mee:view` (for example "iframe") and a `flow:attachment` [src: raw/docs/solid-panes/docs/conventions.md].

## Other tools

- Schedulable Event and Link: the sections contain only "TODO" [src: raw/docs/solid-panes/docs/conventions.md]. Their data conventions are not documented there.
- Document (dokieli): the section describes dokieli as a client-side editor for decentralised article publishing, whose HTML+RDFa documents can embed Turtle, JSON-LD and TriG, and refers to dokieli's own documentation for its conventions [src: raw/docs/solid-panes/docs/conventions.md].
- Folder: adding a Folder tool creates a new LDP container; the document shows it typed `ldp:BasicContainer`, `ldp:Container`, `ldp:Resource`, with `ldp:contains`, `dct:modified`, `stat:mtime` and `stat:size` [src: raw/docs/solid-panes/docs/conventions.md]. See [Resource](../concepts/resource.md).
- Source: adding a Source tool to a container creates an empty LDP resource; the content type is guessed from the file extension [src: raw/docs/solid-panes/docs/conventions.md]. See [Source pane](../concepts/source-pane.md).

## Issue tracker configuration

The `issue-pane` Configuration document (commit dated 2025-10-28) describes the tracker as flexible, configured through a file; it says there is no user interface for a user to configure a new tracker [src: raw/docs/issue-pane/docs/Configuration.md]. "Issue" and "task" are used interchangeably [src: raw/docs/issue-pane/docs/Configuration.md]. See [Issue tracker](../concepts/issue-tracker.md).

- Setup: create empty state (and optional chat) files and a config file, then open the tracker URI in a browser, where the databrowser runs the needed code. Typical layout: a folder with `index.ttl` (config, tracker object `index.ttl#this`), `state.ttl` and optionally `chat.ttl` [src: raw/docs/issue-pane/docs/Configuration.md].
- The tracker object is typed `wf:Tracker` with `wf:stateStore` and `wf:messageStore`; the vocabulary is the Workflow namespace `http://www.w3.org/2005/01/wf/flow#` [src: raw/docs/issue-pane/docs/Configuration.md].
- States: the simplest choice is the predefined `wf:Task`, whose subclasses are `wf:Open` and `wf:Closed`, set with `wf:stateClass`, `wf:initialState`, `wf:issueClass`. Custom states are subclasses of a project superclass, some also subclasses of `wf:Open` (only open issues are shown by default), optionally with `ui:backgroundColor`, declared as an `owl:disjointUnionOf`; the classes must explicitly be subclasses of `wf:Task` because solid-ui and rdflib do not deduce that [src: raw/docs/issue-pane/docs/Configuration.md].
- Categories: disjoint classes named with `wf:issueCategory` become extra columns in the issue list [src: raw/docs/issue-pane/docs/Configuration.md].
- Sub-issues: switched on with `wf:allowSubIssues true` [src: raw/docs/issue-pane/docs/Configuration.md].
- Issue contents: by default a title, description, creation date, state, text status, a small chat thread and a place to drag related things. More properties come from `wf:propertyList` or from an entry form given by `wf:extrasEntryForm` (see [RDF forms](../concepts/rdf-forms.md) and [Forms and visual language](forms-and-visual-language.md)) [src: raw/docs/issue-pane/docs/Configuration.md].
- Assignees: people come from a DOAP project that names the tracker as its `doap:bug-database` (with `doap:developer`), and/or from a VCARD group set with `wf:assigneeGroup`. The group option is labelled "new, untested" [src: raw/docs/issue-pane/docs/Configuration.md].
- History and future: the tracker was modelled on the Roundup issue tracker. The file says that, as of 2019-09, there is no user interface to create a tracker, and plans an `issueURITemplate` for sub-folder storage and a virtual tracker that aggregates several trackers; neither is documented as implemented [src: raw/docs/issue-pane/docs/Configuration.md]. The "Currently (2019-09)" statement predates the file's 2025-10-28 commit date, so whether it still holds is not documented (inference).

## Related

[Pod](../concepts/pod.md), [WebID](../concepts/webid.md), [Pane](../concepts/pane.md), [Pane docs catalog](pane-docs-catalog.md), [Forms and visual language](forms-and-visual-language.md)
