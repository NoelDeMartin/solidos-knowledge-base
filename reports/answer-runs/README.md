# Answer run: wiki, hybrid RAG and Graph RAG

Scoring run for the 25 pilot questions (see `docs/comparison-protocol.md`). Everything here was produced on `main` by `scripts/answer_run.py`; no other branch was changed.

## Systems and what each one saw

| System | Branch | What the model got |
|---|---|---|
| Wiki | `ingest3` | The wiki, read as `AGENTS.md` section 7.2 says (index, pages, citations into `raw/`), read-only |
| Hybrid RAG | `rag1` | Top 5 `raw/` passages from hybrid search (embeddings plus BM25) |
| Graph RAG | `rag2-graph` | Top 5 passages after graph expansion, plus up to 12 graph facts with evidence quotes |

- **Model:** every answering session ran on `claude-sonnet-5.5`, set explicitly (`freeze.json`, field `answering_model`).
- **Same sources:** `raw/` and `config/` are identical on all three branches. The hybrid retrieval code is byte-identical on `rag1` and `rag2-graph`; the copy in `scripts/` is the one that ran.
- **Same rules:** the answer-scope rule of `AGENTS.md` section 9 is in every prompt: new-interface answer only if there is one; if only old-interface material answers, say so and still answer; "Not documented" only when neither interface answers.
- **Isolation:** each session got one task file (five questions) and never saw the expected answers or another system's answers. Confinement is by instruction, not enforced.
- **Frozen:** `freeze.json` records the commits of the three branches, the `raw/` commit, retrieval settings, prompts and a hash of the question list.

## Files

- `inputs/` the task file for each session. `answers/` what the sessions wrote. `results.json` all answers per system.
- `blind-answers.md` and the sheet **Blind answers** in `reports/SolidOS_wiki_pilot_questions_and_answers_scored.xlsx`: the three answers per question as A, B and C, shuffled per question, with a category dropdown for each.
- `key.json` maps the labels to the systems. It is committed with the run; do not open it until all answers are scored.

## Scoring

Score each answer with the seven categories of the Scoring sheet, against the expected answer, per `docs/comparison-protocol.md` section 8. An answer that says explicitly that only the old interface is documented is scored against the expected answer, not as Outdated.

The scored result is in `reports/final-evaluation.md` and on the sheets **Key** and **Final scoring**.

## Not run yet

The two web scenarios (model over the web, and model over the web plus `raw/`) are not part of this run: the environment blocked web access. When they are added, give them new labels instead of reshuffling A to C.

## Known limits

Tokens and time per answer were not recorded, so cost is not compared. The question list had a typo for Q18 ("reyource"); it was corrected to match the workbook and the affected batch was rerun before collecting.
