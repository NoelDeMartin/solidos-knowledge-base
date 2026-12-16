# Authentication and fetching

## Question

How do SolidOS apps log in, treat private resources, and customise how data is fetched?

## Answer

Scope: `solidos` developer docs (fetcher 2022-04-14, private resources 2022-08-23, auth upgrade 2023-01-24) and the mashlib README. Interface: not applicable (developer topic). The docs describe the code at those dates; whether details such as `UI.authn` aliases still hold in current packages is not documented, and the mashlib README (2026) lists which of them no longer work. [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md] [src: raw/docs/mashlib/README.md]

### Authentication

- In September 2021 SolidOS replaced the deprecated `solid-auth-client` library in a major refactoring; the document is titled as the upgrade "to use DPoP" and refers to Solid-OIDC knowledge-transfer videos, and its own text names the replacement library unclearly. The code first lived in solid-ui; in February 2022 it was refactored into solid-logic. [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]
- A login example uses `UI.login.loginStatusBox`, then `authSession.handleIncomingRedirect()` and `authn.currentUser()`. [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]
- **Redirects:** logging in under one domain and being redirected to a different domain no longer works. **iFrames:** login and logout from an iFrame are no longer possible. **Logout** is a double action: leave the app and withdraw consent at the identity provider. [src: raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md]
- **mashlib API changes** (from solid-ui 2.4.16 / mashlib 1.7.18): `authn` moved to solid-logic; `logIn`, `logInLoadProfile` and `logInLoadPreferences` were renamed `ensureLoggedIn`, `ensureLoadedProfile` and `ensureLoadedPreferences`; the login pop-up is `UI.login.loginStatusBox`, and `UI.authn.loginStatusBox` no longer works from v1.8.0. Use `SolidLogic.authSession`, `SolidLogic.store` and `SolidLogic.authn.currentUser()` instead of the old `UI.*` / `panes.UI.*` paths. [src: raw/docs/mashlib/README.md]

### Private resources

- Use `authn.currentUser()` to ask whether the user should have access to a resource; use `authSession.info.webId` only during operations on the `authSession` itself; use `await authn.checkUser()` to activate a session after login. [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]
- An app (a deployment of `mashlib/dist/browse.html`) can mark itself as serving private resources that need no Solid authentication by setting `window.SolidAppContext = { noAuth, webId }`. Pages on that site are treated as always logged in; viewing a page on another site still requires authentication. Worst case of spoofing is a UI that wrongly shows the user as logged in, followed by `401 Unauthorized`. [src: raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md]

### Fetching

- An rdflib app can redefine the fetch method globally (`window.solidFetch` in a browser, `global.solidFetch` in Node) or per fetcher (`$rdf.fetcher(store, { fetch })`); an app using mashlib or panes can override `panes.UI.store.fetcher._fetch`. [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]
- The replacement must conform to the Solid REST protocol (content types on writes, `wac-allow` headers on responses), for example via the Solid Rest library; otherwise `fetcher.load` and `updateManager.update` fail. Redefining the fetch does not change the authentication process. [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]
- For public data the rdflib fetcher tries with credentials first and then without; forcing credentials to be omitted avoids CORS problems with servers that use a wildcard origin, and is used in solid-logic and the solid-ui autocomplete for Wikidata. [src: raw/docs/solidos/documentation/SolidOS_fetcher.md]

### Databrowser deployment

mashlib is deployed to a Solid server as a placeholder `databrowser.html` that loads `mashlib.js`, which re-requests the data with data-friendly content negotiation. The documented limitation is browser cross-domain restrictions on code loaded from one domain that uses data from another. See [mashlib](../concepts/mashlib.md). [src: raw/docs/mashlib/README.md]

## Evidence

- `raw/docs/solidos/documentation/auth-upgrade-to-use-DPoP.md`
- `raw/docs/solidos/documentation/Using_Private_Resources_In_SolidOS.md`
- `raw/docs/solidos/documentation/SolidOS_fetcher.md`
- `raw/docs/mashlib/README.md`
