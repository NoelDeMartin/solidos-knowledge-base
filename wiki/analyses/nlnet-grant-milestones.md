---
type: analysis
title: NLnet grant milestones
description: Milestone-by-milestone summary of the NLnet grant work on SolidOS as reported in the team's 2025 and 2026 milestone blog posts, with the grant's end date and follow-up status as the meeting notes state them.
sources:
  - resource: ../../raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html
    id: milestone-1a
  - resource: ../../raw/blog/2025/Milestone1b.html
    id: milestone-1b
  - resource: ../../raw/blog/2026/NLnetGrantMilestone1c.html
    id: milestone-1c
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2d-.html
    id: milestone-2d
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2eAnd2j.html
    id: milestone-2e-2j
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone2k.html
    id: milestone-2k
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html
    id: milestone-3m-3p
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html
    id: milestone-3n-3o
  - resource: ../../raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html
    id: layout-file-explorer
  - resource: ../../raw/meetings/2026_11_04.md
  - resource: ../../raw/meetings/2026_12_16.md
  - resource: ../../raw/meetings/2026_09_23.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "mashlib 1.11.1 to 3.0.0 (as named in the milestone posts)"
  period: 2025-09/2026-12
  interface: mixed
---

# NLnet grant milestones

This page summarises the milestone reports the SolidOS team published for the [NLnet grant](../concepts/nlnet-grant.md). The posts are blog posts on the team's public pod; their headers say `interface: not stated`, so interface scope is given per claim where the post says it, otherwise "not documented". Each post is dated by the year in its URL folder (2025 or 2026, section 11.1 of AGENTS.md); the month comes from the post body and does not contradict the folder year.

## Milestone table

| Milestone id (as written) | Title in the post | URL folder year | Month named in post | Latest releases named in post |
|---|---|---|---|---|
| 1.a | SolidOS Backend Update | 2025 | September 2025 | mashlib 1.11.1 [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html] |
| 1.b | SolidOS Modernize Code | 2025 | November 2025 | mashlib 2.0.0 [src: raw/blog/2025/Milestone1b.html] |
| 1.c | Consolidate RDF Forms | 2026 | June 2026 | none named [src: raw/blog/2026/NLnetGrantMilestone1c.html] |
| 2.d | Gather requirements, feasibility of technical solution, implementation in profile pane | 2026 | January 2026 | mashlib 2.1.0 (fix 2.1.2), profile-pane 3.0.0 [src: raw/blog/2026/NlnetGrantMilestone2d-.html] |
| 2.e and 2.j | Refactor profile editor and address book | 2026 | March 2026 | mashlib 2.1.5, profile-pane 3.1.4, contacts-pane 3.0.3, solid-ui 3.0.6 [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html] |
| 2.k | Refactor profile pane and profile editor | 2026 | May 2026 | mashlib 2.2.0 then 2.2.1, solid-panes 4.4.0 then 4.4.1 [src: raw/blog/2026/NLnet-Grant-Milestone2k.html] |
| 3.m and 3.p | Design System Components and Storybook | 2026 | July 2026 | solid-ui prerelease only, no stable version [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html] |
| 3.n and 3.o | Use Solid-UI components in other panes; theme system hosting | 2026 | October 2026 | mashlib 3.0.0, solid-ui 5.0.0 and 5.0.1, solid-panes 5.0.0, profile-pane 4.0.0, folder-pane 4.0.0, source-pane 4.0.0 [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html] |
| (no id given) | Mashlib layout and File Explorer | 2026 | November 2026 | "The new release link will be added here" [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html] |

Note on 2.d: the post body says January 2026 while the file's `last_modified` header is 18 May 2026; the folder year (2026) agrees with both [src: raw/blog/2026/NlnetGrantMilestone2d-.html]. The date of publication is therefore not stated more precisely than the year.

## Milestone 1.a (2025): backend update

