---
type: concept
title: solid-logic
description: Core business logic of SolidOS, usable by any web app, separated from UI components.
sources:
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solidos/documentation/SolidOS_fetcher.md
  - resource: ../../raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
  - resource: ../../raw/meetings/2022_07_13.md
  - resource: ../../raw/meetings/2022_06_29.md
  - resource: ../../raw/meetings/2026_06_10.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#SolidLogic
---

# solid-logic

"Core business logic of SolidOS which can be used for any webapp as well" [src: raw/docs/solid-logic/README.md]. It exports, among others, the RDF `store`, `authn`, `authSession`, ACL constants, type index logic and error classes [src: raw/docs/solid-logic/README.md].

## Names

Preferred label "solid-logic"; alternative labels "SolidLogic", "Solid logic". Meetings write "SolidLogic" [src: raw/meetings/2026_06_10.md].

## What the sources say

- **Purpose.** It separates business logic from UI so people using other UI frameworks, and even non-web apps such as CLI tools, can reuse it. It was created when the "chat with me" feature needed logic shared between chat-pane and profile-pane [src: raw/docs/solid-logic/README.md].
- **Install.** `npm install solid-logic rdflib`; rdflib is still required by the published bundles. UMD bundles expose `window.SolidLogic`; ESM bundles externalise rdflib and the auth library packages `@uvdsl/solid-oidc-client-browser` [src: raw/docs/solid-logic/README.md]. README commit date 2026-07-05.
- **Stack.** TypeScript, Vite, Vitest, ESLint. Release: change the version and push to main, which triggers the npm release script in CI [src: raw/docs/solid-logic/README.md].
- **Authentication.** `authn` and `authSession` live here since authn moved out of solid-ui (February 2022 per the auth upgrade doc) [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md] [src: raw/docs/mashlib/README.md]. See [Authentication library](authentication-library.md).
- **Fetcher.** The SolidOS `store` carries a fetcher defined in solid-logic [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]. See [Fetcher](fetcher.md).
- **Extensions 2026-11.** The layout and file explorer work extended solid-logic with a people-search "Directory", a consolidated Resource Logic API (container, storage root, index document and media type helpers, content type, ETag, WAC-Allow, editability) and a consolidated ACL Logic API [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## History

- 2022-06-29: solid-logic was still being refactored; the discovery logic (loadProfile, loadPreferences, type indexes) was being reconciled with the existing profile and type index logic [src: raw/meetings/2022_06_29.md].
- 2022-07-13: the refactor moved from object-oriented code to functional code with injected higher-order functions; a contributor noted solid-logic is "tailored to solidOS" and cannot be given an own store [src: raw/meetings/2022_07_13.md].
- 2026-06-10: a bug was found where SolidLogic creates `solid:TypeIndex` containers on a server (GSS) where equivalent `gss:TypeIndex` ones already exist; a low-priority backlog item [src: raw/meetings/2026_06_10.md].

## Related

[SolidOS stack](solidos-stack.md), [Authentication library](authentication-library.md), [Fetcher](fetcher.md), [Type index](type-index.md), [solid-ui](solid-ui.md), [Mashlib](mashlib.md), [authentication and fetching](../analyses/authentication-and-fetching.md).
