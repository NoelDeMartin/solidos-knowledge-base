# 2026-12-07: initial repository structure

## Decision

Establish the repository as a dual-layer system:

1. `raw/` stores immutable public evidence and copies.
2. `wiki/` stores curated summaries, decisions, and answers.
3. `config/` stores RDF metadata and SHACL constraints.

## Rationale

This separation keeps source material authoritative while making the knowledge layer easier to query and maintain with LLM workflows.
