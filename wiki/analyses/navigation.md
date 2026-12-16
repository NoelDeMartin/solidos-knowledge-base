# Navigation in solid-panes

## Question

What decides what the databrowser page shows (pane, navbar, profile heading, file explorer header) when the user opens a URL, uses the navbar or the account menu, or reloads?

## Answer

Scope: `solid-panes/docs/navigation-design.md` (last changed 2026-11-15) and `solid-panes/README.md` (2026-10-25). The design document says it describes navigation "as implemented"; the source does not say whether this is the "new" or "old" interface, so interface is recorded here as mixed. The terms *navbar*, *account menu* and *profile heading* are used by these sources; how they correspond to the legacy guide's header menu and "Your storage" item is not documented. [src: raw/docs/solid-panes/docs/navigation-design.md]

### What decides what is shown

The page URL, the pane that was last opened (and whether the account menu or the navbar opened it), who is logged in, and whose pod the URL is in. The rules that combine them are pure functions, so the heading, navbar, outline and file explorer header apply the same decision. Every way of changing the display ends in `GotoSubject`, which is also the only place that writes the history entry. [src: raw/docs/solid-panes/docs/navigation-design.md]

### Rules

- **URL and history:** the account menu and the navbar never change the page URL; a history entry records the displayed pane (`paneName`, `paneUri`) and whether the account menu opened it (`viaAccountMenu`). [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Reload, Enter and back/forward show what the URL is:** a WebID (ending in `#me`) shows the profile pane with Profile selected in the navbar; any other URL, including the profile document itself, shows the resource or container as it is. Handling Enter without a reload needs the Navigation API; otherwise Enter reloads. [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md]
- **Storage is an explicit view:** it is not a resource's default pane; its pane item renders the storage root so the storage header, sidebar and listing stay visible, and selecting resources inside Storage replaces only its content area. Choosing Storage in the navbar replaces a container or resource view with the whole storage, opening the container or resource from the URL inside it. [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md]
- **Direct resource URLs:** with no explicitly requested pane, a container that contains `index.ttl` resolves to `index.ttl#this` before its pane is selected (see [Pane selection](../concepts/pane-selection.md)). [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Navbar:** hidden for the logged-in viewer's own profile and for URLs inside any of their storages, and hidden by the account menu; shown for other URLs, including when logged out. Profile and Friends are only offered when the pod owner is known. [src: raw/docs/solid-panes/docs/navigation-design.md]
- **Profile heading:** full on the profile pane, compact on friends and other panes; on other panes it shows the pod owner unless the owner is the viewer, the view came from the account menu, or the owner is unknown. Owner editing is exclusive to the profile pane. Logged-in visitors on someone else's profile see "Add as friend", which saves a `foaf:knows` link in the viewer's profile. [src: raw/docs/solid-panes/docs/navigation-design.md] [src: raw/docs/solid-panes/README.md]
- **File explorer header:** never shown for profile, friends, preferences or dashboard panes, never over the folder pane, never for root resources or WebIDs; for account-menu views and panes with their own subject it is shown only when the URL is inside the viewer's own pod. See [File explorer](../concepts/file-explorer.md). [src: raw/docs/solid-panes/docs/navigation-design.md]

### Modules

The design document maps each concern to a module under `solid-panes`: `navigation/state.ts` (history entry), `navigation/chrome.ts` (heading, navbar and explorer-header rules), `navigation/podContext.ts` (whose pod, cached), `navigation/controller.ts` (the single `navigation.show(intent)` entry point; latest intent wins), `navigation/events.ts` (the `solid-panes:navigated` event for callers that bypass the controller such as solid-ui and mashlib), `navigation/browserEvents.ts` (Enter, back and forward). mashlib pins `solid-panes` to an exact version, and its `window.onpopstate` returns early when solid-panes' `isHandlingBrowserNavigation()` is true. [src: raw/docs/solid-panes/docs/navigation-design.md]

### Known limits (as documented)

- Pod discovery is heuristic: the owner comes from `loadProfileFromURI`, which assumes `profile/card#me` at the origin or under the first path segment; pods without a `pim:Storage` triple in the profile cannot be recognised as the viewer's pod, so the file explorer header stays hidden there. [src: raw/docs/solid-panes/docs/navigation-design.md]
- Browsers without the Navigation API (Safari and iOS 16.4 to 26.1, Firefox 114 to 146 and others) fall back to `popstate` for back and forward, and Enter on the current URL is not handled. [src: raw/docs/solid-panes/docs/navigation-design.md]
- Not covered by automated tests: a real browser, the Navigation API itself and mashlib's own tests; a stale `solid-panes/dist` looks like a bug in mashlib. [src: raw/docs/solid-panes/docs/navigation-design.md]

## Evidence

- `raw/docs/solid-panes/docs/navigation-design.md`
- `raw/docs/solid-panes/README.md`
