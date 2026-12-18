---
type: concept
title: RDF forms
description: Forms rendered by solid-ui from descriptions in the UI ontology; the 2026 NLnet work keeps them in solid-ui and rebuilds them as RDF-driven Web Components.
sources:
  - resource: ../../raw/docs/solid-ui/docs/FormsReadme.md
  - resource: ../../raw/docs/solid-ui/docs/form-ecosystem.html
  - resource: ../../raw/docs/solid-ui/docs/forms-intro.html
  - resource: ../../raw/docs/solid-ui/docs/talks/FormsTalk.html
  - resource: ../../raw/blog/2022/RDF-forms-for-Solid_index.html
  - resource: ../../raw/blog/2026/NLnetGrantMilestone1c.html
  - resource: ../../raw/blog/2026/NlnetGrantMilestone2eAnd2j.html
  - resource: ../../raw/blog/2026/NLnet-Grant-Milestone2k.html
  - resource: ../../raw/meetings/2026_04_01.md
  - resource: ../../raw/meetings/2026_05_13.md
  - resource: ../../raw/meetings/2026_05_26.md
  - resource: ../../raw/meetings/2026_11_25.md
generated:
  by: agent/claude-code
  at: "2026-12-18T12:00:00+01:00"
status: stable
stale_after: 2027-06-01
x-solidos-concept: https://timea.solidcommunity.net/apps/SolidOSKnowledgeBase/data/taxonomy.ttl#RDFForms
---

# RDF forms

"Forms" is the code part of solid-ui that takes the User Interface ontology at `http://www.w3.org/ns/ui` and renders it as web UI [src: raw/docs/solid-ui/docs/FormsReadme.md]. A form is an RDF resource written with that ontology; solid-ui turns it into HTML and saves each entered value directly, with no Save button [src: raw/blog/2022/RDF-forms-for-Solid_index.html] [src: raw/docs/solid-ui/docs/forms-intro.html].

## Names

Preferred label "RDF forms"; alternative labels "RDF-driven components", "Forms", "UI ontology forms", "UI forms", "RDF-forms". Bare "forms" is generic and is only this concept when it means UI-ontology forms. "RDF-driven Solid Web Components" is the 2026 name of the planned rebuilt version [src: raw/blog/2026/NLnetGrantMilestone1c.html].

## What the sources say

- **How to use.** `UI.widgets.appendForm(dom, container, {}, subject, form, doc, callback)` renders a form for a subject, storing data in `doc` [src: raw/docs/solid-ui/docs/forms-intro.html]. Field types include BooleanField, DateField, EmailField, SingleLineTextField, Autocomplete; structures include Group, Choice, Multiple, Classifier, Options [src: raw/docs/solid-ui/docs/talks/FormsTalk.html].
- **Ecosystem.** Forms attach to RDFS classes through `ui:creationForm` and `ui:annotationForm`; a "form of forms" lets forms be edited; forms resemble shapes and could be generated from them [src: raw/docs/solid-ui/docs/form-ecosystem.html]. Code is mostly in `solid-ui/src/widgets/forms.js` [src: raw/docs/solid-ui/docs/FormsReadme.md]. These docs carry commit dates 2025-09 to 2026-01.
- **Alternatives.** The 2022 blog lists community alternatives (rdf-form, SHACL- and ShEx-based form tools) and says no single approach leads [src: raw/blog/2022/RDF-forms-for-Solid_index.html].
- **2026 decision.** After prototypes the team left RDF forms in solid-ui and rearchitects them as RDF-driven Web Components; completion is part of milestone 3.p. The 2026-06 post notes the extraction into its own repository had been discussed since 2022 [src: raw/blog/2026/NLnetGrantMilestone1c.html].
- **Use in panes.** Profile-pane moved away from RDF forms in its new design (editing integrated directly), to be revisited when forms fit the new interface (new interface, 2026-05) [src: raw/blog/2026/NLnet-Grant-Milestone2k.html]. In 2026-03 the profile and contacts forms were split and cleaned, for example `profileForm.ttl` into `resumeForm.ttl` and `otherPreferencesForm.ttl` [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html]. Ideas: move form CSS and common helpers to solid-ui [src: raw/blog/2026/NlnetGrantMilestone2eAnd2j.html].

## History

- 2026-04-01: existing forms judged incompatible with the new edit-in-place design (they edit the whole profile; no IDs for CSS, no theme variables); issue and meeting panes rely heavily on forms; improving forms may come in a future grant application [src: raw/meetings/2026_04_01.md].
- 2026-05-13: forms remain in SolidOS, deprioritised until after the profile pane release, to be restyled once the design system exists; the work is part of grant milestone 3 [src: raw/meetings/2026_05_13.md].
- 2026-05-26: another team's framework was compared to forms; the SolidOS web components do not carry forms behaviour [src: raw/meetings/2026_05_26.md].
- 2026-11-25: "Work on RDF forms in solid-ui" listed as a task [src: raw/meetings/2026_11_25.md].

## Related

[solid-ui](solid-ui.md), [Web Components](web-components.md), [Design system](design-system.md), [Profile pane](profile-pane.md), [Contacts pane](contacts-pane.md), [forms and visual language](../analyses/forms-and-visual-language.md), [blog posts on linked data frontends](../analyses/blog-posts-linked-data-frontends.md).
