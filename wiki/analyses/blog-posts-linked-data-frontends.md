---
type: analysis
title: Blog posts on Linked Data frontends and forms
description: What the 2021 public-data post (three versions), the four 2022 posts and the 2026 Solid Symposium SolidOS talk argue, and what each says about SolidOS or forms.
sources:
  - resource: ../../raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html
  - resource: ../../raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html
  - resource: ../../raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html
  - resource: ../../raw/blog/2022/modeling-social-benefit-of-organizations_index.html
  - resource: ../../raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html
  - resource: ../../raw/blog/2022/RDF-forms-for-Solid_index.html
  - resource: ../../raw/blog/2022/Google-Forms-but-the-Solid-way.html
  - resource: ../../raw/blog/2026/SoSy26London_SolidOSSoSy26.html
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "not documented by the sources"
  period: 2021-04/2026-06
  interface: mixed
---

# Blog posts on Linked Data frontends and forms

These posts are blog-level material (low authority for "how does it work now", section 4 of the repository rules). None states which interface it describes (`interface: not stated` in every header) [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]. Reference dates follow the year in the folder of each URL (2021, 2022, 2026); finer dates come from the page header or the body and are marked.

## 2021: "Building Solid Apps which use Public Data" (three versions)

### What the post argues

- A user's world mixes public, shared and private data, so Solid apps should link a user's Pod data to public data (the "Data Spectrum"); the opening example is a movie-tracking app that ties a Pod database to IMDB URIs [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html].
- The worked case is a public CV or resume on a Solid profile: organizations and occupations are picked from public sources (DBpedia, Wikidata, the EU ESCO occupation list) and linked from the Pod, which gives name lists, pictures and locations, and shows which friends share an organization [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html].
- Modelling choices: a Solid-specific `solid:InterestingOrganization` as a disjoint union of seven schema.org subclasses for the UI; the W3C `org:Membership` n-ary form for a CV entry (member, organization, role, start and end dates); an unordered set of entries, "readers in the end must win" [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html]. The post advises using a term from any vocabulary already in use rather than forcing one ontology [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html].

### What it says about SolidOS and forms

- Plan for SolidOS: make contacts management (the "Address Book") smarter about organizations, then add a resume form to the profile editor and a CV rendering on the profile [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html]. See [ContactsPane](../concepts/contacts-pane.md) and [ProfilePane](../concepts/profile-pane.md).
- Done at the time of writing: searching an organization by name in a contact, auto-completing from Wikidata, shown as "(2021-04-02) done"; the contact view separates what is stored in the contact from what comes from Wikidata (old interface naming "Address Book"; the sources do not say how this looks in the new interface) [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html].
- Forms use the UI ontology: a `ui:Multiple` form with `ui:Group`, `ui:DateField`, `ui:Choice` and `ui:SingleLineTextField` fields, and (from version 2) a `ui:AutocompleteField` fed by a `ui:DataSource` with either an API URI template (ESCO) or a SPARQL query template and endpoint (Wikidata) [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html]. See [RDFForms](../concepts/rdf-forms.md) and [SolidUI](../concepts/solid-ui.md).
- Public data cannot just be fetched with HTTP GET; the post proposes SPARQL `CONSTRUCT` templates to look up a public URI and convert it to common vocabularies [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html].

### How the three versions differ

All three have the same title, the same byline and the same body "Modified 2021-04-26" and "Draft" status, although their HTTP last-modified headers differ (v1 2021-04-26, v2 2021-05-12, v3 2021-05-16) [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html] [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html] [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]. The header dates give the order; the body date was not updated.

| Aspect | v1 (header 2021-04-26) | v2 (header 2021-05-12) | v3 (header 2021-05-16) |
|---|---|---|---|
| Length of text | shortest (about 117 lines when converted) | about 249 lines | about 364 lines |
| Autocomplete | only announced ("Let's add to the form an AutoComplete form which uses the ESCO list") | ESCO and Wikidata autocomplete sections added, with data source definitions | same, plus a per-class Corporation field |
| Public-data lookup | not covered | "Replacing the GET" with SPARQL `CONSTRUCT` | same, with a concluding summary |
| Profile editor | planned | planned (still lists "Changes to profile page and profile editor" as to do) | shown: "Edit my profile" forms, a current, past and hoped-for role, and a CV card on the profile, "added to a hand-coded view of the profile data done using React" |
| To-do lists | "Yet to be written up" and "Yet to be done" lists | both lists kept | replaced by a "Notes" section and "Things we thought about but have not done" (organization pane, "Add to my CV" button, rdflib.js SPARQL configuration) |
| Added in v3 | | | the point that IMDB's shared URIs let users coordinate, a LinkedIn sync wish, YAGO 4 as a future source, tidied wording |

Sources for the table: [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html] [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html] [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]. The v3 text is the most complete; v1 and v2 are earlier drafts of it. The Contacts-side claims are identical across the three.

## 2022: four posts

### "Modeling the Social Benefit of Organizations" (creation date 2022-01-23, header 2022-01-26)

