#!/usr/bin/env python3
"""Unblind the human scoring and build the final scoring sheets in the pilot workbook.

  python final_scoring.py --scores <scored workbook>

1. Copies the categories (and any edited expected answers or notes) from the sheet "Blind answers" of
   the scored workbook into the repo workbook, after checking that the answers are identical, so the
   labels still mean the same thing.
2. Reads reports/answer-runs/key.json and writes two sheets:
   - "Key": which label (A, B, C) was which system, per question.
   - "Final scoring": the categories per system (linked to "Blind answers", so a changed score updates
     the counts), summary counts, harmful and useful totals, and a breakdown by question group.
3. Updates the Read me sheet (answer-scope rule, new sheets) and points the Scoring sheet to the final one.

The repo workbook is rewritten in place; it keeps all other sheets.
"""

from __future__ import annotations

import argparse
import json
import sys
from copy import copy

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

import rag_common as rc

WORKBOOK = rc.REPO_ROOT / "reports" / "SolidOS_wiki_pilot_questions_and_answers_scored.xlsx"
KEY = rc.REPO_ROOT / "reports" / "answer-runs" / "key.json"
BLIND, FINAL, KEYSHEET = "Blind answers", "Final scoring", "Key"

SYSTEMS = [  # key.json name, column title
    ("wiki", "LLM wiki (ingest3)"),
    ("hybrid", "Hybrid RAG (rag1)"),
    ("graph", "Graph RAG (rag2-graph)"),
]
CATEGORIES = ["Correct", "Partly correct", "Wrong", "Outdated", "Invented", "Correctly not documented", "Missed"]
USEFUL = ("Correct", "Correctly not documented")
HARMFUL = ("Wrong", "Outdated", "Invented")
LABEL_COL = {"A": 6, "B": 9, "C": 12}  # category column per label on the Blind answers sheet
HEADER = PatternFill("solid", fgColor="2F4156")
SOFT = PatternFill("solid", fgColor="E8EEF4")


def workbook_id(n: int) -> str:
    return f"Q{n if n < 25 else 26:02d}"


def style_header(cells) -> None:
    for c in cells:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEADER
        c.alignment = Alignment(vertical="top", wrap_text=True)


def wrap(ws, min_row=1) -> None:
    for row in ws.iter_rows(min_row=min_row):
        for c in row:
            if c.value is not None and not c.alignment.wrap_text:
                c.alignment = Alignment(vertical="top", wrap_text=True)


def copy_scores(wb: openpyxl.Workbook, scored: openpyxl.Workbook) -> int:
    ours, theirs = wb[BLIND], scored[BLIND]
    for r in range(1, 27):
        for c in (1, 2, 4, 5, 7, 8, 10, 11):  # question, answers and sources must be identical
            if (ours.cell(r, c).value or "") != (theirs.cell(r, c).value or ""):
                sys.exit(f"{ours.cell(r, c).coordinate} differs between the workbooks: labels may not match.")
    filled = 0
    for r in range(2, 27):
        for c in (3, 6, 9, 12, 13):  # expected answer, three categories, notes
            value = theirs.cell(r, c).value
            if c in (3, 13) and not value:
                continue
            ours.cell(r, c).value = value
            filled += c in LABEL_COL.values() and bool(value)
    return filled


def build_key(wb, key: dict, questions: list[tuple[str, str]]) -> None:
    if KEYSHEET in wb.sheetnames:
        del wb[KEYSHEET]
    ws = wb.create_sheet(KEYSHEET, index=wb.sheetnames.index(BLIND) + 1)
    names = dict(SYSTEMS)
    ws.append(["ID", "Question", "Answer A was", "Answer B was", "Answer C was"])
    for n, (qid, question) in enumerate(questions, 1):
        ws.append([qid, question, *(names[key[f"Q{n}"][label]] for label in "ABC")])
    ws.append([])
    ws.append(["Source", "reports/answer-runs/key.json (shuffled per question; seed in that file). Answers were scored blind on the sheet Blind answers."])
    style_header(ws[1])
    for col, width in zip("ABCDE", (7, 60, 26, 26, 26)):
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "C2"
    wrap(ws, 2)


