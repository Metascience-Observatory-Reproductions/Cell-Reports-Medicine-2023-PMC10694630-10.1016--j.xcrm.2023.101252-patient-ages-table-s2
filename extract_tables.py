"""Transcribe Table S2 (44 patients) and Table S1 (273 patients) into CSV.

Reads the paper's supplementary files from sources/ (download them first; see README):
  sources/mmc1.pdf   Document S1, Table S2 on pages 13-14
  sources/mmc7.pdf   Document S2 (article plus supplemental information), Table S2 on pages 31-32
  sources/mmc2.xlsx  Table S1
Writes table_s2.csv and table_s1.csv, and checks that the two printings of Table S2 are identical.
"""

import csv
import sys
from pathlib import Path

import fitz  # PyMuPDF

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
COLUMNS = ["No.", "Gender", "Age", "R TEG (4-9)", "R PA (3-7)", "K TEG (1-3)", "K PA (1.1-3.9)",
           "Angle TEG (53-72)", "Angle PA (53-71)", "MA TEG (50-70)", "MBSA PA (5.6-10.7)",
           "LY30 TEG (0-8)", "LY30 PA (0-10.1)", "Classification"]


def table_s2(pdf, pages):
    doc = fitz.open(pdf)
    tokens = []
    for p in pages:
        tokens += [t.strip() for t in doc[p - 1].get_text().split("\n") if t.strip()]
    rows, i = [], 0
    while i < len(tokens):
        if tokens[i].startswith("Patient "):
            rows.append(tokens[i:i + 14])
            i += 14
        else:
            i += 1
    return rows


s2 = table_s2(SRC / "mmc1.pdf", [13, 14])
s2_mmc7 = table_s2(SRC / "mmc7.pdf", [31, 32])
assert len(s2) == 44 and [r[0] for r in s2] == [f"Patient {k}" for k in range(1, 45)]
print(f"Table S2: {len(s2)} rows from mmc1.pdf pages 13-14; "
      f"mmc7.pdf pages 31-32 identical: {s2 == s2_mmc7}")
with open(HERE / "table_s2.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(COLUMNS)
    w.writerows(s2)

import openpyxl  # noqa: E402

ws = openpyxl.load_workbook(SRC / "mmc2.xlsx", data_only=True).active
s1 = [list(r[:14]) for r in ws.iter_rows(values_only=True) if r[0] and str(r[0]).startswith("Patient")]
assert len(s1) == 273
print(f"Table S1: {len(s1)} rows from mmc2.xlsx")
with open(HERE / "table_s1.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(COLUMNS)
    w.writerows(s1)
sys.exit(0 if s2 == s2_mmc7 else 1)
