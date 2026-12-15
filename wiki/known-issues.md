# Known issues

This file tracks unresolved issues and caveats discovered during maintenance.

## Current status

Open items from the 2026-11-25 team meeting (period 2026-11, new interface). Each is unresolved in the source; check newer sources before treating it as current. [src: raw/meetings/2026_11_25.md]

- **Dynamic pane registration:** the query-string method is acknowledged as a security problem, and a uniform, secure, well-defined approach is not done. The team plans to look into dynamically loaded panes before the Solid Symposium in May 2027. Related: [Pane](concepts/pane.md).
- **Image/video vs human-readable pane:** separate panes restored; merging or splitting postponed until dynamic panes. Related: [Human-readable pane](concepts/human-readable-pane.md).
- **docx:** key decisions say move to an office pane in a separate branch; the detailed discussion calls it a proposal needing more discussion, and a maintainer noted docx cannot be deleted because of an old XML issue. Related: [Human-readable pane](concepts/human-readable-pane.md).
- **Sharing pane:** ownership and ACP levels to be put to the community; folder versus contents default; role renames; "showing folders and files based on permissions" has no recorded decision. Implementation status of the listed items is not documented. Related: [Sharing pane](concepts/sharing-pane.md), [Access control](concepts/access-control.md).
- **Three-dot menu:** Delete and later public/private index settings are planned for it; "internal" is not defined in the source. Related: [Three-dot menu](concepts/three-dot-menu.md).
- **Default branch:** tags, automatic release notes and GitHub Pages branches must be confirmed before staging becomes the default.
- **Release 3.2.0:** waits for the file explorer to be finished; a maintainer objected to the "320 next" tagging because it could block a 3.1.x fix release. Related: [File explorer](concepts/file-explorer.md).
- **Dependencies:** minor updates are done on staging; major production dependency updates (especially TypeScript) are deferred.

## Documentation gaps

Documented only in the legacy guide (old interface); the new-interface meaning is not documented: [Pod](concepts/pod.md), [Storage](concepts/storage.md), [Storage menu item](concepts/storage-menu-item.md), [File tree](concepts/file-tree.md). [src: raw/user-guide-legacy/README.md]

Not documented in any raw source: a formal definition of [mashlib](concepts/mashlib.md), what ACP stands for, what the image pane does, and the new-interface label for "Your storage".

Alternative labels in `config/taxonomy.ttl` that no raw source supports (proposed for human review, not removed): Data pane, Personal Online Data, code pane, code viewer, Resource tree, Sharing tool, and "Storage" as the new-interface label.