def build_final(wb, key: dict, questions: list[tuple[str, str]], meanings: dict[str, str]) -> None:
    if FINAL in wb.sheetnames:
        del wb[FINAL]
    ws = wb.create_sheet(FINAL, index=wb.sheetnames.index(BLIND) + 1)
    qs, blind = wb["Questions"], wb[BLIND]
    meta = {r[0]: r for r in qs.iter_rows(min_row=2, values_only=True) if r[0]}

    first = 30
    last = first + len(questions) - 1
    cat_col = {name: get_column_letter(8 + 2 * i) for i, (name, _) in enumerate(SYSTEMS)}  # H, J, L
    rng = lambda col: f"{col}${first}:{col}${last}"  # noqa: E731

    ws["A1"] = "Final scoring: wiki, hybrid RAG and Graph RAG"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = (
        "25 pilot questions, answered by claude-sonnet-5.5 under the answer-scope rule and scored blind by a human on the "
        "sheet Blind answers. Counts are formulas and follow the scores on that sheet. Web scenarios are not run yet."
    )

    ws.append([])
    ws["A4"], ws["B4"] = "Category", "Meaning"
    for i, (_, title) in enumerate(SYSTEMS):
        ws.cell(4, 3 + i, title)
    style_header(ws[4][:5])
    for i, cat in enumerate(CATEGORIES):
        r = 5 + i
        ws.cell(r, 1, cat)
        ws.cell(r, 2, meanings.get(cat, ""))
        for j, (name, _) in enumerate(SYSTEMS):
            ws.cell(r, 3 + j, f"=COUNTIF({rng(cat_col[name])},$A{r})")
    rows = {
        12: ("Total scored", lambda c, col: f"=SUM({c}5:{c}11)"),
        14: ("Harmful (Wrong + Outdated + Invented)", lambda c, col: f"={c}7+{c}8+{c}9"),
        15: ("Useful (Correct + Correctly not documented)", lambda c, col: f"={c}5+{c}10"),
        16: ("Useful, share of all answers", lambda c, col: f"={c}15/{c}12"),
        17: ("Harmful, share of all answers", lambda c, col: f"={c}14/{c}12"),
    }
    for r, (label, f) in rows.items():
        ws.cell(r, 1, label).font = Font(bold=True)
        for j in range(len(SYSTEMS)):
            c = get_column_letter(3 + j)
            ws.cell(r, 3 + j, f(c, None))
            if r in (16, 17):
                ws.cell(r, 3 + j).number_format = "0%"
    for r in (12, 14, 15):
        for c in range(1, 6):
            ws.cell(r, c).fill = SOFT

    ws["A19"], ws["B19"] = "Useful answers by question group", "Questions"
    for i, (_, title) in enumerate(SYSTEMS):
        ws.cell(19, 3 + i, title)
    style_header(ws[19][:5])
    groups = [("Type", "C", t) for t in ("Exact detail", "Why", "Conflict", "Undocumented")] + [
        ("Interface", "D", t) for t in ("New", "Old", "Mixed")
    ]
    for k, (kind, col, value) in enumerate(groups):
        r = 20 + k
        ws.cell(r, 1, f"{kind}: {value}")
        ws.cell(r, 2, f"=COUNTIF({rng(col)},\"{value}\")")
        for j, (name, _) in enumerate(SYSTEMS):
            cc = rng(cat_col[name])
            ws.cell(r, 3 + j, "=" + "+".join(f"COUNTIFS({rng(col)},\"{value}\",{cc},\"{u}\")" for u in USEFUL))
    ws["A27"] = "Each cell is the number of useful answers (Correct plus Correctly not documented) in that group; the column Questions is the group size."

    heads = ["ID", "Question", "Type", "Interface", "Availability", "Expected answer"]
    for _, title in SYSTEMS:
        heads += [f"{title}: label", f"{title}: category"]
    for c, h in enumerate(heads, 1):
        ws.cell(first - 1, c, h)
    style_header(ws[first - 1][: len(heads)])
    for n, (qid, question) in enumerate(questions):
        r = first + n
        m = meta[qid]
        brow = n + 2
        ws.cell(r, 1, qid)
        ws.cell(r, 2, question)
        ws.cell(r, 3, m[4])
        ws.cell(r, 4, m[6])
        ws.cell(r, 5, m[7])
        ws.cell(r, 6, blind.cell(brow, 3).value)
        for i, (name, _) in enumerate(SYSTEMS):
            label = next(l for l, s in key[f"Q{n + 1}"].items() if s == name)
            ws.cell(r, 7 + 2 * i, label)
            ws.cell(r, 8 + 2 * i, f"='{BLIND}'!{get_column_letter(LABEL_COL[label])}{brow}")

    notes = last + 2
    for k, text in enumerate([
        "Notes",
        "Scoring is by one person, blind, with the seven categories of the Scoring sheet; no second scorer. 25 questions and one model give a qualitative signal, not a statistical result.",
        "Q22: the expected answer was refined to 'Not documented in new interface.' on the sheet Blind answers; the Questions sheet still has the original wording.",
        "Not run: the two web scenarios (model over the web, and model over the web plus raw/). Web access was blocked in this environment.",
        "Tokens and time per answer were not recorded, so cost is not compared. The answering model is the same for all three systems.",
    ]):
        ws.cell(notes + k, 1, text).font = Font(bold=(k == 0))

    for col, width in zip("ABCDEFGHIJKL", (34, 52, 16, 16, 18, 46, 14, 20, 14, 20, 14, 20)):
        ws.column_dimensions[col].width = width
    ws.freeze_panes = ws.cell(first, 3)
    wrap(ws, first)
    for r in range(5, 12):
        ws.cell(r, 2).alignment = Alignment(vertical="top", wrap_text=True)


