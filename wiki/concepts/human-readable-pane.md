---
type: concept
title: Human-readable pane
description: The human-readable pane renders text-oriented content (HTML, Markdown, JSON, plain text, PDF); the 2026-11 meeting decided image and video leave it and docx is to get its own pane.
sources:
  - resource: ../../raw/meetings/2026_11_25.md
    id: meeting-2026-11-25
generated:
  by: agent/claude-sonnet-5.5
  at: "2026-12-09T14:33:04+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#HumanReadablePane
x-solidos-status: current
x-solidos-scope:
  versions: "not documented by the source"
  period: "2026-11"
  interface: new
---
# Human-readable pane

## Definition
All claims are from the 2026-11-25 meeting (period 2026-11, new interface). A contributor confirmed the human-readable pane includes HTML, Markdown, JSON, plain text and an iframe, plus a format whose name is ambiguous in the transcript; the iframe displays HTML. [src: raw/meetings/2026_11_25.md]

- **Intended scope:** a maintainer said the original logic was for things the browser can handle by itself (via iframe, such as HTML), and another maintainer said the idea was to hold only text content types, while adding more is not necessarily an issue. [src: raw/meetings/2026_11_25.md]
- **Recent work:** a contributor reported finishing the human-readable panes, a PDF redesign, colour-coded refreshed JSON and Word (.docx) support, with a pull request out for review. [src: raw/meetings/2026_11_25.md]
- **Decision on image and video:** the earlier move of the image and video panes into the human-readable pane (nothing was merged) is reversed; they go back to their own panes, and the Markdown and PDF improvements stay in the human-readable pane for now. Dedicated Markdown or PDF panes may be considered in the later dynamic-panes discussion. [src: raw/meetings/2026_11_25.md]
- **Word (.docx):** the key decisions say docx rendering should move to a dedicated office pane in a separate branch, kept open for several releases and not part of the grant work goal. The detailed discussion records this as a proposal that needs more discussion, and a maintainer noted docx is not a text content type and could not be deleted (an XML issue raised years ago). [src: raw/meetings/2026_11_25.md]

The legacy guide does not mention a human-readable pane: not documented for the old interface.

## Related concepts
Broader: [Pane](pane.md).
## Source map
- `raw/meetings/2026_11_25.md` — The meeting discusses text-oriented formats in the human-readable pane and records that image and video panes remain separate. [src: raw/meetings/2026_11_25.md]
