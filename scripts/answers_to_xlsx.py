#!/usr/bin/env python3
"""Add the blind answer sheet to the pilot workbook (reports/SolidOS_wiki_pilot_questions_and_answers_scored.xlsx).

The sheet "Blind answers" lists, per question, the expected answer and the answers (A, B, C, ...) with
no system names, plus a category cell for each answer. It is built from reports/answer-runs/blind-answers.md
only; the label key (key.json) is never read here.

Question numbers in blind-answers.md run 1 to 25; the workbook skips Q25, so number 25 is workbook ID Q26.
"""

from __future__ import annotations

import re
import sys

import openpyxl
import openpyxl.utils
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

import rag_common as rc

WORKBOOK = rc.REPO_ROOT / "reports" / "SolidOS_wiki_pilot_questions_and_answers_scored.xlsx"
BLIND_MD = rc.REPO_ROOT / "reports" / "answer-runs" / "blind-answers.md"
SHEET = "Blind answers"
LABELS = "ABC"
CATEGORIES = ["Correct", "Partly correct", "Wrong", "Outdated", "Invented", "Correctly not documented", "Missed"]


def workbook_id(n: int) -> str:
    return f"Q{n if n < 25 else 26:02d}"


def parse_blind(text: str) -> dict[int, dict]:
    items: dict[int, dict] = {}
    for block in re.split(r"\n---\n", text)[1:]:
        head = re.match(r"\s*## Q(\d+)\. (.+)", block)
        if not head:
            continue
        item = {"question": head.group(2).strip()}
        for label in LABELS:
            m = re.search(
                rf"\*\*Answer {label}\*\*\n\n(.*?)\n\nSources cited: (.*?)(?=\n\n\*\*Answer|\Z)", block, re.S
            )
            item[label] = (m.group(1).strip(), m.group(2).strip()) if m else ("", "")
        items[int(head.group(1))] = item
    return items


def main() -> int:
    items = parse_blind(BLIND_MD.read_text(encoding="utf-8"))
    if len(items) != 25:
        sys.exit(f"Expected 25 questions in {BLIND_MD}, found {len(items)}.")

    wb = openpyxl.load_workbook(WORKBOOK)
    if SHEET in wb.sheetnames:
        old = wb[SHEET]
        headers_old = [c.value for c in old[1]]
        scored_cols = [i for i, h in enumerate(headers_old, 1) if str(h).startswith("Category") or h == "Notes"]
        if any(old.cell(r, c).value for r in range(2, old.max_row + 1) for c in scored_cols):
            sys.exit(f"Sheet {SHEET!r} already has scores or notes; rename it before rebuilding.")
        del wb[SHEET]
    expected = {row[0]: (row[1], row[3]) for row in wb["Questions"].iter_rows(min_row=2, values_only=True) if row[0]}

    ws = wb.create_sheet(SHEET, index=wb.sheetnames.index("Questions") + 1)
    headers = ["ID", "Question", "Expected answer"]
    for label in LABELS:
        headers += [f"Answer {label}", f"Sources {label}", f"Category {label}"]
    headers.append("Notes")
    ws.append(headers)
    for n in range(1, 26):
        qid = workbook_id(n)
        question, answer = expected[qid]
        if question != items[n]["question"]:
            sys.exit(f"Question text for {qid} differs between the workbook and blind-answers.md.")
        row = [qid, question, answer]
        for label in LABELS:
            row += [*items[n][label], None]
        ws.append([*row, None])
    header_fill = PatternFill("solid", fgColor="2F4156")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(vertical="top", wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    widths = [7, 45, 45] + [60, 34, 16] * len(LABELS) + [30]
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = width
    ws.freeze_panes = "D2"

    validation = DataValidation(type="list", formula1='"' + ",".join(CATEGORIES) + '"', allow_blank=True)
    ws.add_data_validation(validation)
    for i, label in enumerate(LABELS):
        col = openpyxl.utils.get_column_letter(6 + 3 * i)
        validation.add(f"{col}2:{col}26")
    wb.save(WORKBOOK)
    print(f"Added sheet {SHEET!r} with 25 questions to {WORKBOOK.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
