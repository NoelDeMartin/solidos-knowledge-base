# Forms and visual language

## Question

What is the solid-ui Forms system, and what visual-language rules does the databrowser document?

## Answer

Scope: `solid-ui/docs/FormsReadme.md` (2025-09-08), `forms-intro.html` (2026-01-22), `form-ecosystem.html` and `talks/FormsTalk.html` (2025-09-08), and `solid-panes/docs/VisualLanguage.html` (2025-09-17). Interface: not applicable for forms (a developer API); the visual language is written for the databrowser and contains design questions it leaves open, so treat it as design intent rather than verified behaviour. The VisualLanguage text refers to a 2018-11 state for mobile ("no code, but some UI mockups"). [src: raw/docs/solid-ui/docs/FormsReadme.md] [src: raw/docs/solid-panes/docs/VisualLanguage.html]

### Forms in solid-ui

- **Definition:** "Forms" is the part of solid-ui that takes the User Interface ontology (`http://www.w3.org/ns/ui`) and makes it usable for developers; forms render web app frontend elements. [src: raw/docs/solid-ui/docs/FormsReadme.md]
- **Declarative:** a form is described in RDF (a `ui:Group` or form with `ui:parts`, and fields such as `ui:SingleLineTextField` with `ui:property` and `ui:label`) and rendered with `UI.widgets.appendForm(dom, container, {}, subject, form, doc, callback)`. Each field's data is saved back to the web as soon as the user enters it; there is no general Save button. [src: raw/docs/solid-ui/docs/forms-intro.html] [src: raw/docs/solid-ui/docs/talks/FormsTalk.html]
- **Field types** (in the talk and intro): Boolean, TriState, Integer, Decimal, Float, Color, Date, DateTime, Phone (a `tel:` named node), Email (a `mailto:` named node), SingleLineText, MultiLineText, Autocomplete; structures Group, Choice, Multiple, Classifier, Options; documentation components Heading and Comment. The Autocomplete field selects from public databases such as languages, organisations, occupations and skills. [src: raw/docs/solid-ui/docs/talks/FormsTalk.html] [src: raw/docs/solid-ui/docs/forms-intro.html]
- **Ecosystem:** forms are bound to RDFS classes through `ui:creationForm` (collect information about a new instance) and `ui:annotationForm` (add facts to an existing one); with RDFS inference, forms declared for a general class (Person) also apply to a specific one (Student), and the most specific forms are best offered first. [src: raw/docs/solid-ui/docs/form-ecosystem.html]
- **Tools:** a form playground exists (`form-playground`) and `npm run build-form-examples` builds the local examples in `solid-ui/docs/form-examples`; the examples are not ingested. [src: raw/docs/solid-ui/docs/FormsReadme.md]
- A talk on Forms was given to the SolidOS team at the end of 2021; the slides are in `FormsTalk.html` and a recording is on the SolidOS pod. [src: raw/docs/solid-ui/docs/FormsReadme.md]

### Visual language of the databrowser

- **Panes are "alternative views of a thing"** such as a person, event, photo or track, produced by different software modules or apps; they are rectangles (HTML divs) that can nest, and an outer pane may place inner panes anywhere. They were designed to use large screens well; on small screens they should typically take the whole screen with swipe navigation. See [Pane](../concepts/pane.md). [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Edit state colours:** read, unedited is black on white; read, not editable is grey on white; edited with good syntax is green on white; edited with bad syntax is red on white; saving is black on grey; error saving is black on pink; saved is black on white. Data must never be thrown away on a network error. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Drag and drop** is the desktop language for linking: for example dragging a person into a group, or into the Sharing control to give access (see [Sharing pane](../concepts/sharing-pane.md)), or a desktop file into a folder to upload it. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Button colour language:** green adds data, red removes data, blue commits (for example sends a message), black and white changes or deletes a view; everything else is monochrome. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Icons:** simple black SVG drawings on a transparent background; an object's graphic is taken in order from its `foaf:icon`, another image in the data (for example `foaf:image`, `vcard:photo`), then an icon for its class. [src: raw/docs/solid-panes/docs/VisualLanguage.html]
- **Labels come from the ontology** (labels of classes and properties) so that translations of the ontologies give internationalisation for free; the guideline is to avoid introducing user text that would need translating. [src: raw/docs/solid-panes/docs/VisualLanguage.html]

## Evidence

- `raw/docs/solid-ui/docs/FormsReadme.md`, `raw/docs/solid-ui/docs/forms-intro.html`, `raw/docs/solid-ui/docs/form-ecosystem.html`, `raw/docs/solid-ui/docs/talks/FormsTalk.html`
- `raw/docs/solid-panes/docs/VisualLanguage.html`
