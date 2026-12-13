# Graph RAG: knowledge graph over raw/ with local expansion

How the Graph RAG variant (see [comparison-protocol.md](comparison-protocol.md)) picks the passages and facts it hands to the answering model. It sits on top of the plain-RAG baseline described in [rag-retrieval.md](rag-retrieval.md) and uses the same chunks, hybrid search, prompt and model. Only retrieval differs.

Code: `scripts/graph_common.py`, `graph_extract.py`, `graph_build.py`, `graph_query.py`. Everything generated lives in `.graph-index/` and is gitignored, except `.graph-index/extractions/`. The extractions are the costly part to regenerate, so they are tracked in git; `graph_build.py` rebuilds the rest from them.

## Sources

- **Text:** `raw/` only, the same chunks as the plain-RAG index. The wiki is not a source (protocol rule 4).
- **Seed:** the concepts in `config/taxonomy.ttl` (labels, aliases, `broader` and `related` links). The taxonomy is read-only here.

## Schema

- **Nodes:** every taxonomy concept (`tax:<Name>`), plus entities found in `raw/` that the taxonomy does not have (`kb:<slug>`, namespace `urn:solidos-kb:graph#`). The latter are marked *proposed*: they are suggestions for a human (`AGENTS.md` section 8), never concepts, and they get no taxonomy IRI.
- **Kinds:** pane, package, feature, content-type, technology, role, action, decision, release, concept, other.
- **Relations (fixed list):** `partOf`, `uses`, `registeredIn`, `renders`, `doesNotRender`, `requires`, `replaces`, `plannedFor`, `relatedTo`. The extraction may not use others.
- **Provenance on every raw-sourced edge:** chunk id, raw file, an evidence quote copied from the chunk, and the chunk's scope (`interface`, `status`, `version`, `date`). Edges from the taxonomy carry `config/taxonomy.ttl` as source and no quote.
- **Mentions:** each entity points to the chunks it was extracted from.

## Build

1. `graph_extract.py prepare` writes `.graph-index/guide.md` (rules, relation list, taxonomy) and the chunks still to extract as `.graph-index/batches/batch-NN.json`. Chunks are keyed by id and text hash, so unchanged chunks are not extracted again.
2. The agent session extracts entities and relations per chunk and writes `.graph-index/extractions/batch-NN.json` (no API key). The pilot extraction was run by four parallel agent sessions, 6 batches each, on the same guide.
3. `graph_extract.py check` validates every record. A relation passes only if its predicate is in the list, both ends are entities of the same record, and its evidence quote is present in the chunk (ignoring case and punctuation). Stale records (chunk text changed) fail.
4. `graph_build.py` merges entities (taxonomy labels and aliases first, then by slug), adds the taxonomy links, and writes `graph.json` (used by retrieval), `graph.ttl` (RDF export with reified statements for provenance) and `proposed-entities.txt`. Records with problems are skipped with a warning. `--no-taxonomy-edges` leaves the taxonomy links out.

## Retrieval: local expansion (`graph_query.py`)

1. Hybrid search ranks the chunks. The top 5 are the seeds.
2. Seed entities: those mentioned in the seed chunks (weight 1/rank) and those whose label occurs in the question (weight 1). A few generic labels ("file", "view", "tree", "folder") never count as a question mention.
3. Weights spread along the edges for 2 hops and halve at each hop. With `--interface`, only edges with that interface (or taxonomy links) are followed.
4. A chunk's graph score is its best entity score plus 0.1 times the rest. Final score = hybrid score (divided by the best) + 0.25 x graph score (divided by the best). Chunks the search missed can therefore enter the top k.
5. Output: the top k chunks (marked `seed` or `graph`) and the graph facts between the entities involved, each with its raw file, scope and evidence quote.

The constants are 2 hops, 0.5 decay per hop, 0.25 graph weight and 5 seeds. They are not tuned per question.

## Calibration (practice questions)

The first run used a graph weight of 0.5. Before any scored run, the settings were calibrated once on five practice questions that are not in the pilot set (`PRACTICE_CASES` in `scripts/rag_recall.py`, run with `--practice`):

| Setting | Evidence rank for the 5 questions (hybrid: 1, 1, 2, 3, 1) |
|---|---|
| weight 0.5 | 1, 1, 8, 2, 1 |
| weight 0.25 | 1, 1, 4, 2, 1 |
| weight 0.1 | 1, 1, 3, 3, 1 |
| 1 hop or 2 hops | no difference |
| degree-based hub damping (tried, then removed) | no difference |