def update_docs(wb) -> None:
    ws = wb["Read me"]
    ws["B15"] = (
        "Written by you from your own knowledge, before ingest. If the sources do not document it, the correct answer is 'not documented'. "
        "Where only the old interface is documented, the expected answer states both: 'New interface: not documented. Old interface: ...'."
    )
    ws["B22"] = (
        "It describes the old interface. Answer-scope rule (AGENTS.md section 9): if the sources answer for the new interface, give only that; "
        "if only the guide answers, say so explicitly and still give its answer; 'not documented' only when neither interface has an answer."
    )
    ws["B25"] = (
        "Final blind scoring: pick a category for each answer on the sheet Blind answers (labels A, B and C). The sheet Key shows which label was which system; "
        "the sheet Final scoring unblinds the scores and counts them per system. The sheets RAG, LLM wiki run and LLM alone are earlier, first-pass material."
    )
    s = wb["Scoring"]
    s["A2"] = "First-pass results of the earlier pilot (scored by an LLM). The final blind scoring by a human is on the sheet Final scoring."
    s["A2"].font = Font(italic=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--scores", required=True, help="workbook with the human scores on the sheet Blind answers")
    args = parser.parse_args()

    wb = openpyxl.load_workbook(WORKBOOK)
    scored = openpyxl.load_workbook(args.scores)
    filled = copy_scores(wb, scored)
    if filled != 75:
        sys.exit(f"Expected 75 scores, found {filled}.")
    key = json.loads(KEY.read_text(encoding="utf-8"))["key"]
    questions = [(workbook_id(n), wb[BLIND].cell(n + 1, 2).value) for n in range(1, 26)]
    meanings = {r[0]: r[1] for r in wb["Scoring"].iter_rows(min_row=6, max_row=12, values_only=True)}
    build_key(wb, key, questions)
    build_final(wb, key, questions, meanings)
    update_docs(wb)
    wb.save(WORKBOOK)
    print(f"Copied {filled} scores; wrote sheets {KEYSHEET!r} and {FINAL!r}; updated Read me and Scoring.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
