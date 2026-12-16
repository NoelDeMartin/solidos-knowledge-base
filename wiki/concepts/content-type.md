---
type: concept
title: Content type
description: Content type is the kind of a resource (for example text, HTML, Turtle, JavaScript, video) that influences which pane or view is offered for it.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
  - resource: ../../raw/docs/source-pane/README.md
    id: source-pane-readme
  - resource: ../../raw/user-guide-legacy/README.md
    id: legacy-user-guide
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
    id: data-conventions
generated:
  by: agent/copilot
  at: "2026-12-15T18:30:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ContentType
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: mixed
---
# Content type

## Definition
The raw sources do not define “content type”, but all three use it to decide which pane or view handles a resource.

- **Legacy guide (old interface):** the guide speaks of the “type of resource”: depending on the type of resource selected and the user’s role(s), different view options are displayed, and a resource of a well-known type is opened automatically in its view. [src: raw/user-guide-legacy/README.md]
- **Source-pane README (mixed interface):** JavaScript files (`.js`, `.mjs`, `.cjs`) offer and prefer Source even when a server omits MIME metadata or erroneously types the file as an LDP container. [src: raw/docs/source-pane/README.md]
- **Meeting, 2026-11 (new interface):** a maintainer said the human-readable pane was meant to contain only text content types (HTML and text), and docx was questioned because it is not a text content type. [src: raw/meetings/2026_11_25.md]
- **Meeting, 2026-11:** the human-readable pane already listed video as an allowed type, yet a separate video pane registered above it rendered video first; image and video were moved back to their own panes. [src: raw/meetings/2026_11_25.md]
- **Data conventions (mixed interface):** when a Source tool adds a new document to a container, the content type is guessed from the file extension (`source.ttl` becomes Turtle, `source.txt` becomes `text/plain`). [src: raw/docs/solid-panes/docs/conventions.md]

How content types are matched to panes in the new interface beyond these cases: not documented.

## Related concepts
Broader: [SolidOS](solidos.md).
Related: [Resource](resource.md), [Pane](pane.md), [Pane selection](pane-selection.md).
Also known as: Resource type (old interface)

## Source map
- `raw/meetings/2026_11_25.md` — The meeting discusses text content types and the separation of image and video panes. [src: raw/meetings/2026_11_25.md]
- `raw/docs/source-pane/README.md` — The README describes MIME metadata and JavaScript files that may be mistyped as LDP containers. [src: raw/docs/source-pane/README.md]
- `raw/user-guide-legacy/README.md` — The guide says the selected resource type and user roles affect the available views. [src: raw/user-guide-legacy/README.md]
- `raw/docs/solid-panes/docs/conventions.md` — Says the Source tool guesses the content type from the extension. [src: raw/docs/solid-panes/docs/conventions.md]
