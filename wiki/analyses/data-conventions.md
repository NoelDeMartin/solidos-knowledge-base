# Data conventions

## Question

How do the databrowser and its panes store data in RDF on a Pod, and how is an issue tracker configured?

## Answer

Scope: `solid-panes/docs/conventions.md` (last changed 2025-09-17) and `issue-pane/docs/Configuration.md` (2025-10-28). Interface: not applicable (data model). The conventions document describes the tools created with the databrowser's **+** button: Addressbook, Notepad, Chat, LongChat, Meeting, Event, Link, Document, Folder and Source. Event and Link are marked `TODO` (not documented) in the source. [src: raw/docs/solid-panes/docs/conventions.md]

### Profile

- The WebID profile document is typed `foaf:PersonalProfileDocument` with `foaf:primaryTopic` pointing at the WebID (for example `/profile/card#me`); the person is typed `foaf:Person` and `schema:Person`. [src: raw/docs/solid-panes/docs/conventions.md]
- The profile links to the Pod with `solid:account` and `pim:storage`, to the inbox with `ldp:inbox`, and to preferences with `pim:preferencesFile`, `solid:publicTypeIndex` and `solid:privateTypeIndex`. [src: raw/docs/solid-panes/docs/conventions.md]

### Tools created with the + button

| Tool | Convention | Source |
|---|---|---|
| Address book | `vcard:AddressBook` with `vcard:nameEmailIndex` and `vcard:groupIndex` documents; people are `vcard:Individual`, groups `vcard:Group`. | [src: raw/docs/solid-panes/docs/conventions.md] |
| Notepad | `pim:Notepad`; lines are linked with `pim:next` and the last line points back to the notepad; participants use `flow:participation`. | [src: raw/docs/solid-panes/docs/conventions.md] |
| Chat | `mee:LongChat` in one document; messages use `dct:created`, `sioc:content`, `foaf:maker`, while the chat itself uses `dc:created` and `dc:author` for historical reasons. | [src: raw/docs/solid-panes/docs/conventions.md] |
| LongChat | Same type, but messages are in dated documents (for example `/long-chat/2019/04/17/chat.ttl`) found by following LDP container listings. | [src: raw/docs/solid-panes/docs/conventions.md] |
| Meeting | `mee:Meeting` with `mee:toolList`; details use the `ical:` namespace (`ical:summary`, not `dc:title`); materials are `mee:Tool` entries with `mee:target` and `mee:view`. | [src: raw/docs/solid-panes/docs/conventions.md] |
| Document | A dokieli document (HTML+RDFa, optionally with embedded Turtle, JSON-LD or TriG data blocks). | [src: raw/docs/solid-panes/docs/conventions.md] |
| Folder | Creates a new LDP container typed `ldp:BasicContainer`, `ldp:Container` and `ldp:Resource`, with `ldp:contains` for members. See [Container](../concepts/container.md). | [src: raw/docs/solid-panes/docs/conventions.md] |
| Source | Creates an empty document as an LDP resource; the content type is guessed from the extension (`source.ttl` is Turtle, `source.txt` is `text/plain`). See [Source pane](../concepts/source-pane.md) and [Content type](../concepts/content-type.md). | [src: raw/docs/solid-panes/docs/conventions.md] |

### Issue tracker configuration (issue-pane)

- A tracker is configured by a Turtle file, typically `index.ttl` in its own folder, with `index.ttl#this` typed `wf:Tracker`; the Data Browser then displays that folder as a tracker. There is no user-interface support for configuring a new tracker. [src: raw/docs/issue-pane/docs/Configuration.md]
- A tracker normally has one config file, one `state.ttl` that stores all issues (`wf:stateStore`) and optionally a `chat.ttl` for messages (`wf:messageStore`); the state and chat files must be created empty beforehand. "Issue" and "task" are used interchangeably. [src: raw/docs/issue-pane/docs/Configuration.md]

## Evidence

- `raw/docs/solid-panes/docs/conventions.md`
- `raw/docs/issue-pane/docs/Configuration.md`
