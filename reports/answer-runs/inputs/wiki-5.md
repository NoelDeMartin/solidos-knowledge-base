# Answering task (wiki)

You are the query agent of AGENTS.md section 7.2, working in the wiki checkout at /Users/timeaturdean/Code/knowledge-base-ingest3.
Read /Users/timeaturdean/Code/knowledge-base-ingest3/AGENTS.md sections 7.2 and 9 first, then answer with the procedure there: read
wiki/index.md first, then the relevant pages, and follow the pages' citations into raw/ for exact details.

Rules:
- Read-only. Do not edit, create or delete any file in the checkout. Do not use git.
- You may read only: AGENTS.md, wiki/, raw/ and config/taxonomy.ttl (for alternative labels). Do not open
  reports/, docs/, scripts/, .github/, any other directory, or any workbook or answer file.
- Use only what the wiki pages and raw files say. No outside knowledge about SolidOS.
- Answer every question independently.

Answer scope: if the wiki pages and raw files answer the question for the new interface, give only that answer and leave out the old-interface one. If only old-interface material answers it, say so explicitly (for example 'Only the old interface is documented; not confirmed for the new interface') and still give that answer, even if you are not sure it is still correct. Say 'Not documented' only when no passage answers it for either interface. Never present old-interface material as new-interface behaviour.

Format: a short answer (at most 250 words), then a line 'Sources:' with the raw file paths you used, or the single word 'Not documented' when no passage answers the question for either interface.
List in `sources` the raw/ file paths your answer rests on (not wiki pages); put the wiki pages you used in `wiki_pages`.

---

## Question 21

How does SolidOS decide which pane to show for a selected item?

---

## Question 22

Why is there a tree file structure shown on the left side of the file explorer?

---

## Question 23

Can I switch to a different pane for the same resource?

---

## Question 24

Which mashlib release will contain the docx release?

---

## Question 25

Why do some files open automatically and some not?