- Official start of the NLnet grant work is given as September 2025; development began in August [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].
- Delivered: Node 18 to Node 20 across about 13 active repositories and CI/CD actions (issue #219); all dependencies updated and vulnerabilities fixed (issue #221); `@inrupt/solid-client-authn-browser` in solid-logic upgraded from 1.17 to 3.1.0 (issue #223) [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html]. See [Authentication library](../concepts/authentication-library.md) and [solid-logic](../concepts/solid-logic.md).
- Release: [Mashlib](../concepts/mashlib.md) 1.11.1, pulling in new releases of 12 underlying repositories [src: raw/blog/2025/NLnet-Grant-milestone-1a_Milestone1a.html].

## Milestone 1.b (2025): modernize code

- Tracked in a single issue, #224 [src: raw/blog/2025/Milestone1b.html].
- Decision: rdflib, solid-logic and solid-ui are no longer bundled inside Mashlib; developers import them explicitly. Mashlib bundle size fell from 5.67 MiB to 4.33 MiB [src: raw/blog/2025/Milestone1b.html].
- Delivered: repositories build to `dist` instead of `lib`; solid-logic and solid-ui are ESM-first and still ship UMD bundles; Babel, ESLint, TypeScript and Webpack configurations unified across the 13 repositories; Node 18 dropped; rdflib, solid-logic and solid-ui moved to peerDependencies; unified GitHub Actions publishing; small fixes in activitystreams-pane, contacts-pane, folder-pane and meeting-pane [src: raw/blog/2025/Milestone1b.html].
- Ideas for the future named in the post: shared org-level config packages, streamlined builds, automated Mashlib release orchestration [src: raw/blog/2025/Milestone1b.html]. See [Release orchestrator](../concepts/release-orchestrator.md).
- Release: Mashlib 2.0.0, a major version bump across the 12 underlying repositories [src: raw/blog/2025/Milestone1b.html].

## Milestone 1.c (2026): consolidate RDF forms

- Initial state: RDF Forms code lives in solid-ui and is used by all panes that use RDF Forms; the team had discussed separating it into its own repository since 2022 [src: raw/blog/2026/NLnetGrantMilestone1c.html]. See [RDF forms](../concepts/rdf-forms.md) and [solid-ui](../concepts/solid-ui.md).
- Changes along the way: RDF forms were removed from profile-pane to accommodate the new design faster, with a possible return long term; usage in contacts-pane was consolidated [src: raw/blog/2026/NLnetGrantMilestone1c.html].
- Decision: after prototypes, discussions and the May 2026 Solid Symposium exchanges (with PodOS and with an existing Web Components effort), the team decided to leave RDF forms in solid-ui and re-architect them as RDF-driven Solid [Web Components](../concepts/web-components.md) rather than extract them to their own repository [src: raw/blog/2026/NLnetGrantMilestone1c.html].
- solid-ui is to contain three kinds of components: HTML Web Components with SolidOS theming and accessibility; HTML Web Components with dedicated Solid behaviour such as login; RDF-driven Solid Web Components [src: raw/blog/2026/NLnetGrantMilestone1c.html].
- Open at the time of the post: prototyping of the RDF-driven components was ongoing; the post says their completion is part of "Milestone 3.p" [src: raw/blog/2026/NLnetGrantMilestone1c.html]. The 3.m/3.p post defines 3.p as the Storybook-like components library and does not mention RDF-driven components (see Conflicts below) [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].

## Milestone 2.d (2026): requirements, CSS and accessibility in profile pane

- Tracked in issue #225 [src: raw/blog/2026/NlnetGrantMilestone2d-.html].
- Requirements gathered: longevity (W3C standards), accessibility (WCAG 2.2 compliant, a grant requirement), reusability, developer adoption in frameworks such as React, Vue and Svelte [src: raw/blog/2026/NlnetGrantMilestone2d-.html].
- Prototypes rejected: CSS modules in profile-pane (the whole build would need ESM across repos) and Shadow DOM (too much overhead per pane) [src: raw/blog/2026/NlnetGrantMilestone2d-.html].
- Decision: panes consolidate CSS in dedicated style files imported from JavaScript or TypeScript; a SolidOS theme for now resides in the mashlib repository; solid-ui may later use Web Components for non-native elements; a dedicated theme repository is listed as a future idea [src: raw/blog/2026/NlnetGrantMilestone2d-.html].
- Delivered: the profile dashboard is stated to be WCAG 2.1 fully compliant; axe library tests added; rdflib on 2.3.5 [src: raw/blog/2026/NlnetGrantMilestone2d-.html]. See [Profile pane](../concepts/profile-pane.md).
- Releases: Mashlib 2.1.0 (bug fix 2.1.2), profile-pane 3.0.0 [src: raw/blog/2026/NlnetGrantMilestone2d-.html].

## Milestones 2.e and 2.j (2026): profile editor and address book

- Tracked in issues #233 (profile editor), #234 and #235 (contacts-pane) [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html]. Released together because the profile editor in profile-pane uses contacts-pane for basic profile information [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- Delivered: local RDF forms cleaned (profileForm.ttl split into resumeForm.ttl and otherPreferencesForm.ttl; forms.ttl and organizationForm.ttl consolidated into individualAndOrganizationForm.ttl); inline CSS moved to dedicated files; the address book got a new look using the SolidOS theme; the post calls both designs preliminary [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html]. See [Contacts pane](../concepts/contacts-pane.md).
- Functionality changes: Turtle files of type `vcard:Group` now display as regular Turtle; a new address book cannot be created from inside an existing type index; nickname and pronouns now part of contacts-pane and still editable in profile-pane [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- Decision recorded: RDF form CSS is fixed locally for now and "must be moved to solid-ui" later [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- The post reports use of generative AI tools for specific tasks and says only the pop-up code in contacts-pane is 100% generated [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].
- Releases: Mashlib 2.1.5, profile-pane 3.1.4, contacts-pane 3.0.3, solid-ui 3.0.6 [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].

## Milestone 2.k (2026): profile pane and profile editor

- Delivered in two phases, the first for the Solid Symposium: restructured profile pane following the designer's mock-ups, editing for authenticated users, mobile improvements using media queries, container queries and `data-layout='mobile'` [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].
- Decision: profile editing temporarily moved away from the RDF Forms workflow because adapting RDF Forms to the new interface was not feasible in the milestone; to be revisited [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].
- Also done: initial visual refresh of the social pane (more complete designs exist, implementation future work), friendlier 401/403 messaging, several form bug fixes [src: raw/blog/2026/NLnet-Grant-Milestone2k.html]. See [Social pane](../concepts/social-pane.md).
- Open data decisions named: how to model and store education, header contact data, job title, language proficiency, non-ESCO skills and address types [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].
- Releases: mashlib 2.2.0 and 2.2.1, solid-panes 4.4.0 and 4.4.1, profile-pane 3.2.1 and 3.2.2, solid-ui 3.1.0 and 3.1.1, folder-pane 3.1.0, source-pane 3.1.0 [src: raw/blog/2026/NLnet-Grant-Milestone2k.html].

## Milestones 3.m and 3.p (2026): design system and Storybook

- Goals: accessibility of solid-ui components; update the Storybook-like reusable components library [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].
- Decision: migrate to Web Components built with Lit, inspired by Web Awesome (incorporated as a dependency); solid-ui becomes a Web Component library that can be used outside the SolidOS stack [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html]. See [Design system](../concepts/design-system.md).
- Delivered: all fundamental building blocks; updated Storybook (Combobox, Account, Dialogs); solid-ui and other repositories migrated from Webpack to Vite; the `solidos-toolkit` package with shared Vite configs and a reusable pane dev sandbox plugin; first panes started migrating (header in solid-panes, Add Contact modal in contacts-pane) [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html]. See [Toolkit](../concepts/toolkit.md).
- Not stable: only a prerelease of solid-ui was available at the time, with no stability guarantees [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html].

## Milestones 3.n and 3.o (2026): components in panes, theme hosting

- Delivered for 3.n: new header web component with login and buttons, a menu component, combo boxes in profile pane, dialogs in profile and login, a photo capture web component. The post says the refactoring will take long overall but is complete from the grant's perspective [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Decision for 3.o: the idea of a separate repository for style variables was dropped in favour of theming inside the web components (CSS variables living in solid-ui, remaining ones moving stepwise from mashlib); icons via unplugin-icons with Lucide Icons; old widgets kept for backward compatibility and to be deprecated slowly [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Project plan change: the NLnet project plan was restructured and the meeting, issue, chat and address book panes were dropped from the project scope to concentrate on the file explorer [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Not part of the NLnet grant, per the post: switching the Inrupt authentication library to a new one (Mashlib v2.3.3), improving profile design and code, moving to a staging development process, orchestrating CI and CD [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. See [Staging branch workflow](../concepts/staging-branch-workflow.md) and [CI](../concepts/ci.md).
- Releases: mashlib 3.0.0, solid-ui 5.0.0 and 5.0.1, solid-panes 5.0.0, profile-pane, folder-pane and source-pane 4.0.0 [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].

## Mashlib layout and file explorer (November 2026)

- The post says it concludes the final Mashlib layout "at least for the grant work"; the collapsible left-side menu no longer exists; the login dialog was improved [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. See [Navigation](../concepts/navigation.md).
- Layout decision: resources are shown in a dedicated viewing area on the right-hand side instead of inline [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. See [File explorer](../concepts/file-explorer.md).
- Progress per pane, as reported: folder pane (new layout, file explorer header, three-dot menu, mobile, open in new tab; icons, delete, make public/private, search and drag and drop still in progress); source pane (new layout, code editor with syntax highlighting; JSON not working yet); sharing dialog (reworked from a pane into a standalone dialog; advanced access-control design still open); human readable pane (formats listed: Dokieli, HTML, plain text, PDF, MP4, Markdown, JSON, Word; several still in progress); RDFXML and N3 panes (view-only code editor); pad, schedule and form panes: "nothing has been done so far"; image pane adjusted for new layout and mobile; accessibility pass over all panes still to do [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. See [Source pane](../concepts/source-pane.md), [Human readable pane](../concepts/human-readable-pane.md), [Image pane](../concepts/image-pane.md), [Manage access](../concepts/manage-access.md).
- Reusable components and APIs created: code editor (CodeMirror), access control dialog, error state widget; solid-logic extended with a PeopleSearch directory, a consolidated Resource Logic API and a consolidated ACL Logic API built on Dokieli's Web Access Control API where possible [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html]. See [solid-logic](../concepts/solid-logic.md).
- Not part of the grant per the post: the updated address book design using the new solid-ui web components [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Status: the redesign is stated as "not yet complete"; the release link was a placeholder ("will be added here") [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].

## What the grant does not cover

- Dropped from the grant scope: meeting, issue, chat and address book panes [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html].
- Reported as not part of the grant: new authentication library switch, profile design and code improvements, staging process, CI and CD orchestration, and the new address book design [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html] [src: raw/blog/2026/NLnet-Grant---Mashlib-layout-and-File-Explorer.html].
- Meeting notes list "social pane, dashboard pane, preference pane designs" as "Not under grant" (meeting notes only) [src: raw/meetings/2026_11_04.md].

## Grant end date and follow-up grant

The milestone blog posts do not state the grant's end date or any follow-up grant; only meeting notes do (meeting notes only, so a maintainer should confirm against NLnet):

- 2026-11-04: "No rush anymore regarding the NLNet grant"; the report cannot begin without release or completion (meeting notes only) [src: raw/meetings/2026_11_04.md].
- 2026-12-16: the follow-up grant was not awarded, and the current grant runs through the end of March, so the team does not need to rush. The year is not written on that line; resolved against the meeting date (2026-12-16) it is March 2027 (inference) (meeting notes only) [src: raw/meetings/2026_12_16.md].
- 2026-09-23: the follow-up grant was described as depending on finishing more than half of the then-current project, with a review of funding proposals in early November (meeting notes only) [src: raw/meetings/2026_09_23.md].
- 2026-11-25: the grant was described as almost three months late with a 5 to 6 month extension and about a third of the grant money remaining; it was feared the end of the grant might not be achieved (meeting notes only) [src: raw/meetings/2026_11_25.md].

## Conflicts

- Milestone 3.p: the 1.c post says RDF-driven web components complete in "Milestone 3.p" [src: raw/blog/2026/NLnetGrantMilestone1c.html]; the 3.m/3.p post scopes 3.p as the Storybook-like library and does not mention them [src: raw/blog/2026/NLnet-Grant-Milestone-3m-and-3p.html]. The 3.n/3.o post lists "RDF forms refactoring" as an ongoing parallel track [src: raw/blog/2026/NLnet-Grant-Milestone-3n-and-3o.html]. Not reconciled here.
- Timing: the 2026-09-23 meeting says the follow-up grant was still possible; the 2026-12-16 meeting says it was not awarded. These are different dates, not a conflict in scope [src: raw/meetings/2026_09_23.md] [src: raw/meetings/2026_12_16.md].

## Related

[NLnet grant](../concepts/nlnet-grant.md), [RDF forms](../concepts/rdf-forms.md), [Design system](../concepts/design-system.md), [Web components](../concepts/web-components.md), [File explorer](../concepts/file-explorer.md), [Mashlib](../concepts/mashlib.md), [solid-ui](../concepts/solid-ui.md), [solid-panes](../concepts/solid-panes.md).
