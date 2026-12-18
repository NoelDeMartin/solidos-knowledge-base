---
type: concept
title: Human-readable pane
description: Pane for text-oriented content types (HTML, Markdown, JSON, plain text, iframe) whose scope is under discussion.
sources:
  - resource: ../../raw/docs/markdown-pane/README.md
  - resource: ../../raw/meetings/2026_11_25.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_02_11.md
  - resource: ../../raw/meetings/2022_04_27.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/user-guide-legacy/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#HumanReadablePane
---

# Human-readable pane

Pane for text-oriented content types (HTML, Markdown, JSON, plain text, iframe). Its scope is under discussion: on 2026-11-25 the team decided to keep image and video panes separate [src: raw/meetings/2026_11_25.md].

## Names

Human-readable pane (prefLabel). The code and meetings also say "human pane" and "HumanReadablePane" [src: raw/releases/mashlib.md] [src: raw/meetings/2026_11_18.md]. A separate repository, markdown-pane, "renders, creates and edits markdown files" (its last commit is 2020-12-04); whether Markdown is a separate pane or part of this one in the new interface is not documented beyond the meetings below [src: raw/docs/markdown-pane/README.md].

## What the sources say

- Formats listed in the 2026-11 layout blog: Dokieli, HTML, plain text, PDF, MP4, Markdown, JSON and Word. In progress: a new PDF design, a Markdown extension, Word capabilities, accessibility, and making each format a web component (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Participants in the 2026-11-25 meeting confirmed the pane includes HTML, Markdown, JSON, plain text and an iframe. The original intent: content the browser can handle itself (iframe), later seen by one maintainer as text content types only [src: raw/meetings/2026_11_25.md].
- Representations are chosen by content type (HTML, Markdown, PDF, images, audio, video) or an `index.ttl` app type; by default the first available one renders (2026-06-03 description of the model) [src: raw/meetings/2026_06_03.md].
- The pane shows content-type-dependent icons, the only pane to do so; Markdown and document panes were merged into it earlier (2026-11-18) [src: raw/meetings/2026_11_18.md].
- Old interface: the legacy guide documents no human-readable pane under that name; resources of well-known types open in their own views (old interface, legacy guide) [src: raw/user-guide-legacy/README.md]. Not documented for the old interface beyond that.

## History

- 2022-04-27: a testing workshop planned integration tests using the human-readable pane [src: raw/meetings/2022_04_27.md].
- 2026-02-11: a dynamic icon in the human pane was implemented for Dokieli, Markdown and HTML [src: raw/meetings/2026_02_11.md].
- 2026-11-04: a PDF problem was traced to private versus public PDFs and an iframe/login problem when moving from NSS to CSS [src: raw/meetings/2026_11_04.md].
- 2026-11-25: Markdown and PDF improvements stay in the pane for now. Word (.docx) is to move to a dedicated [Office pane](office-pane.md) on a separate branch [src: raw/meetings/2026_11_25.md].

## Related

[Pane](pane.md), [Image pane](image-pane.md), [Video pane](video-pane.md), [Office pane](office-pane.md), [Source pane](source-pane.md), [Dynamic panes](dynamic-panes.md)
