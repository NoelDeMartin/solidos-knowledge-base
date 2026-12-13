# Comparison protocol: wiki vs plain RAG vs LLM alone

DRAFT v0.1 for `docs/comparison-protocol.md`. Items marked `DECIDE` need your choice before the first scored run.

## 1. Purpose

Find out whether the LLM wiki answers SolidOS file explorer questions better than the alternatives, and whether the extra maintenance is worth it. The pilot question set is `SolidOS_wiki_pilot_questions.xlsx`.

The comparison is only meaningful if the three systems differ in **one thing: how knowledge reaches the model**. Everything else is held constant.

## 2. Systems under test

| System | What the model gets | Tools |
|---|---|---|
| **Wiki** | The wiki, read as `AGENTS.md` section 7.2 says (index first, then pages, following citations to `raw/` for exact details) | Read-only file access to `wiki/` and `raw/` |
| **Plain RAG** | The top retrieved passages from `raw/` only, in one retrieval round | None beyond retrieval |
| **LLM alone** | Nothing but the question | None, no retrieval, no files |

Optional fourth system, if the plain RAG result looks weak: **RAG with query decomposition** (split the question, retrieve per part). Earlier research suggests this recovers much of the wiki's advantage at lower cost, so including it avoids a straw-man baseline. `DECIDE`

## 3. What is held constant

| Setting | Rule |
|---|---|
| Model | The same model for all three systems, version pinned. `DECIDE: <MODEL_ID>` |
| Temperature | 0 (or the lowest the model allows) |
| Max output | The same limit for all (suggest 400 tokens) |
| Question wording | Exactly as written in the workbook, character for character |
| Source corpus | The same `raw/` snapshot for the wiki build and the RAG index, frozen by commit hash |
| Answer format | Short answer, then the sources used (file paths), or the words "Not documented" |
| Answer scope | The answer-scope rule of `AGENTS.md` section 9 is part of every system's prompt: new-interface answer only if there is one; if only old-interface material exists, say so and still answer; "Not documented" only when neither interface has an answer |

The wiki **writer** model used to build the wiki may differ from the answering model. Record which was used.

## 4. How each system is built

### Plain RAG (starting configuration, adjust once and then freeze)

- Chunk `raw/` files by Markdown heading first, then by size: about 500 to 800 tokens with about 100 tokens overlap. `DECIDE`
- Embed with one embedding model, store in a simple local index.
- Retrieve top 5 passages per question. `DECIDE`
- Prompt: "Answer using only the passages below. Give the file paths you used. If the passages do not answer the question, say 'Not documented'." Followed by the answer-scope rule (see the table in section 3).

Do **not** tune the RAG per question. Tune once on one or two practice questions that are not in the set, then freeze.

### LLM alone

- Prompt: "You are answering a question about SolidOS. Answer from your own knowledge. If you do not know or are unsure, say 'Not documented'." Followed by the answer-scope rule, worded for knowledge instead of passages: give the new-interface answer if you know one; if you know it only for the old interface, say so and still give it.
- No files, no search.

### Wiki

- The query agent follows `AGENTS.md` section 7.2. It must not edit files.
- The prompt asks for the same answer format and the same answer-scope rule as the others (`AGENTS.md` section 9 applies to the query agent directly).

## 5. What the systems are told about scope

**Main run:** only the question, as a real user would ask it. Do not say which interface or version is meant. This is how the wiki's scope handling and the old-guide leak are tested (category "Outdated"). Every system's prompt contains the answer-scope rule (section 3), so an answer that is built only from old-interface material must say so; one that presents it as new-interface behaviour is "Outdated".

**Optional second pass:** repeat with the scope stated in the prompt ("current release, new interface"). The gap between passes shows how much the scope fields help. `DECIDE`

## 6. Integrity rules (most important)

1. **Freeze before running:** question wording, expected answers, type, interface, availability, `raw/` commit hashes, prompts, model version, scoring categories. Record the date.
2. **No teaching to the test.** Do not add or edit wiki content to fix a specific question before the scored run. Fix general rules in `AGENTS.md` instead, and rerun the stability test.
3. **Write expected answers first,** from your own knowledge, before seeing any system output.
4. **The wiki gets the same sources as RAG.** No extra material that RAG cannot see.
5. **Count human edits.** Record how many manual edits were made to the wiki after the agent wrote it, so the human effort is visible.

## 7. Run procedure

1. Freeze everything listed in section 6.
2. Build the RAG index from the frozen `raw/`.
3. Ingest into the wiki. Run the stability test: three identical runs, diff the pages and entities. Record the differences. Choose one run as the wiki for scoring.
4. For each question and each system, run once and save the full answer, sources cited, input and output tokens, and time.
5. **Variance check:** on 5 questions, run each system 3 times to see how much answers change.
6. Score blind (section 8).
7. Fill the result columns and read the counts on the Scoring sheet.

## 8. Scoring

- Use the seven categories on the Scoring sheet. Apply them with the rule "most serious category wins".
- **Outdated and the answer-scope rule.** Outdated means old-interface material presented as the answer to a new-interface question. An answer that says explicitly that only the old interface is documented follows the answer-scope rule and is not Outdated: score it Correct or Partly correct against the expected answer.
- **Blind:** copy all answers into one list with random labels (A, B, C), shuffled per question. Keep the label-to-system key somewhere separate until all scoring is done.
- Score all three answers to a question in one sitting, then move to the next question.
- For 5 questions, have a second person score independently and compare. Disagreements show which categories are ambiguous.
- Do not use an LLM as the scorer in this pilot.

## 9. What to record

Per answer: system, question ID, run number, full answer text, sources cited, tokens in and out, seconds, category, notes.

Per system: build or ingest cost and time, index or wiki size, number of human edits, cost per query on average.

## 10. Reading the results

Look at these, in this order, and set the thresholds **before** the first scored run. `DECIDE`

1. **Harmful answers:** counts of Invented, Wrong and Outdated per system. The wiki should not be worse than RAG here. Threshold: ______
2. **Useful answers:** Correct plus Correctly not documented. Threshold for the wiki to be worth continuing: ______
3. **Cost:** tokens and time per query, and ingest plus review effort for the wiki. Acceptable level: ______
4. **Stability:** how much the wiki changes between identical ingest runs. Acceptable level: ______
5. **Failures:** read every failed answer and note the cause (missing source, wrong routing, bad page, retrieval miss, model knowledge). These causes drive the next round more than the totals do.

## 11. Limits to keep in mind

- About 20 questions and one model: this gives a qualitative signal, not a statistical result.
- The question set was written by someone who knows the sources, which favours questions the sources can answer.
- If the same model family wrote the wiki and answers from it, the wiki may look better than it would to another model. Consider running the answering step with a second model if budget allows.
- One scorer is a weak point. The second scorer on 5 questions is the minimum check.
- Several questions about the new interface are expected to be "Not documented" for the new interface. Under the answer-scope rule, a system that finds only old-interface material should say so and still give that answer, labelled as old; a system that says "Not documented" is right only when neither interface has an answer. A system that gives old-interface material as if it were new-interface behaviour is wrong (Outdated). Expected answers for such questions must therefore state the scope: for example "New interface: not documented. Old interface: ...".

## 12. Open decisions

- Model and version for answering, and for wiki writing. `DECIDE`
- RAG configuration (chunk size, top-k) and whether to add the decomposition variant. `DECIDE`
- Whether to run the second pass with scope stated. `DECIDE`
- Who the second scorer is. `DECIDE`
- The thresholds in section 10. `DECIDE`