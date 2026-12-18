---
type: concept
title: Type index
description: A Solid registry in the profile that lists where data of a type is stored in the Pod; meetings of 2026 say only four panes use type indexes.
sources:
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/meetings/2022_06_08.md
  - resource: ../../raw/meetings/2022_08_24.md
  - resource: ../../raw/meetings/2023_01_18.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_08_12.md
  - resource: ../../raw/meetings/2026_09_23.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#TypeIndex
---

# Type index

A type index is a registry that shows where a specific type of data (for example an address book) is stored. The 2026-08-12 meeting defined it as a "registry of where specific types of data" are stored [src: raw/meetings/2026_08_12.md]. The profile links to a public and a private type index with `solid:publicTypeIndex` and `solid:privateTypeIndex` (mixed interface) [src: raw/docs/solid-panes/docs/conventions.md].

## Names

"Type index", "typeindex", "TypeIndex" [src: raw/meetings/2023_01_18.md]. "Public type index" and "private type index" are the two kinds [src: raw/docs/solid-panes/docs/conventions.md]. "Community type index" appears in 2022 meetings as a way to also store a note in a community's index [src: raw/meetings/2022_06_08.md]. "Tool index" is not used in the sources as a label.

## What the sources say

- Purpose: the type index spec writes down how people already store and discover data in a pod; it describes current practice, not a future design (2023-01-18) [src: raw/meetings/2023_01_18.md].
- Use in SolidOS: only four panes use type indexes, each handles them slightly differently, and they are specific to panes, not to general files (2026-08-12) [src: raw/meetings/2026_08_12.md]. On 2026-09-23 it was noted that the indexes were only used for a few things, such as tracker and address book [src: raw/meetings/2026_09_23.md].
- Address books are added to an index only when made public or private through a widget (2022-08-24) [src: raw/meetings/2022_08_24.md].
- solid-logic exports `createTypeIndexLogic` for type index functionality [src: raw/docs/solid-logic/README.md].
- Deleting a resource: logic to remove its type index entry was added using a function that looks for indexes without creating them; type index management "has not been done basically", and a failing authorization on the index is a known concern (2026-08-12) [src: raw/meetings/2026_08_12.md].
- Server compatibility: on a server whose existing indexes use another type (`gss:TypeIndex`), solid-logic did not find them and created duplicates (2026-06-10) [src: raw/meetings/2026_06_10.md].
- Not documented: any use of type indexes in the new interface beyond the above.

## History

- 2022-08-24: a missing-type-index 404 fixed in solid-logic [src: raw/meetings/2022_08_24.md].
- 2023-01-18: discussion of the type index spec against the data interoperability work [src: raw/meetings/2023_01_18.md].
- 2026-08-12: decision to treat type index management as a ticket and let panes manage their own registrations [src: raw/meetings/2026_08_12.md].

## Related

[WebID](webid.md), [Pod](pod.md), [Resource](resource.md), [Solid standards](solid-standard.md).
