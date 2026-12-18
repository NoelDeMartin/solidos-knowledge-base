<!--
Proposal PR for a NEW CONCEPT (AGENTS.md section 8). Label: propose-concept.
One proposal per PR. Do not edit config/taxonomy.ttl: the maintainer applies the Turtle below.
Do not invent a concept IRI: keep the placeholder.
-->

## Proposed concept

**Name:** 
**Why it needs a concept:** <!-- one sentence: what is repeatedly mentioned and has no home -->

```turtle
tax:TODO-Name a skos:Concept ;
  skos:inScheme tax:SolidOSTaxonomy ;
  skos:broader tax:TODO-Parent ;      # suggested parent, with reason below
  skos:prefLabel "Name"@en ;
  skos:altLabel "variant"@en, "hyphenated-variant"@en, "joinedvariant"@en ;   # spelling variants: hyphenated, spaced, joined, plural
  skos:definition "One or two sentences, in the sources' own terms."@en ;
  skos:scopeNote "Proposed. Sources: raw/…"@en .
```

**Suggested position:** <!-- parent concept and why; alternatives considered -->

## Evidence

<!-- Every claim cites a raw file, e.g. [src: raw/meetings/2026_11_25.md]. Quote the shortest passage that shows the term in use. -->

| Raw file | Date / version | Interface (new, old, mixed) | Passage |
|---|---|---|---|
|  |  |  |  |

## Checked before proposing

- [ ] No existing concept or `altLabel` covers it. Variants searched (hyphen, space, joined, plural, old names): 
- [ ] Not already proposed in an open PR or issue
- [ ] The word is not already a label of another concept (shared-label rule, AGENTS.md section 7.1)

## Affected wiki pages (on this branch)

<!-- Pages that mention the concept. They are status: draft and have NO x-solidos-concept until the concept is in the taxonomy. -->

- 

## Assumptions and uncertainty

<!-- What the agent could not settle. Mark each as uncertain. -->

## Maintainer checklist

- [ ] Concept accepted (or rejected: close this PR with a reason)
- [ ] Real IRI assigned and Turtle added to `config/taxonomy.ttl` (labels, definition, parent adjusted as needed)
- [ ] After the taxonomy change is merged: the next ingest or lint run sets the pages to `status: stable` and adds `x-solidos-concept`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
