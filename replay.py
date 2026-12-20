"""Regenerate the Age column of Table S2 (Chen et al., Cell Reports Medicine 2023) with NumPy.

MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
with 5489; its rand() doubles are the same as NumPy's legacy RandomState(5489).random_sample().
The ages of Patients 1-44 are round(30 + 30*u) for draws 45-88 of that stream (0-based positions
44-87). Writes compare.csv and exits non-zero unless every age is reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rs = np.random.RandomState(5489)          # MATLAB: rng('default')
earlier = rs.random_sample(44)            # draws 1-44 (positions 0-43): not found in the paper
u = rs.random_sample(44)                  # draws 45-88 (positions 44-87)
age_raw = 30 + 30 * u                     # uniform on [30, 60)
age = np.floor(age_raw + 0.5)             # MATLAB round(); no value is at a .5 tie

rows = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
out, ok = [], 0
print("Table S2 Age, published / generated (rounded); patients 1-44:")
line = []
for r, g, gr in zip(rows, age_raw, age):
    pub = float(r["Age"])
    d = pub - float(g)
    hit = pub == gr
    ok += hit
    out.append({"No.": r["No."], "Gender": r["Gender"], "stream_position": 44 + len(out),
                "Age_published": r["Age"], "Age_generated": repr(float(g)),
                "Age_diff": "0" if d == 0 else f"{d:.2e}"})
    line.append(f"{r['No.'][8:]:>3}: {r['Age']}/{int(gr)}" + ("" if hit else " MISMATCH"))
    if len(line) == 6 or len(out) == len(rows):
        print("  " + "   ".join(line))
        line = []

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\nfirst two draws of the stream: {earlier[0]:.4f} {earlier[1]:.4f} (MATLAB's rand after rng('default'))")
gap = np.abs(np.array([float(r["Age"]) for r in rows]) - age_raw)
k = int(np.argmax(gap))
print(f"largest |published - generated| before rounding: {gap[k]:.4f} "
      f"({rows[k]['No.']}: {rows[k]['Age']} printed, {age_raw[k]:.4f} generated)")
print(f"{ok} of {len(rows)} published ages (Table S2, Patients 1-44) reproduced by "
      f"round(30 + 30*rand), MATLAB rng('default'), draws 45-88.")
sys.exit(0 if ok == len(rows) == 44 else 1)
