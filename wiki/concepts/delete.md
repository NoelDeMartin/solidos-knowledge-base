---
type: concept
title: Delete
description: Action that removes a resource or container; in 2026-12 it moved out of the Under the hood pane into the three-dot menu with a single "cannot be undone" confirmation.
sources:
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/user-guide-legacy/views/underthehood/userguide.md
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_08_19.md
  - resource: ../../raw/meetings/2026_09_09.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_12_09.md
  - resource: ../../raw/meetings/2026_12_16.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Delete
---

# Delete

The action that removes a resource or container from a Pod. Short page; the sources document it in two interface generations.

## Names

Preferred label "Delete"; alternative labels "Delete resource", "Delete action". The old-interface location is the "Under the Hood" view [src: raw/user-guide-legacy/views/underthehood/userguide.md].

## What the sources say

### Protocol

- Servers MUST support HTTP DELETE; a DELETE on a storage root container or its ACL resource gets 405; deleting a container with contents gets 409; deleting a resource removes the containment triple and auxiliary resources (Solid Protocol 0.11.0, dated 2024-05-12) [src: raw/docs/specs/solid-protocol-0.11.0.html].

### Old interface

- A user with delete permission deletes folders and data resources via the Under the Hood view: open the resource, click the Under the Hood icon, hover left of Refresh to reveal a Remove icon, click it and confirm with "Delete file". Power user and Developer roles must be enabled in Preferences; the browser must be refreshed to see the change in the Folder view (old interface, legacy guide, commit 2022-11-19) [src: raw/user-guide-legacy/views/underthehood/userguide.md] [src: raw/user-guide-legacy/README.md].

### New interface

- **Placement.** Delete moved from the Under the hood pane into the three-dot menu of a resource; it was said to be hidden before because it was expected to be rare and accidental use should be avoided (new interface, 2026-12-09) [src: raw/meetings/2026_12_09.md].
- **Confirmation.** One alert, "...cannot be undone", is kept; a type-the-name confirmation was rejected; the redundant "Resource deleted" alert is removed; a loading indicator is added (new interface, 2026-12-09) [src: raw/meetings/2026_12_09.md].
- **Status.** On 2026-12-16 delete was reported added to the three-dot menu [src: raw/meetings/2026_12_16.md].
- **Containers.** The delete logic existed; on 2026-06-10 deleting an empty container was implemented, and recursive delete with warnings existed in SolidLogic but not in the UI [src: raw/meetings/2026_06_10.md].

## History

- 2026-06-10: delete agreed as a universal action in the menu; logic not changed [src: raw/meetings/2026_06_10.md].
- 2026-08-19: a release rule: do not remove essential features such as a delete button without an alternative such as a three-dot menu [src: raw/meetings/2026_08_19.md].
- 2026-09-09: a proposal for recursive delete when `index.ttl` is deleted (deleting it leaves a pane's data but loses the pane view); the outcome is not stated in the part read here [src: raw/meetings/2026_09_09.md].
- 2026-10-07: delete chat possible because a chat is a container; soft delete (trash) discussed [src: raw/meetings/2026_10_07.md].
- 2026-12-09 and 2026-12-16: see above.

## Related

[Three-dot menu](file-actions-menu.md), [Trash](trash.md), [Container](container.md), [Resource](resource.md), [File explorer](file-explorer.md), [legacy user guide](../analyses/legacy-user-guide.md), [solid specs](../analyses/solid-specs.md).
