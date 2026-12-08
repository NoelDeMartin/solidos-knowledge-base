# Maintaining the SolidOS Knowledge Base

## Overview

This knowledge base follows a simple, durable pattern:

- raw source material stays in `raw/`
- RDF metadata and schema live in `config/`
- curated project knowledge lives in `wiki/`
- automation lives in `scripts/` and GitHub workflows

## Common tasks

### Add a source

1. Place an immutable copy or pointer under `raw/`.
2. Add RDF metadata to `config/sources.ttl`.
3. Update `wiki/index.md` if the source is important to queries.
4. Log the change in `wiki/log.md`.

### Add a concept

1. Update `config/taxonomy.ttl` with a SKOS concept.
2. Add a matching page under `wiki/concepts/`.
3. Link the concept from `wiki/index.md` when relevant.

### Run validation

From the repo root:

```bash
bash scripts/validate.sh
```

### Trigger CI

Push to a branch or open a pull request. The GitHub workflows validate the repository structure and metadata.

### Takedown and Git history

Consider removing content from Git history only if a user raises a data privacy concern about a resource, data, or other information in the repository. Removing a file from the current version does not remove it from earlier commits; a maintainer should assess the concern and decide whether history removal is warranted.