- Argues that organizations should be modelled by the social issues they address, not only by type (NGO, enterprise): it proposes an `Issue` class and predicates `impacts`, `coreIssue`, `coreActionOrProduct` and `corePolicy`, with the UNESCO Thesaurus (SKOS, with a SPARQL endpoint) as the issue vocabulary [src: raw/blog/2022/modeling-social-benefit-of-organizations_index.html].
- It builds on the 2021 public-data post (organization type and membership) and suggests drop-down pickers in organization profiles, similar to the workplace picker for individual profiles [src: raw/blog/2022/modeling-social-benefit-of-organizations_index.html].
- Nothing about SolidOS panes or forms beyond that UI suggestion; it is a proposal, with feedback invited.

### "How a Turtle file can describe your application frontend" (2022-07-20)

- Argues that a frontend can be written as an RDF resource ("a form") using the UI ontology, with the menu items filled by SPARQL (Comunica, or the engine packed in rdflib) and plain HTML and CSS around it [src: raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html].
- Mentions solid-ui as "part of what most of the community knows as mashlib", and a prototype library, solid-ui-components, built on solid-ui that adds elements such as accordions and loading of RDF resources [src: raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html]. See [SolidUI](../concepts/solid-ui.md) and [Mashlib](../concepts/mashlib.md).
- The demo is a one-page HTML app on the author's Pod at solidcommunity.net; the data and form can be on any Pod, and the app uses no ACL or ACP process "for now" [src: raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html].
- This post is the first of a series; the next is "RDF forms for Solid".

### "RDF forms for Solid" (header 2022-07-22, body modified 2022-07-20, status Draft)

- Continues the series for editing data: forms as CRUD interfaces on a Pod. The solid-ui forms library interprets the UI ontology and creates HTML; it is called "a prototype" that already drives part of the solidcommunity.net frontend, for example the profile editing form [src: raw/blog/2022/RDF-forms-for-Solid_index.html]. See [RDFForms](../concepts/rdf-forms.md).
- Properties stated: no coding needed beyond a form resource and basic HTML and CSS; an existing JS library can be imported into the page; by design there is no "Save" button, data is autosaved after each edit; forms can edit things (skos:concepts, NamedNodes), for example a multi-select with autocomplete [src: raw/blog/2022/RDF-forms-for-Solid_index.html].
- Lists alternatives (rdf-form, a Svelte form viewer, SHACL and ShEx based tools) and asks what is missing, since "there is not one way that seems to spearhead" [src: raw/blog/2022/RDF-forms-for-Solid_index.html].
- Its two header dates differ by two days (2022-07-20 in the body, 2022-07-22 in the HTTP header); both are 2022 as the folder says.

### "Google Forms but the Solid way" (2022-09-11, status Published)

- Describes a form generator app built during a summer job at a university research lab on a SolidLab challenge: drag and drop form builder whose output is an RDF form definition, to be rendered by a separate form renderer [src: raw/blog/2022/Google-Forms-but-the-Solid-way.html].
- It supports three vocabularies: Solid-UI forms, SHACL and RDF-Form, so users need not be tied to one; SHACL gives min and max counts but no textarea field [src: raw/blog/2022/Google-Forms-but-the-Solid-way.html].
- Storage: forms are saved to a Pod container (default `private/tests/forms/`, a UUID file name, `.ttl`), existing forms can be loaded from a URL, and field bindings are expanded with the prefix.cc API [src: raw/blog/2022/Google-Forms-but-the-Solid-way.html]. See [Container](../concepts/container.md).
- A third-party app; it is not part of SolidOS, and the post says nothing about SolidOS panes beyond using the Solid-UI forms vocabulary.

## 2026: Solid Symposium talk page "SolidOS: Latest Advancements and Next Steps"

- URL year 2026; slides dated 2026-05-01, HTTP header 2026-06-01 [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html].
- It argues that SolidOS should be usable by everyone, not only people who know Linked Data, and reports grant milestones, accessibility aims, a shared design system and "5 levels an OS supports you at" [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. The full summary is on [Project vision](project-vision.md).
- On forms: the page does not mention forms or the UI ontology; it names a design system and web components instead (see [DesignSystem](../concepts/design-system.md) and [WebComponents](../concepts/web-components.md)).

## What the posts share

- The 2022 series and the 2021 post all rest on the same idea: describe the interface in RDF with the UI ontology, interpreted by the solid-ui forms code [src: raw/blog/2022/RDF-forms-for-Solid_index.html] [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html]. The 2026 talk talks of the design system and panes instead [src: raw/blog/2026/SoSy26London_SolidOSSoSy26.html]. Whether the RDF-forms approach is still the direction is not documented in these sources; see [Forms and visual language](forms-and-visual-language.md).

## Related

- [Project vision](project-vision.md), [NLnet grant milestones](nlnet-grant-milestones.md)
- [RDFForms](../concepts/rdf-forms.md), [SolidUI](../concepts/solid-ui.md), [ContactsPane](../concepts/contacts-pane.md), [ProfilePane](../concepts/profile-pane.md), [Mashlib](../concepts/mashlib.md)