- The weight was lowered to 0.25: the largest value that never moves the evidence more than two ranks away from hybrid. The practice set is easy (hybrid has all five in the top 5), so it separates settings only weakly.
- The loss on "How do we usually build our repos?" is not a hub effect. The meeting file has many connected entities around "staging", "main" and "build", and expansion pulls in neighbouring chunks of the same meeting.
- The pilot questions had already been seen at weight 0.5 when the weight changed, so the numbers below are not a blind result.

## Pilot result (retrieval only)

Measured with `scripts/rag_recall.py --graph` on the 25 pilot questions. 20 have evidence in `raw/`.

Graph: 192 entities (172 proposed), 250 edges (219 from `raw/`), 255 extracted relations from 131 chunks, 106 chunks with at least one entity.

| Evidence chunk found in the top... | Dense | Hybrid | Graph |
|---|---|---|---|
| 5 | 14 / 20 | 16 / 20 | 14 / 20 |
| 8 | 14 / 20 | 16 / 20 | 17 / 20 |
| 10 | 15 / 20 | 17 / 20 | 17 / 20 |
| 15 | 16 / 20 | 18 / 20 | 18 / 20 |
| 30 | 20 / 20 | 18 / 20 | 18 / 20 |

- Graph is not clearly better than hybrid on recall. It is better at top 8 (17 against 16) and worse at top 5 (14 against 16). It helps a few questions (pane selection moves from 9 to 6, the source-pane questions Q9 and Q11 gain one rank) and hurts others ("display more storages" moves from 3 to 6, the docx-release question from 5 to 7). Most questions are unchanged.
- The two questions that hybrid and graph both miss are found at rank 26 by dense search. Graph expansion cannot recover them because it starts from the hybrid ranking.
- Recall is only the first gate. Answer quality and cost have not been measured yet (protocol sections 7 to 9).

## Answer run (hybrid, Graph RAG and wiki)

Script: `scripts/answer_run.py`. Results go to `reports/answer-runs/` (untracked). The same 25 pilot questions are answered by three systems: hybrid RAG, Graph RAG and the wiki (branch `ingest3`).

1. `prepare` retrieves once per question (k=5 for both; Graph RAG adds up to 12 graph facts), then writes the frozen inputs (`inputs/<system>-<n>.md`, five questions each) and `freeze.json` (git head, `raw/` commit, embedding model, graph build time, constants, prompts, a hash of the question list).
2. Each input file is answered by a separate agent session that may read only that file. It never sees the expected answers or the other system. Confinement is by instruction, not enforced. Answers are saved as `answers/<system>-<n>.json` with the sources cited.
3. `collect` checks that every question has an answer and that the question text is unchanged, then shuffles the three answers per question into `blind-answers.md` (labels A, B and C) and writes the label key to `key.json`, which is not opened until scoring is finished.
3a. The wiki is answered the way `AGENTS.md` section 7.2 describes: `prepare-wiki` writes the task files (`inputs/wiki-<n>.md`, questions only) and records the wiki checkout in `freeze.json`. The checkout is a git worktree of `ingest3` next to this repository (`git worktree add ../knowledge-base-ingest3 ingest3`) with the answer-scope rule applied to its `AGENTS.md`, uncommitted. Each session reads `wiki/index.md`, the relevant pages and the raw files they cite, read-only, and may not open `reports/`. `raw/` and `config/` are identical on both branches, so all three systems see the same sources. The wiki answers list raw files as sources, so the blind sheet does not show wiki page paths.
4. `scripts/answers_to_xlsx.py` adds the blind sheet "Blind answers" to the pilot workbook, with a category dropdown per answer. After scoring, the system columns are filled from the key.

**Answer-scope rule.** Both prompts contain the rule from `AGENTS.md` section 9: give only the new-interface answer if there is one; if only old-interface material answers the question, say so explicitly and still answer; say "Not documented" only when neither interface has an answer. The first run (`reports/answer-runs-v1/`) was made before the rule existed and is kept as the "before" result. In the rerun with the rule, both systems answered "Not documented" less often (4 of 25 instead of 6) and labelled old-interface answers explicitly. Retrieval was identical in both runs, so the only change is the prompt.

**Limits.** The answering model is the harness default and is not pinned. Tokens and time per answer are not recorded, so cost is not measured. Scoring is done by a human, blind, per `comparison-protocol.md` section 8.

## What it does not fix

- Evidence that is not in `raw/` (the 5 corpus-gap questions).
- Extraction errors: the quote check proves the evidence exists, not that the relation is right.
- Graph facts from the taxonomy are links, not source claims. They must not be used as evidence for a factual answer.
