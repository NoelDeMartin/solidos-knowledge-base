---
type: concept
title: Fetcher
description: Authenticated fetching inside the stack; stack code should use fetcher.webOperation() and not window.fetch or cross-fetch directly.
sources:
  - resource: ../../raw/docs/solidos/documentation/SolidOS_fetcher.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/meetings/2021_12_22.md
  - resource: ../../raw/meetings/2022_04_27.md
  - resource: ../../raw/meetings/2022_07_20.md
  - resource: ../../raw/meetings/2026_05_26.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Fetcher
---

# Fetcher

The rdflib fetcher object attached to the SolidOS `store`. It does more than fetch: it loads headers and other details into the store and runs checks, including authentication status [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].

## Names

Preferred label "Fetcher"; alternative labels "fetcher.webOperation", "SolidOS fetcher". The guide itself is titled "SolidOS Fetcher" [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].

## What the sources say

- **Rule for developers.** Within the stack do not use `window.fetch` or `cross-fetch` unless sure it will not interfere with user-defined fetches; use `fetcher.webOperation()`, which respects a user-defined fetch and falls back to cross-fetch or the Inrupt authenticated fetch [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]. The guide's commit date is 2022-04-14, and the "Inrupt authenticated fetch" fallback may predate the 2026 library change (see [Authentication library](authentication-library.md)).
- **Redefining fetch.** An rdflib app can set `window.solidFetch` or pass `{fetch: myFetch}` to `$rdf.fetcher`; an app using mashlib or panes can set `panes.UI.store.fetcher._fetch`. A redefined fetch must follow the Solid REST protocol (content types on writes, `wac-allow` headers in responses) or `fetcher.load` and `updateManager.update` will fail; Solid Rest is suggested as a client-side layer [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]. Redefining fetch does not alter authentication [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].
- **Public data.** The rdflib fetcher tries first with credentials and then without; forcing credentials to be omitted makes browsers kinder with CORS for public data, and the SolidOS fetcher supports omitting credentials [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].
- **Where it lives.** Each store has a fetcher; the SolidOS store with its fetcher is created in solid-logic [src: raw/docs/solidos/documentation/SolidOS_fetcher.md] [src: raw/docs/solid-logic/README.md].

## History

- 2021-12-22: a meeting noted that the solid-logic fetcher was problematic for overriding fetch (solid-logic is a singleton) and proposed being able to override it as an rdflib fetcher [src: raw/meetings/2021_12_22.md].
- 2022-04-27: `webOperation` was found to return text and resolve the response already, so it could not be used for blobs; a contributor used `_fetch` instead, and a backward-compatible wrapper was proposed [src: raw/meetings/2022_04_27.md].
- 2022-07-20: the fetcher guide was referenced in the meeting [src: raw/meetings/2022_07_20.md].
- 2026-05-26: a presentation of another team's web-components framework described shared authenticated fetchers that authenticate all components; the discussion asked whether a shared authenticated fetch API should be the minimum for interoperability [src: raw/meetings/2026_05_26.md].

## Related

[solid-logic](solid-logic.md), [Authentication library](authentication-library.md), [Authentication](authentication.md), [Web Components](web-components.md), [authentication and fetching](../analyses/authentication-and-fetching.md).
