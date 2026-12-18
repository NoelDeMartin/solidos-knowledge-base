---
type: analysis
title: Authentication and fetching in SolidOS
description: How SolidOS code handles login (the 2021 authentication upgrade filed as "DPoP"), the rdflib fetcher, private resources, and where authentication logic lives in solid-logic.
sources:
  - resource: ../../raw/docs/_manifest.csv
  - resource: ../../raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md
  - resource: ../../raw/docs/solidos/documentation/SolidOS_fetcher.md
  - resource: ../../raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md
  - resource: ../../raw/docs/solid-logic/README.md
  - resource: ../../raw/docs/mashlib/README.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "auth upgrade doc commit f0c4e9c (2023-01-24); fetcher doc a6d65fa (2022-04-14); private resources doc d09904c (2022-08-23); solid-logic README 698e89e (2026-07-05)"
  period: 2021-09/2026-07
  interface: mixed
---

# Authentication and fetching in SolidOS

Developer documentation on how SolidOS code logs a user in and reads and writes data. The three documents in `documentation/` are from 2022-2023; the solid-logic README is from 2026-07-05 [src: raw/docs/_manifest.csv]. Where they differ, both are stated. Concepts: [authentication](../concepts/authentication.md), [fetcher](../concepts/fetcher.md), [authentication library](../concepts/authentication-library.md), [solid-logic](../concepts/solid-logic.md).

## The authentication upgrade (file named "DPoP")

The file `auth-upgrade-to-use-DPoP.md` has "DPoP" in its name but its text does not use the term; it describes the "Sep 2021 auth upgrade", in which the deprecated `solid-auth-client` library was replaced by a newer authentication library (the text names it with the same name again, which looks like a typo, so the new library is not named reliably) [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]. The link between this upgrade and DPoP is therefore not stated in the text (not documented). The same document mentions "Solid-OIDC" knowledge-transfer videos [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].

- **Where the code lived.** At first in solid-ui; "as of February 2022" it was refactored into solid-logic [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]. The mashlib README says there is no more `authn` in solid-ui after mashlib 1.7.18 (solid-ui 2.4.16), and that `currentUser`, `checkUser`, `saveUser`, `offlineTestID` moved to solid-logic's `authn` [src: raw/docs/mashlib/README.md].
- **Login example.** The document shows `UI.login.loginStatusBox(...)` for the login banner, `authSession.handleIncomingRedirect()` to finish login, `authSession.info.isLoggedIn` and `authn.currentUser().uri` for the WebID; full code in profile-pane's `dev/index.ts` and mashlib's `static/browse.html` [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]. The mashlib README says `UI.authn.loginStatusBox` stopped working from v1.8.0 and `UI.login.loginStatusBox` must be used; `logIn`, `logInLoadProfile`, `logInLoadPreferences` were renamed `ensureLoggedIn`, `ensureLoadedProfile`, `ensureLoadedPreferences` [src: raw/docs/mashlib/README.md].
- **Redirects.** A login started on one domain can no longer redirect to a different domain after success; the document calls the old behaviour a debatable security gap and asks for reports of workarounds [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- **Other developers.** Login code must be adapted in all older Solid apps to work with the current Solid server; one cannot log in or out from an iFrame anymore [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- **Logout.** Logging out is a double action in the decentralised setup: lose access to the application frontend, and stop consenting the application to access the pod, by invalidating cookies and session; token expiry depends on the identity provider configuration [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].
- **UX from NSS.** Before-and-after diagrams of login from the server are in a GitHub discussion; the diagram is NSS dependent [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md].

## solid-logic and the auth library (2026)

The solid-logic README (2026-07-05) shows `authn` and `authSession` exports and `authn.currentUser()` in examples. It states that the ESM bundles externalize rdflib and the auth library packages `@uvdsl/solid-oidc-client-browser` and its `/core` entry; the UMD bundles externalize only rdflib [src: raw/docs/solid-logic/README.md]. Whether this library is the one meant by the 2021 upgrade document is not documented. solid-logic also exports `getSuggestedIssuers` (identity provider suggestions), `ACL_LINK`, `createTypeIndexLogic` and the error classes `UnauthorizedError`, `NotFoundError`, `FetchError` [src: raw/docs/solid-logic/README.md]. See [type index](../concepts/type-index.md).

mashlib globals: authentication session is `SolidLogic.authSession`, the store is `SolidLogic.store`, the current user `SolidLogic.authn.currentUser()`; the older paths `UI.authn...`, `UI.store`, `panes.UI.store` no longer work [src: raw/docs/mashlib/README.md].

## The fetcher (2022)

- **Redefining fetch.** An app may redefine the method rdflib and SolidOS use to read and write, for example to handle `file:` or `browser:` protocols or local-first replication. With rdflib: set `window.solidFetch` (browser) or `global.solidFetch` (Node), or pass `{fetch: myFetchMethod}` to `$rdf.fetcher(store, ...)`. With mashlib or panes: `panes.UI.store.fetcher._fetch = myFetchMethod` [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].
- **Limits.** The fetcher also loads headers into the store and checks authentication; redefining fetch changes only the reading and writing. The replacement must follow the Solid REST protocol (content types on writes, `wac-allow` headers in responses) or `fetcher.load` and `updateManager.update` fail; the Solid Rest library can supply this layer [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].
- **Rule for SolidOS developers.** Do not use `window.fetch` or `cross-fetch` unless sure it will not interfere with user-defined fetches; use `fetcher.webOperation()` [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].
- **Public data.** The rdflib fetcher first tries with credentials, then without after a failure. Omitting credentials makes the browser kinder with CORS for servers that use the `*` wildcard, so for public data forcing credentials to be omitted is recommended, and solid-logic and solid-ui (Wikidata autocomplete, SPARQL queries) use that option [src: raw/docs/solidos/documentation/SolidOS_fetcher.md].

## Private resources (2022)

- **Short answer.** Use `authn.currentUser()` to check whether the user has a WebID rather than reading `authSession.info.webId` directly, except during operations on the `authSession` itself; use `await authn.checkUser()` to activate a session after login. `currentUser()` answers "should this user have access", while `checkUser` and `session.info.webId` answer "is this user logged in" [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]. The document writes this as `solid-ui.authn.currentUser()` (2022-08-23); the mashlib README places `currentUser` in solid-logic [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md; raw/docs/mashlib/README.md]. Both are recorded; the doc was not updated for the move (inference from dates).
- **`window.SolidAppContext`.** An app (a deployment of `mashlib/dist/browse.html`) can declare `noAuth` (a site URL) and a `webId`, meaning "do not try to log in for pages on this private site, treat me as logged in as this WebID". Intended for apps such as [Data-Kitchen](../concepts/data-kitchen.md) that serve local files or proxy cloud storage [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md].
- **When `noAuth` applies.** If the hostname of `location.href` is the `noAuth` site and the `uri` parameter is also on that site; viewing a page on any other site from the private site still requires an authentication check. A spoofed context at worst makes the UI claim the user is logged in; a request needing Solid authentication then gets `401 Unauthorized` [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md].

## Conflicts and gaps

- The 2021 upgrade document puts authentication in solid-ui and then solid-logic (Feb 2022); the private-resources document of 2022-08-23 still says `solid-ui.authn`. Different dates, same topic; not reconciled.
- Current status of redirect and iFrame limits after 2023 is not documented.

## Related

[authentication](../concepts/authentication.md), [fetcher](../concepts/fetcher.md), [solid-logic](../concepts/solid-logic.md), [mashlib](../concepts/mashlib.md), [repositories](repositories.md), [WebID](../concepts/webid.md).
