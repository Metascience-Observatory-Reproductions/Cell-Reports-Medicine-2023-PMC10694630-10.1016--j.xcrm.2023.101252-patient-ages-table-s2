"""Consistency checks on Table S2 (44 patients) and Table S1 (273 patients); no generator needed
except observation 4, which uses the same seed-5489 stream as replay.py."""

import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
s2 = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
s1 = list(csv.DictReader(open(HERE / "table_s1.csv", encoding="utf-8")))
a2 = np.array([int(r["Age"]) for r in s2])
a1 = np.array([int(r["Age"]) for r in s1])

print("1. Age ranges.")
print(f"   Table S2 (n = {len(a2)}): {a2.min()}-{a2.max()}, mean {a2.mean():.2f}, SD {a2.std(ddof=1):.2f}, "
      f"{len(set(a2))} distinct ages; all within 30-60: {bool(((a2 >= 30) & (a2 <= 60)).all())}")
print(f"   Table S1 (n = {len(a1)}): {a1.min()}-{a1.max()}, mean {a1.mean():.2f}, SD {a1.std(ddof=1):.2f}; "
      f"{int(((a1 < 30) | (a1 > 60)).sum())} of {len(a1)} ({100 * ((a1 < 30) | (a1 > 60)).mean():.1f}%) "
      f"are below 30 or above 60")

print("2. The paper's indicator accuracy, recomputed from Table S2.")
# Each PA value classified by the PA interval in its column header, compared with the TEG category.
pairs = [("R TEG (4-9)", "R PA (3-7)", 3, 7), ("K TEG (1-3)", "K PA (1.1-3.9)", 1.1, 3.9),
         ("Angle TEG (53-72)", "Angle PA (53-71)", 53, 71), ("MA TEG (50-70)", "MBSA PA (5.6-10.7)", 5.6, 10.7),
         ("LY30 TEG (0-8)", "LY30 PA (0-10.1)", 0, 10.1)]
agree, n, off = 0, 0, []
for r in s2:
    for teg, pa, lo, hi in pairs:
        v = float(r[pa])
        cat = "Low" if v < lo else ("Exceeded" if v > hi else "Normal")
        n += 1
        if cat == r[teg]:
            agree += 1
        else:
            off.append(f"{r['No.']} {pa} = {v} ({cat}; TEG {r[teg]})")
print(f"   {agree} of {n} indicator calls agree ({100 * agree / n:.1f}%); the paper reports 99.1% (n = 220).")
print(f"   Disagreements: {'; '.join(off)}")
print(f"   Classification counts: {dict(Counter(r['Classification'] for r in s2))}")

print("3. Gender.")
print(f"   Table S2: {dict(Counter(r['Gender'] for r in s2))}; Table S1: {dict(Counter(r['Gender'] for r in s1))}")

print("4. The 44 draws before the ages (positions 0-43) do not give the Gender column.")
u = np.random.RandomState(5489).random_sample(44)
male = np.array([r["Gender"] == "male" for r in s2])
best = max(max(((u < t) == male).sum(), ((u >= t) == male).sum()) for t in np.linspace(0, 1, 1001))
print(f"   Best single cut-off on draw k for patient k matches {best} of 44 genders (44 needed).")
print(f"   Mean draw for male rows {u[male].mean():.3f}, for female rows {u[~male].mean():.3f}.")

print("5. No Table S2 patient repeats a Table S1 patient.")
num = [c for c in s2[0] if "PA" in c]
key = lambda r: tuple(round(float(r[c]), 1) for c in num) + (int(r["Age"]),)
k1 = Counter(key(r) for r in s1)
print(f"   Table S2 rows whose Age and five PA values equal a Table S1 row: {sum(key(r) in k1 for r in s2)} of 44.")
key_pa = lambda r: tuple(round(float(r[c]), 1) for c in num)
k1pa = {key_pa(r) for r in s1}
print(f"   ... five PA values only: {sum(key_pa(r) in k1pa for r in s2)} of 44.")

print("6. Ages by classification in Table S2.")
for c in ("Hyper.", "Health", "Hypo."):
    a = np.array([int(r["Age"]) for r in s2 if r["Classification"] == c])
    print(f"   {c:7s} n = {len(a):2d}, ages {a.min()}-{a.max()}, mean {a.mean():.1f}")
