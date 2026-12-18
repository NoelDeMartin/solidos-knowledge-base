<!--
Proposal PR for a DISPUTE (AGENTS.md sections 4 and 8). Label: wiki-dispute.
Use it when (a) a word should be an altLabel of an existing concept, or
(b) a source contradicts a taxonomy definition.
One dispute per PR. Do not edit config/taxonomy.ttl: the maintainer applies any change.
-->

## Type of dispute

- [ ] **Label:** a word that should be an `skos:altLabel` of an existing concept
- [ ] **Definition:** a source contradicts the definition in the taxonomy

**Concept:** <!-- label and IRI of the existing concept, e.g. Pod (tax:Pod) -->

## What is in dispute

| | Statement | Source | Date / version | Interface | Authority rank (AGENTS.md section 4) |
|---|---|---|---|---|---|
| Taxonomy says |  | `config/taxonomy.ttl` | | | human-maintained |
| Source says |  | raw/… | | | |

<!-- Quote the shortest passage. Resolve relative dates against the URL date (AGENTS.md section 11.1). -->

## Proposed change

```turtle
# Label dispute: add the variant
tax:ExistingConcept skos:altLabel "variant"@en .

# Definition dispute: suggested wording (the maintainer decides)
tax:ExistingConcept skos:definition "Suggested definition."@en .
```

**Why not the other way round:** <!-- why the source is not simply wrong or out of scope -->

**Shared-label check:** <!-- does the word already label another concept? If so, a disambiguation scopeNote is needed on both -->

## Affected wiki pages (on this branch)

<!-- The concept page is status: draft with x-solidos-status: disputed, and states the claim or word in dispute with its sources and scope. Other pages are listed here but not changed. -->

- 

## Assumptions and uncertainty

<!-- What the agent could not settle. Mark each as uncertain. -->

## Maintainer checklist

- [ ] Decision: accept the change / keep the taxonomy as it is (close this PR with a reason)
- [ ] If accepted: change applied to `config/taxonomy.ttl`
- [ ] After the taxonomy change is merged or the PR is closed: the concept page returns to `status: stable` and `x-solidos-status` is removed

🤖 Generated with [Claude Code](https://claude.com/claude-code)
