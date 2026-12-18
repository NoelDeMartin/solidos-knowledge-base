---
type: concept
title: Trash
description: Folder in the new file explorer prototype to which items are moved before they can be permanently deleted.
sources:
  - resource: ../../raw/meetings/2026_09_23.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2022_06_08.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Trash
---

# Trash

A trash folder in the file explorer prototype: items are moved to it and can then be permanently deleted. A prototype only; the sources do not show it released.

## Names

Preferred label "Trash"; alternative labels "Trash folder", "Trash can", "Move to trash". New interface prototype only.

## What the sources say

- **Prototype (2026-09-23).** Dragging an item to the trash, or "move to trash", moves it there; inside the trash the option is "permanently delete". It was inspired by a suggestion from a team member [src: raw/meetings/2026_09_23.md].
- **Semantics concerns.** Users may expect automatic emptying; a login pop-up offering to delete items older than 90 days was suggested because server-side automatic deletion is not feasible [src: raw/meetings/2026_09_23.md].
- **Move problems (2026-10-07).** A trash is a container and moving is create plus delete; moving did not carry ACL and meta files, and the trash was made private on purpose. A maintainer advised not to use the move function for trash and proposed a reversible delete by renaming in place with a hidden prefix such as `.backup`, keeping the ACL [src: raw/meetings/2026_10_07.md].
- **Specification.** "The trash needs a full specification" and "is not in the Solid specification now"; adding it before LWS work could conflict with the standard [src: raw/meetings/2026_10_07.md].
- **Not documented.** Whether the trash is in a released version.

## History

- 2022-06-08: a participant said SolidOS should have a trash can; another noted deletion could be "incinerated" after two weeks [src: raw/meetings/2022_06_08.md].
- 2026-09-23: prototype shown [src: raw/meetings/2026_09_23.md].
- 2026-10-07: design problems and alternative [src: raw/meetings/2026_10_07.md].

## Related

[Delete](delete.md), [File explorer](file-explorer.md), [Container](container.md), [LWS](lws.md), [Access control](access-control.md).
