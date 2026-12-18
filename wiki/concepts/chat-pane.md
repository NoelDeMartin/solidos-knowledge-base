---
type: concept
title: Chat pane
description: Pane for chats stored in a Pod (mee:LongChat; messages in one document or in dated documents).
sources:
  - resource: ../../raw/docs/chat-pane/README.md
  - resource: ../../raw/docs/solid-panes/docs/conventions.md
  - resource: ../../raw/docs/project-pod/Chat.html
  - resource: ../../raw/user-guide-legacy/README.md
  - resource: ../../raw/user-guide-legacy/views/chat/userguide.md
  - resource: ../../raw/user-guide-legacy/views/longchat/userguide.md
  - resource: ../../raw/meetings/2026_07_29.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_09_09.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#ChatPane
---

# Chat pane

Pane for chats stored in a Pod (`mee:LongChat`; messages in one document or in dated documents) [src: raw/docs/solid-panes/docs/conventions.md].

## Names

Chat pane (prefLabel), `chat-pane`. "Chat" is a short chat session and "Long Chat" a multi-day session in the legacy guide (old interface, legacy guide, commit 9b7b02b7, 2022-11-19) [src: raw/user-guide-legacy/README.md]. The bare word "Chat" is also ordinary prose; this page applies only to the pane.

## What the sources say

- README: a "Solid-compatible chat discussion applet for solid-panes", extracted from the solid-panes monolith; it can be deployed as a stand-alone Solid app. The latest commit shown is 2023-03-08 [src: raw/docs/chat-pane/README.md].
- Data convention: a chat is `mee:LongChat`; short chat keeps all triples in one `chat.ttl`; Long Chat uses an LDP container and dated message documents (for example `/long-chat/2019/04/17/chat.ttl`). Chat-level terms are `dc:created` and `dc:author`; message-level terms are `dct:created` and `foaf:maker` [src: raw/docs/solid-panes/docs/conventions.md].
- The vision page (file dated 2023-08-31) defines Chat as text messaging between individuals or groups, and wants it to scale from a three-message chat in a tracker issue to a community forum, be compatible with Matrix functionality and adapt from mobile to multi-column screens [src: raw/docs/project-pod/Chat.html].
- Old interface: the legacy guide lists Chat and Long Chat as primary views; their own user guide pages contain only a title (old interface, legacy guide) [src: raw/user-guide-legacy/views/chat/userguide.md] [src: raw/user-guide-legacy/views/longchat/userguide.md].
- The new interface design for chat exists (Figma), with threads modelled on Matrix; the chat pane is not in the NLnet grant scope (new interface, 2026-07 and 2026-10) [src: raw/meetings/2026_07_29.md] [src: raw/meetings/2026_10_07.md]. How much of this design is implemented is not documented.

## History

- 2026-07-29: chat pane, meeting pane and issue tracker removed from the current grant scope; they could return in a follow-up grant [src: raw/meetings/2026_07_29.md].
- 2026-09-09: the chat pane already uses a creator-like predicate on every message meaning the message author, which complicates a proposed "creator" field for files [src: raw/meetings/2026_09_09.md].
- 2026-10-07: design decisions: rename removed, "add member" treated as manage access (the chat's ACL), no "leave chat", delete possible because a chat is a container, first version with a chat panel on the right [src: raw/meetings/2026_10_07.md].

## Related

[Pane](pane.md), [Manage access](manage-access.md), [NLnet grant](nlnet-grant.md), [Data conventions](../analyses/data-conventions.md)
