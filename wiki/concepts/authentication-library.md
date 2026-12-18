---
type: concept
title: Authentication library
description: The library the SolidOS stack uses for login and sessions (the authn and authSession exports of solid-logic).
sources:
  - resource: ../../raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md
  - resource: ../../raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2026_05_20.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_06_10.md
  - resource: ../../raw/meetings/2026_06_17.md
  - resource: ../../raw/meetings/2026_07_01.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#AuthenticationLibrary
---

# Authentication library

The library the stack uses for login and sessions, exposed through the `authn` and `authSession` exports of [solid-logic](solid-logic.md) [src: raw/docs/solid-logic/README.md].

## Names

Preferred label "Authentication library"; alternative labels "authentication-library", "authSession", "Auth library". Meetings call the 2026 replacement "UVDSL" or "uvdsl-oidc" client and the old one the "Inrupt" client [src: raw/meetings/2026_06_17.md].

## What the sources say

- **Current client.** solid-logic's ESM bundles externalise `@uvdsl/solid-oidc-client-browser` [src: raw/docs/solid-logic/README.md] (README commit 2026-07-05).
- **Earlier client.** The Inrupt `@inrupt/solid-client-authn-browser` dependency in solid-logic was upgraded from 1.17 to 3.1.0 in 2025-09 [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].
- **Earlier still.** A September 2021 upgrade replaced the deprecated solid-auth-client; in February 2022 the code moved from solid-ui to solid-logic [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]. Login redirects to another domain, login from an iFrame and the logout flow behave differently after that upgrade [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- **Which call to use.** Use `authn.currentUser()` to ask whether a user should have access; use `authSession.info.webId` only during session operations; `await authn.checkUser()` activates a session after login [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md] (file commit date 2022-08-23). That file writes `solid-ui.authn`; the mashlib README says there is no `authn` in solid-ui after mashlib 1.7.18 [src: raw/docs/mashlib/README.md].
- **Login pop-up.** `UI.login.loginStatusBox` replaces the old `UI.authn.loginStatusBox` [src: raw/docs/mashlib/README.md].

## History

- 2026-05-20: a task was recorded to replace the Inrupt OIDC client with the UVDSL Solid OIDC client (solid-logic issue 274) [src: raw/meetings/2026_05_20.md].
- 2026-06-03: a `browse.html` bug appeared on the Inrupt client but was fixed on the UVDSL one; a contributor suggested an adapter pattern so libraries can be swapped or both kept [src: raw/meetings/2026_06_03.md].
- 2026-06-10: initial replacement work reported as ready on a branch, not yet merged to staging [src: raw/meetings/2026_06_10.md].
- 2026-06-17: the new library (UVDSL) reported as merged to staging; its lack of a Node version broke tests in panes still on Webpack [src: raw/meetings/2026_06_17.md].
- 2026-07-01: the team had switched to the UVDSL library in SolidLogic and would not adopt a parallel library from another organisation until at least autumn [src: raw/meetings/2026_07_01.md].
- 2026-08-19 to 2026-08-26: mashlib v2.3.0 to v2.3.3 ("Uvdsl2") [src: raw/releases/mashlib.md]; the 2026-10 blog names v2.3.3 as the switch [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## Conflicts

- The taxonomy says the migration was decided in 2026-05 and merged into staging. The sources show the decision/task on 2026-05-20 and the merge to staging reported on 2026-06-17, not in 2026-05 [src: raw/meetings/2026_05_20.md] [src: raw/meetings/2026_06_17.md].

## Related

[solid-logic](solid-logic.md), [Authentication](authentication.md), [Fetcher](fetcher.md), [WebID](webid.md), [authentication and fetching](../analyses/authentication-and-fetching.md).
