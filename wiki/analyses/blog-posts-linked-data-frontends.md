# Blog posts on linked-data frontends (2021 and 2022)

## Question

What did the SolidOS project-pod blog posts of 2021 and 2022 say about public data, RDF-described frontends, RDF forms and modelling organizations?

## Answer

Scope: five posts retrieved 2026-12-16 from the project pod (`raw/blog/2021/`, `raw/blog/2022/`), written 2021-04 to 2022-09. Interface: not applicable (prototypes and design notes, not the databrowser user interface). The posts are individual authors' write-ups; several are marked "Draft" in their own footer and are not team decisions. Where the post says a thing is a prototype, the same applies here. [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html] [src: raw/blog/2022/RDF-forms-for-Solid_index.html]

### Building Solid apps which use public data (2021-04, three drafts)

- Three versions of the same post are kept (`01-Building-Solid-Apps-...`, `...-v2`, `...-V3`); V3 is the longest and carries a last-modified date of 2021-04-26 and "Document Status: Draft". The versions share the same argument; V3 is cited below. [src: raw/blog/2021/01-Building-Solid-Apps-which-use-Public-Data.html] [src: raw/blog/2021/Building-Solid-Apps-which-use-Public-Data-v2.html] [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]
- **Idea:** a user's world mixes public, shared and private data (the ODI "data spectrum"); tying a Solid profile's CV information (organizations, occupations, skills, languages) to public data sets (Wikidata, DBpedia, ESCO, later YAGO 4) saves typing, adds pictures and locations, and lets friends' shared organizations be discovered. [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]
- **Design choices recorded:** an "InterestingOrganization" class partitioned into a small set of schema.org subclasses so the user can pick a type first; occupations from ESCO (no SPARQL endpoint, URI-template search) and organizations from Wikidata (SPARQL endpoint); a UI-ontology `ui:AutocompleteField` with a `ui:DataSource` (search by name via a URI template or a SPARQL query template, minimum four typed characters before the first query); and SPARQL `CONSTRUCT` templates to look up public URIs, because HTTP GET on public-data URIs does not give a useful amount of data. [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]
- **Result and open items:** a profile editor form that captures current, past and future roles plus a CV card on the profile; ideas not done include a pane for public organization data, an "Add to my CV" button and configuring rdflib to do the right SPARQL for public URIs. See [Data conventions](data-conventions.md) for the profile data model used elsewhere. [src: raw/blog/2021/BuildingSolidAppsUsingPublicData-V3.html]

### A Turtle file can describe your application frontend (2022-07-20)

- A web app can be described in RDF using the UI ontology and rendered by solid-ui (and the prototype `solid-ui-components` library, which adds elements such as accordions and seamless loading of RDF resources). Menu items can be filled by a SPARQL query (Comunica or the SPARQL engine packed in rdflib); the page itself is one HTML file with an existing CSS framework, deployable on a Pod or any host. The demo used no ACL or ACP process. [src: raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html]

### RDF forms for Solid (2022-07-20, status Draft)

- Continues the previous post for editable frontends: the solid-ui forms library interprets the UI ontology and creates HTML snippets, drives part of the solidcommunity.net frontend, needs no code beyond basic HTML and CSS, and by design has no "Save" button because data is autosaved after each edit. Forms can edit things (skos concepts, named nodes) and not only strings. [src: raw/blog/2022/RDF-forms-for-Solid_index.html]
- **Alternatives named:** other RDF form libraries and SHACL/ShEx-based form tools; the post says "there is not one way that seems to spearhead in the community" and asks the community what is missing. See [Forms and visual language](forms-and-visual-language.md). [src: raw/blog/2022/RDF-forms-for-Solid_index.html]

### Google Forms but the Solid way (2022-09)

- A student project under the SolidLab challenge: a drag-and-drop form generator (EmberJS, rdflib.js, Bootstrap 5) that writes form definitions to a Pod in one of three vocabularies (solid-ui forms, SHACL, rdf-form) and can load and edit existing forms; forms default to `private/tests/forms/` with a UUID file name; a separate form renderer is not part of the app. The raw file has its embedded images replaced by a placeholder. [src: raw/blog/2022/Google-Forms-but-the-Solid-way.html]

### Modelling the social benefit of organizations (2022-01-23)

- A proposal for a small vocabulary: a class `:Issue` (a human right, need, problem or social issue, drawn from the UNESCO Thesaurus) and predicates `:impacts`, `:coreIssue`, `:coreActionOrProduct` and `:corePolicy`, so that organizations can describe their aims and activities and regulators or communities can discuss actual impact. Feedback was requested; no adoption is documented. [src: raw/blog/2022/modeling-social-benefit-of-organizations_index.html]

### Relation to later decisions

- The later NLnet work decided in 2026 to keep RDF forms in solid-ui and rebuild them as RDF-driven Web Components. See [NLnet grant milestones](nlnet-grant-milestones.md). [src: raw/blog/2026/NLnetGrantMilestone1c.html]

## Evidence

- `raw/blog/2021/` (three versions of the public-data post)
- `raw/blog/2022/How-a-Turtle-file-can-describe-your-application-frontend_index.html`, `raw/blog/2022/RDF-forms-for-Solid_index.html`, `raw/blog/2022/Google-Forms-but-the-Solid-way.html`, `raw/blog/2022/modeling-social-benefit-of-organizations_index.html`
