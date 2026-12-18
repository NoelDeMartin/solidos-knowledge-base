---
type: analysis
title: Forms and the visual language of the databrowser
description: What the solid-ui Forms documents, the form ecosystem note, the forms intro, the Forms talk and the solid-panes Visual Language note say.
sources:
  - resource: ../../raw/docs/solid-ui/docs/FormsReadme.md
    id: forms-readme
  - resource: ../../raw/docs/solid-ui/docs/form-ecosystem.html
    id: form-ecosystem
  - resource: ../../raw/docs/solid-ui/docs/forms-intro.html
    id: forms-intro
  - resource: ../../raw/docs/solid-ui/docs/talks/FormsTalk.html
    id: forms-talk
  - resource: ../../raw/docs/solid-panes/docs/VisualLanguage.html
    id: visual-language
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-scope:
  versions: "not documented by the sources"
  period: 2018-11/2026-01
  interface: mixed
---

# Forms and the visual language of the databrowser

All five files carry `interface: mixed` in their headers; commit dates run from 2025-09-08 to 2026-01-22 [src: raw/docs/solid-ui/docs/FormsReadme.md] [src: raw/docs/solid-ui/docs/forms-intro.html]. Which interface the visual rules describe is not documented. See [RDF forms](../concepts/rdf-forms.md), [solid-ui](../concepts/solid-ui.md), [Design system](../concepts/design-system.md).

## Forms in solid-ui (FormsReadme)

"Forms" is the part of solid-ui that takes the User Interface ontology at `http://www.w3.org/ns/ui` and makes it usable for developers, rendering web app front-end elements; a `ui:Choice` becomes a drop-down [src: raw/docs/solid-ui/docs/FormsReadme.md]. The readme points to the forms intro, the ecosystem note, a talk given to the SolidOS team at the end of 2021 (slides online), a form playground for building a form from Turtle, demo pages, local build steps (`npm run build-form-examples`) and two spin-offs (solid-ui-components and SolidHelloWorlds) [src: raw/docs/solid-ui/docs/FormsReadme.md]. The form code is mostly in `src/widgets/forms.js` [src: raw/docs/solid-ui/docs/FormsReadme.md].

## Forms intro

Forms are described declaratively in RDF; the app loads the ontology and the form, then calls `UI.widgets.appendForm(dom, container, {}, subject, form, doc, callback)`. Data in each field is saved the moment it is entered; there is no general Save button [src: raw/docs/solid-ui/docs/forms-intro.html]. Field properties common to all fields: `label`, `property`, `default`, `suppressEmptyUneditable`. A form's fields are ordered by `parts` (the `part` property is obsolete) [src: raw/docs/solid-ui/docs/forms-intro.html]. Field types listed: Boolean, TriState, Integer, Decimal, Float, Color, Date, DateTime, Phone, Email, SingleLineText, NamedNodeURI and MultiLineText fields; structures Group, Choice (`from`, `property`, `canMintNew`), Multiple (`ordered`, `reverse`, `part`), Classifier (`category`, uses `owl:disjointUnionOf`), Options (`dependingOn`, `case`, `for`, `use`) and Autocomplete (`labelProperty`, `dataSource`, `targetClass`); and documentation fields Heading and Comment with `suppressIfUneditable` [src: raw/docs/solid-ui/docs/forms-intro.html]. The conclusion says forms can handle many everyday tasks and users can generate their own forms [src: raw/docs/solid-ui/docs/forms-intro.html].

## Form ecosystem

The note asks how forms are used, created, copied and modified. A developer can embed a form with mashlib by naming the form, subject and storage document [src: raw/docs/solid-ui/docs/form-ecosystem.html]. Forms attach to RDFS classes by `ui:creationForm` (enough data for a meaningful record) and `ui:annotationForm` (add more to an existing instance); RDFS inference lets forms for Person serve a Student, with the most specific class offered first [src: raw/docs/solid-ui/docs/form-ecosystem.html]. It says forms resemble shapes and can be generated from them, proposes editing forms with the "form form", and notes ontology editing tools are not covered. Its closing table of ontology, shape and form is left unfinished in the text [src: raw/docs/solid-ui/docs/form-ecosystem.html]. The stated goal is a platform where users build collaborative systems without writing code [src: raw/docs/solid-ui/docs/form-ecosystem.html].

## Forms talk

Slides titled "Linked Data Forms: Declarative User Interface" argue for declarative design and the Principle of Least Power, with UI described as Linked Data. They list field and structure components, show `appendForm`, the form form editing itself, a `formsFor` function using `ui:creationForm` and `ui:annotationForm`, and the Form Pane (audience `solid:PowerUser`, label "n forms"). Future ideas: a form registry (for example under solidos.solidcommunity.net/reg/form), other platforms, tables, matrices, and whole apps built from RDF components [src: raw/docs/solid-ui/docs/talks/FormsTalk.html]. The slides name an author; per the wiki rules the name is omitted here.

## Visual language of the databrowser

The note describes the visual language of the databrowser, the default app shipped on many Solid servers, and states that it asks as many questions as it answers [src: raw/docs/solid-panes/docs/VisualLanguage.html]. Points it makes:

- Panes are alternative views of a thing, rectangles (HTML divs) that nest freely; they should work on large, medium and small screens. The mobile text says "(2018-11) no code, but some UI mockups" exist [src: raw/docs/solid-panes/docs/VisualLanguage.html]. See [Pane](../concepts/pane.md).
- Edit state colours: read/unedited black on white; read-only grey on white; edited good syntax green; bad syntax red; saving black on grey; save error black on pink [src: raw/docs/solid-panes/docs/VisualLanguage.html].
- Button colours: green adds data, red removes data, blue commits (for example sending a message), black and white changes or deletes a view; everything else is monochrome [src: raw/docs/solid-panes/docs/VisualLanguage.html].
- Icons: simple monochrome SVG, from the Noun Project, all currently in one module in solid-ui; an object's image is taken from `foaf:icon`, then other data images, then a class icon [src: raw/docs/solid-panes/docs/VisualLanguage.html].
- Labels come from the ontology, which can give internationalisation for free [src: raw/docs/solid-panes/docs/VisualLanguage.html].
- Anything can be dragged, for example a person into a group or the Sharing control [src: raw/docs/solid-panes/docs/VisualLanguage.html].
- Style: the databrowser has a global style sheet, but the goal is to reduce dependence on it to zero; inherit font and colour, and inject widget styles from JS [src: raw/docs/solid-panes/docs/VisualLanguage.html].

## Related

[Data conventions](data-conventions.md), [Navigation design](navigation-design.md), [Pane docs catalog](pane-docs-catalog.md), [Issue tracker](../concepts/issue-tracker.md)
