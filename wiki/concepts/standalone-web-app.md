---
type: concept
title: Stand-alone web app
description: SolidOS as a stand-alone web app (static/browse.html) that is not tied to one Solid server's frontend.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/docs/mashlib/README.md
  - resource: ../../raw/docs/solid-panes/docs/navigation-design.md
  - resource: ../../raw/releases/mashlib.md
  - resource: ../../raw/meetings/2021_12_22.md
  - resource: ../../raw/meetings/2026_02_11.md
  - resource: ../../raw/meetings/2026_06_03.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#StandaloneWebApp
---

# Stand-alone web app

The stand-alone web app is SolidOS served from the mashlib build as `browse.html`, independent of any one Solid server's frontend [src: raw/docs/mashlib/README.md].

## Names

The sources call it "SolidOS Databrowser Webapp" or "SolidOS WebApp" [src: raw/docs/solidos/README.md] and "stand-alone web app" [src: raw/docs/solidos/README.md]. The files are named `static/browse.html` (source) and `dist/browse.html` (built). A 2021 meeting says the dist page is "called officially SolidOS Databrowser Webapp" (2021-12-22) [src: raw/meetings/2021_12_22.md]. The exact label "Standalone web app" does not appear in the sources.

## What the sources say

- `static/browse.html` is compiled one to one into mashlib's `dist` folder and makes mashlib available stand-alone. It is described as a good example of Solid WebID authentication and of using mashlib functions and variables [src: raw/docs/mashlib/README.md].
- A deployment to try is at `https://solidos.github.io/mashlib/dist/browse.html`; `npm run start` runs it locally [src: raw/docs/mashlib/README.md] [src: raw/docs/solidos/README.md].
- It is a separate build from the Databrowser Frontend, which is compiled from `src/databrowser.html` and shown for each WebID on solidcommunity.net [src: raw/docs/mashlib/README.md].
- Standalone shells such as `browse.html` can pass `preserveUrl: true` to `GotoSubject` when they keep their own document URL and carry the subject in query parameters (new interface, solid-panes navigation design, 2026-11-15) [src: raw/docs/solid-panes/docs/navigation-design.md].
- mashlib 3.0.0 lists "Fix auth in browse.html and browse-test.html"; 3.1.0 lists "add mobile styles to browse.html" [src: raw/releases/mashlib.md]. The 2026-11 layout blog says browse.html was made to use the new layout (new interface, 2026-11) [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## History

- 2021-12-22: team discussion identifies the dist `browse.html` as the Databrowser Webapp [src: raw/meetings/2021_12_22.md].
- 2026-02-11: publishing the databrowser on GitHub Pages had a problem and was reverted to `https://solidos.github.io/mashlib/dist/browse.html` [src: raw/meetings/2026_02_11.md].
- 2026-06-03: `browse.html` was reported broken on solidcommunity.net for one OIDC client, with an urgent fix planned [src: raw/meetings/2026_06_03.md].
- 2026-11-18: `browse.html` began to accept dynamic panes through a query string, tested locally [src: raw/meetings/2026_11_18.md].

## Related

[SolidOS](solidos.md), [Mashlib](mashlib.md), [Solid Desktop App](solid-desktop-app.md), [Dynamic panes](dynamic-panes.md)
