---
type: concept
title: Community Solid Server
description: A Solid server whose strict N3 Patch handling led rdflib.js to prefer SPARQL update; meeting notes name the CSS versions in use but state no test matrix.
sources:
  - resource: ../../raw/docs/solidos/README.md
  - resource: ../../raw/meetings/2022_03_02.md
  - resource: ../../raw/meetings/2022_05_25.md
  - resource: ../../raw/meetings/2023_10_25.md
  - resource: ../../raw/meetings/2024_01_10.md
  - resource: ../../raw/meetings/2025_02_05.md
  - resource: ../../raw/meetings/2025_02_19.md
  - resource: ../../raw/meetings/2026_09_16.md
  - resource: ../../raw/meetings/2026_10_07.md
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_11_11.md
  - resource: ../../raw/meetings/2026_11_18.md
  - resource: ../../raw/meetings/2026_12_09.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#CSS
---

# Community Solid Server

Community Solid Server (CSS) is a [Solid server](solid-server.md) on which SolidOS can run. The stack README names it as an alternative to Node Solid Server [src: raw/docs/solidos/README.md].

## Names

"Community Solid Server", "CSS", "CommunitySolidServer" (repository name in the stack README) [src: raw/docs/solidos/README.md]. In the meetings "CSS" also means style sheets; only the server sense belongs here.

## What the sources say

- Patch format: in 2025-02 a mashlib release made SPARQL update take precedence over the Accept-Patch list "due to CSS implementing strict N3-Patch"; the notes say this was not discussed in detail [src: raw/meetings/2025_02_05.md]. In 2026-10 the same behaviour was explained as: CSS does not use N3 Patch, so rdflib was made to prefer SPARQL Update, which works in CSS [src: raw/meetings/2026_10_07.md]. See Conflicts.
- Versions seen in use: CSS 7.0.3 for chat testing (2024-01-10) [src: raw/meetings/2024_01_10.md]; CSS 7.1.6 on a team-run server (2025-02-19) [src: raw/meetings/2025_02_19.md]; CSS 7.3.0 on Solid Community Net (2026-11-18) [src: raw/meetings/2026_11_18.md]; CSS 7.3.1 in Pivot (2026-12-09) [src: raw/meetings/2026_12_09.md].
- Gaps found early: in 2022 a contributor noted CSS did not implement trusted apps, a problem for SolidOS [src: raw/meetings/2022_03_02.md], and a maintainer doubted CSS was ready to host migrated pods [src: raw/meetings/2022_05_25.md].
- Maintainers reported (2023-10-25) that the CSS config format changes every release and that the codebase is harder to follow than NSS [src: raw/meetings/2023_10_25.md].
- CSS work done for SolidOS: a component protecting the WebID profile triple that links to the OIDC issuer (2026-09-16) [src: raw/meetings/2026_09_16.md]; a WebID recovery page in a new CSS version (2026-11-04) [src: raw/meetings/2026_11_04.md]. See [WebID](webid.md).
- The team runs a fork of CSS for solidcommunity.net; work moved into the fork increasingly diverges from upstream (2026-11-11) [src: raw/meetings/2026_11_11.md].

## History

- 2022-03-02: CSS versions 2 and 3 compared; trusted apps not implemented [src: raw/meetings/2022_03_02.md].
- 2022-05-25: discussion whether to move solidcommunity.net to CSS [src: raw/meetings/2022_05_25.md].
- 2025-02-05: mashlib 1.10.3 prefers SPARQL update over N3 Patch for CSS [src: raw/meetings/2025_02_05.md].
- 2026-10-07: a pull request making LWS compatible with Solid was made in CSS [src: raw/meetings/2026_10_07.md].
- 2026-11-18: CSS 7.3.0 put on Solid Community Net, WebID recovery expected to work [src: raw/meetings/2026_11_18.md].
- 2026-12-09: new Pivot bundles CSS 7.3.1 [src: raw/meetings/2026_12_09.md].

## Conflicts

- Patch handling. 2025-02-05: CSS implements "strict N3-Patch" [src: raw/meetings/2025_02_05.md]. 2026-10-07: N3 Patch "is not implemented in CSS" and CSS is not using N3 Patch [src: raw/meetings/2026_10_07.md]. The sources do not reconcile these; both end with rdflib preferring SPARQL Update.

## Related

[Solid server](solid-server.md), [Pivot](pivot.md), [Node Solid Server](nss.md), [Linked Web Storage](lws.md), [WebID](webid.md), [Mashlib](mashlib.md).
