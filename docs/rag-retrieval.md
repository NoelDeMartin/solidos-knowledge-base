# RAG retrieval: dense and hybrid

How the plain-RAG baseline (see [comparison-protocol.md](comparison-protocol.md)) picks the passages it hands to the answering model. Code: `search()` in `scripts/rag_common.py`; command line: `scripts/rag_query.py`.

Only retrieval differs between the modes. The index, the chunks, the answer prompt and the model are the same, and the model always sees the top `k` passages (default 5).

## Shared setup

- **Corpus:** `raw/*.md`, skipping `raw/README.md` and files starting with `_`.
- **Chunks:** split by Markdown heading first, then by size (450 words with 75 overlap). Each chunk keeps its file path, heading path and the metadata from the file's frontmatter (`type`, `url`, `date`, `version`, `interface`, `status`, `commit`). Folder-level metadata in `_source.md` (for example `interface: old` for the legacy guide) is applied to files without frontmatter.
- **Index:** `scripts/rag_index.py` embeds every chunk with `BAAI/bge-small-en-v1.5` and stores it in Chroma under `.rag-index/` (gitignored). `info.json` there records the `raw/` commit and the model.
- **Filter:** `--interface new|old|mixed` restricts both modes to chunks with that metadata value.

## Dense mode (`--mode dense`)

1. Embed the question with the same model as the chunks.
2. Rank all chunks by cosine similarity to the question.
3. Return the top `k`.

It matches **meaning**, so it finds a chunk that is worded differently from the question. It is weak on **exact terms**: a rare word such as "Vite" is only a small part of a chunk's vector, so a chunk on a related topic can outrank the one that contains the word.

## Hybrid mode (`--mode hybrid`, the default)

Dense search plus a keyword search, merged into one ranking.

1. **Dense ranking.** As above, keeping the top 50.
2. **Keyword ranking (BM25).**
   - Each chunk is turned into words from its path, heading path and text. Words are lowercased and split on non-alphanumeric characters, and a short stopword list is removed. There is no stemming or synonym handling, so "file" and "files" are different words.
   - BM25 scores a chunk higher when it contains more of the question's words, when those words are rare across the corpus, and when they appear more often relative to the chunk's length.
   - Only chunks with a score above zero are ranked, and the top 50 are kept.
   - The BM25 index is built in memory at query time (131 chunks, so negligible). Nothing extra is stored.
3. **Merge (reciprocal rank fusion).** Each chunk scores `1 / (60 + rank)` in each list it appears in, and the scores are added. A chunk ranked well in both lists wins; a chunk ranked very high in one list can still make the top `k`. Only ranks are used, so cosine similarities and BM25 scores, which are on different scales, never have to be compared.
4. Return the top `k` by fused score.

## Differences

| | Dense | Hybrid |
|---|---|---|
| Matches | Meaning | Meaning and exact words |
| Rare terms ("Vite", "docx", "colour-coded") | Often missed | Found if the chunk contains the word |
| Differently worded question | Handled | Handled through the dense half |
| Spelling variants, synonyms, plurals | Partly handled by the embedding | Keyword half does not handle them (no stemming); the dense half does |
| Extra model tokens | None | None |
| Extra compute | Embedding the question | Plus a BM25 pass over all chunks |
| Index changes | None | None |
| Known failure | Misses exact-term questions | Common question words can push down the best chunk |

## What the pilot showed

Measured with `scripts/rag_recall.py` on the 25 pilot questions: 20 have text in `raw/` that holds the expected evidence, and 5 do not (corpus gaps that no retrieval change can fix). The "evidence" patterns in that script are a human mapping of the expected answers to `raw/` text and should be reviewed.

| Evidence chunk found in the top... | Dense | Hybrid |
|---|---|---|
| 5 | 14 / 20 | 16 / 20 |
| 8 | 14 / 20 | 16 / 20 |
| 30 | 20 / 20 | 18 / 20 |

- **Gained:** the bundler question (rank 9 to 3), the colour-coded JSON question (24 to 3), "what new content types" (14 to 3) and "how does SolidOS decide which pane" (18 to 9).
- **Lost:** "why can I not access someone's resource" (2 to 14). Two questions ranked 26 under dense search are beyond rank 30 under hybrid.
- **Top 8 vs top 5:** the same evidence chunks were found at both, so `k` stays at 5.
- **Answer quality:** by a rough manual scoring against the expected answers, dense scored 15 correct, 6 partial and 4 wrong, and hybrid scored 16, 7 and 2. One run per setup, and the questions guided the design, so treat this as a signal, not a result.
- **Cost:** about the same, because the model reads the same number of passages (about 50 to 60 credits for the answering step).

## Answer run (dense against hybrid)

Script: `scripts/answer_run.py`. Results go to `reports/answer-runs/` (untracked). The 25 pilot questions are answered under both modes with the same prompt and model, so only retrieval differs.

1. `prepare` retrieves once per question (top 5) and writes the frozen inputs (`inputs/<mode>-<n>.md`, five questions each) and `freeze.json` (git head, `raw/` commit, embedding model, prompt, a hash of the question list).
2. Each input file is answered by a separate agent session that may read only that file. It never sees the expected answers or the other mode. Confinement is by instruction, not enforced. Answers are saved as `answers/<mode>-<n>.json` with the sources cited.
3. `collect` checks that every question has an answer and that the question text is unchanged, then shuffles the two answers per question into `blind-answers.md` (labels A and B) and writes the label key to `key.json`, which is not opened until scoring is finished.
4. `scripts/answers_to_xlsx.py` adds the blind sheet "Blind answers" to the pilot workbook, with a category dropdown per answer. After scoring, the mode columns are filled from the key.

**Answer-scope rule.** The prompt contains the rule from `AGENTS.md` section 9: give only the new-interface answer if there is one; if only old-interface material answers the question, say so explicitly and still answer; say "Not documented" only when neither interface has an answer.

**Limits.** The answering model is the harness default and is not pinned. Tokens and time per answer are not recorded, so cost is not measured. Scoring is done by a human, blind, per `comparison-protocol.md` section 8.

## What neither mode fixes

- Evidence that is not in `raw/` (for example no source names the release that will contain docx).
- Old-interface passages outranking new-interface ones for "current release" questions. Only an `interface` filter or boost addresses that.
- Questions that need several documents combined; the protocol's query-decomposition variant targets this.
