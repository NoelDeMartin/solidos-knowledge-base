---
type: concept
title: Authentication
description: Identifying a user to a server so that access can be granted; in the SolidOS stack it is handled by the authentication library.
sources:
  - resource: ../../raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md
  - resource: ../../raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/docs/specs/solid-protocol-0.11.0.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
  - resource: ../../raw/meetings/2026_05_27.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_06_17.md
  - resource: ../../raw/meetings/2026_10_07.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#Authentication
---

# Authentication

Authentication identifies a user to a [Solid server](solid-server.md) so that access can be granted. In the stack the login code lives in solid-logic, exported as `authn` and `authSession` [src: raw/docs/solid-logic/README.md] [src: raw/docs/mashlib/README.md]. The library-level detail belongs to [Authentication library](authentication-library.md).

## Names

"Authentication", "authn"; "Auth" is a generic altLabel, to be read in this sense only when it means login or identity.

## What the sources say

- Standard: the current recommendation is Solid-OIDC; WebID-TLS was the initial mechanism and can still be used as an additional method (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html]. Unauthenticated requests to a protected resource get a 401 (or 404 where preferred) (Solid Protocol 0.11.0) [src: raw/docs/specs/solid-protocol-0.11.0.html].
- 2021 upgrade: SolidOS replaced the deprecated solid-auth-client with a Solid-OIDC based library; the code first lived in solid-ui and, as of February 2022, in solid-logic [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]. Login redirects to another domain no longer work, login or logout from an iframe is no longer possible, and logging out is a double action at the identity provider [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- Where the functions are: `authn` moved from solid-ui to solid-logic; the login pop-up is `UI.login.loginStatusBox`, and the old `UI.authn.loginStatusBox` stopped working from mashlib v1.8.0 [src: raw/docs/mashlib/README.md].
- Private sites: an app can set `window.SolidAppContext` with `noAuth` and a `webId` so that it treats the user as logged in on a private site without Solid authentication; code should use `authn.currentUser()` instead of reading the session's WebID directly [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]. See [WebID](webid.md).
- Current library: solid-logic externalises the auth library `@uvdsl/solid-oidc-client-browser` [src: raw/docs/solid-logic/README.md]. It replaced the Inrupt library in mashlib v2.3.3, a change listed as not part of the grant work [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Future: LWS allows other authentication, such as DIDs, which SolidOS may need (2026-10-07) [src: raw/meetings/2026_10_07.md]. See [Linked Web Storage](lws.md).

## History

- 2026-05-27: the authentication migration was named the central technical theme; it was to merge early into staging [src: raw/meetings/2026_05_27.md].
- 2026-06-03: suggestion to put the auth library behind an adapter so libraries can be swapped; a browse.html regression was found on solidcommunity.net with the old client [src: raw/meetings/2026_06_03.md].
- 2026-06-17: the new library was merged to staging; it had no Node version, which broke tests in some panes; priority became an authentication-focused release [src: raw/meetings/2026_06_17.md].

## Related

[Authentication library](authentication-library.md), [WebID](webid.md), [Access control](access-control.md), [Solid standards](solid-standard.md), [Staging branch workflow](staging-branch-workflow.md), [Fetcher](fetcher.md).
