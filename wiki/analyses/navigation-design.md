---
type: analysis
title: Navigation design in solid-panes
description: How the databrowser decides what the page shows, with the rules for the navbar, account menu, profile heading and file explorer header, and the documented limits.
sources:
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
    id: navigation-design
  - resource: ../../raw/docs/solid-panes/README.md
    id: solid-panes-readme
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "solid-panes at commit 18b5f99 (document) and d93f289 (README); mashlib version not documented"
  period: 2026-10/2026-11
  interface: mixed
---

# Navigation design in solid-panes

The design document says it describes how navigation works in `solid-panes` "as implemented": what decides what the page shows, where the logic lives, the rules and the known limits. Its commit is dated 2026-11-15 [src: raw/docs/solid-panes/docs/navigation-design.md]. The README is dated 2026-10-25 [src: raw/docs/solid-panes/README.md]. Both headers say `interface: mixed`; which parts belong to the new interface is not documented, so this page makes no claim about it. See [Navigation](../concepts/navigation.md), [Navbar](../concepts/navbar.md), [Account menu](../concepts/account-menu.md), [Profile heading](../concepts/profile-heading.md), [File explorer](../concepts/file-explorer.md).

## What decides what is shown

The page depends on the page URL, the pane last opened and whether the account menu or the navbar opened it, who is logged in, and whose Pod the URL is in. Each is read in one place and combined by pure functions, so the heading, navbar, outline and file explorer header apply the same decision [src: raw/docs/solid-panes/docs/navigation-design.md].

## Where the logic lives

The document maps each concern to a module: history state (`navigation/state.ts`), rules for heading, navbar and explorer header (`navigation/chrome.ts`), Pod context (`navigation/podContext.ts`), the controller (`navigation/controller.ts`), the `solid-panes:navigated` event, options, navbar visibility, browser events, and the main page files `header.ts` (account menu), `navbar.ts` and `profileHeading.ts` [src: raw/docs/solid-panes/docs/navigation-design.md]. Every way of changing the display ends in `GotoSubject`; most go through the navigation controller. Links and buttons in solid-ui and calls from mashlib call `GotoSubject` directly and reach the navbar and heading through the `navigated` event [src: raw/docs/solid-panes/docs/navigation-design.md]. See [solid-ui](../concepts/solid-ui.md) and [mashlib](../concepts/mashlib.md).

## Rules

- URL and history: the account menu and the navbar never change the page URL; a history entry records the displayed pane and whether the account menu opened it [src: raw/docs/solid-panes/docs/navigation-design.md].
- Reload, Enter and back/forward show what the URL is. A WebID (ending `#me`) shows the profile pane with Profile selected in the navbar; any other URL, including the profile document, shows the resource or container itself. Only `#me` URLs count as profile pages [src: raw/docs/solid-panes/docs/navigation-design.md].
- A pane with its own subject (profile, friends, a person's storage) is displayed for that subject, not for the URL. For a storage, the container or resource from the URL is opened inside it [src: raw/docs/solid-panes/docs/navigation-design.md].
- Storage is an explicit browser view and not a resource's default pane; its storage header, sidebar and listing stay visible even if the root has an index document [src: raw/docs/solid-panes/docs/navigation-design.md]. See [Storage menu item](../concepts/storage-menu-item.md).
- A container holding `index.ttl` resolves to `index.ttl#this` when no pane is requested; indexed subjects have no file-explorer header [src: raw/docs/solid-panes/docs/navigation-design.md].

### Navbar

Hidden for the logged-in viewer's own profile (WebID or its document), for URLs inside any of their storages, and when the account menu opened the view; shown for other URLs, including when logged out. It is built from the Pod the page is in; Profile and Friends are offered only when the Pod owner is known. On a container or resource URL nothing is selected; on a WebID, Profile is [src: raw/docs/solid-panes/docs/navigation-design.md].

### Account menu

It maps a choice to an intent in `header.ts`, hides the navbar, and does nothing when nobody is logged in [src: raw/docs/solid-panes/docs/navigation-design.md].

### Profile heading

Full on the profile pane, compact on friends and other panes. On other panes it shows the Pod owner unless the owner is the viewer, the view came from the account menu, or the owner is unknown [src: raw/docs/solid-panes/docs/navigation-design.md]. The README adds that the `solid-panes-profile-heading` component takes `profileData` and a boolean `compact`, that logged-in visitors on someone else's profile see an "Add as friend" action, and that avatar, padding and detail rows animate over 300 ms with reduced-motion users getting immediate changes [src: raw/docs/solid-panes/README.md].

### File explorer header

Never shown for profile, friends, preferences or dashboard panes, over the folder pane, or for root resources or WebIDs. For other account-menu views and panes with their own subject it shows only inside the viewer's own Pod [src: raw/docs/solid-panes/docs/navigation-design.md]. See [File explorer provider](../concepts/file-explorer-provider.md).

## Pod context

The Pod context (viewer, owner, storages, viewer's storages) is loaded once and cached in parts: owner per document, storages per Pod (origin and first path segment), viewer's storages per viewer. Failed lookups are not kept and at most 500 documents are remembered [src: raw/docs/solid-panes/docs/navigation-design.md]. See [Pod](../concepts/pod.md).

## Browser support

The controller relies on the Navigation API for Enter on the current URL and for telling back/forward apart from `#` links. The document lists support from Chrome 102, Firefox 147 and Safari 26.2 (source: MDN data, 2026-01-14), and names browsers inside the build targets that lack it, such as Safari and iOS 16.4 to 26.1 and Firefox 114 to 146. Without it, back/forward uses `popstate`, and Enter on the current URL is not handled [src: raw/docs/solid-panes/docs/navigation-design.md].

## Known limits (as listed by the document)

Back/forward render in the event itself; calls that bypass the controller are not recorded as intents; the heading does not watch the DOM; Pod discovery is heuristic (assumes `profile/card#me`); Pods without a `pim:Storage` triple in the profile cannot be recognised as the viewer's Pod; a real browser, the Navigation API and mashlib's own tests are not covered by automated tests; a stale `dist/` looks like a bug [src: raw/docs/solid-panes/docs/navigation-design.md].

## Tests and how panes are chosen

Unit tests live under `test/unit/navigation/`, `test/unit/mainPage/` and `test/unit/outline/`, run in jsdom with the network mocked [src: raw/docs/solid-panes/docs/navigation-design.md]. The README describes pane choice (each candidate pane is asked whether it renders the object; typically the most specific wins) [src: raw/docs/solid-panes/README.md]; see [Pane selection](../concepts/pane-selection.md) and [Pane](../concepts/pane.md).

## Related

[Navigation](../concepts/navigation.md), [solid-panes](../concepts/solid-panes.md), [Pane docs catalog](pane-docs-catalog.md), [Forms and visual language](forms-and-visual-language.md)
