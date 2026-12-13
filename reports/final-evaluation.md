# Final evaluation: LLM wiki, hybrid RAG and Graph RAG

Blind human scoring of 25 pilot questions. Numbers below come from the sheets **Blind answers**, **Key** and **Final scoring** of `SolidOS_wiki_pilot_questions_and_answers_scored.xlsx`. How the run was made: `reports/answer-runs/README.md`.

## Setup

| System | Branch | What the model got |
|---|---|---|
| LLM wiki | `ingest3` | The wiki, read as `AGENTS.md` section 7.2 says, with citations followed into `raw/` |
| Hybrid RAG | `rag1` | Top 5 `raw/` passages (embeddings plus BM25) |
| Graph RAG | `rag2-graph` | Top 5 passages after graph expansion, plus graph facts with evidence quotes |

All three: same `raw/` sources, same answering model (`claude-sonnet-5.5`), same answer-scope rule (`AGENTS.md` section 9), answers scored blind by one person with the seven categories of the Scoring sheet.

## Result

| Category | LLM wiki | Hybrid RAG | Graph RAG |
|---|---|---|---|
| Correct | 16 | 11 | 11 |
| Partly correct | 7 | 6 | 9 |
| Wrong | 0 | 0 | 1 |
| Outdated | 0 | 1 | 1 |
| Invented | 1 | 2 | 1 |
| Correctly not documented | 1 | 2 | 2 |
| Missed | 0 | 3 | 0 |
| **Useful** (Correct + Correctly not documented) | **17 (68%)** | **13 (52%)** | **13 (52%)** |
| **Harmful** (Wrong + Outdated + Invented) | **1 (4%)** | **3 (12%)** | **3 (12%)** |

Useful answers by question group (group size in brackets):

| Group | LLM wiki | Hybrid RAG | Graph RAG |
|---|---|---|---|
| Type: Exact detail (7) | 4 | 3 | 4 |
| Type: Why (6) | 5 | 5 | 4 |
| Type: Conflict (6) | 4 | 2 | 2 |
| Type: Undocumented (6) | 4 | 3 | 3 |
| Interface: New (9) | 5 | 5 | 4 |
| Interface: Old (11) | 7 | 5 | 5 |
| Interface: Mixed (5) | 5 | 3 | 4 |

## What the scores show

- **The wiki scored best:** 17 useful and 1 harmful answer, against 13 and 3 for each RAG variant. Its one harmful answer is Q02, where the expected answer was "Not documented" and it gave a specific one.
- **Where the wiki gained:** Q04, Q16 and Q23 were harmful for both RAG systems (Invented, Outdated, Invented or Wrong) and Correct for the wiki. The wiki also led on Conflict questions (4 useful against 2).
- **Where the wiki did not:** it was Partly correct on seven answers; on five of them (Q07, Q09, Q13, Q22 and Q11) at least one RAG system was Correct. On the nine new-interface questions it was not ahead of hybrid RAG (5 against 5).
- **Graph RAG against hybrid RAG:** the same useful (13) and harmful (3) totals. Graph RAG had no Missed answers (hybrid had 3: Q15, Q17, Q21) and was better on Q05, Q15, Q17 and Q21, but worse on Q11 and Q14, and it had more Partly correct answers (9 against 6). On this set, graph expansion changed which answers were right more than how many.
- **Both RAG systems share the same failures:** Q04, Q16 and Q23 are harmful for both, so those come from the retrieved material or how it was read, not from the retrieval method.

## Limits

- **Small and single-source:** 25 questions, one model, one scorer. Differences of one or two answers are noise; the wiki's four-answer lead is a qualitative signal, not a statistical result.
- **The expected answer for Q22 was refined** while scoring to "Not documented in new interface." The Questions sheet still has the original wording.
- **Not run:** the two web scenarios (model over the web, and model over the web plus `raw/`). Web access was blocked in the environment.
- **Cost was not measured** for this run: tokens and time per answer were not recorded. The wiki also has an ingest cost that the RAG systems do not (see `reports/ingest-comparison.md`).
- **The wiki's answers are not exactly blind to style:** wiki answers were labelled only by label letter, but longer or differently structured answers could be recognised.
- **Question wording** was corrected for Q18 ("resource") before the run.
