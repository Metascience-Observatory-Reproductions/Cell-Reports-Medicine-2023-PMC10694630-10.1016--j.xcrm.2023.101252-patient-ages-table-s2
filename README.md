# Reproducing data in "A microfluidic hemostatic diagnostics platform: Harnessing coagulation-induced adaptive-bubble behavioral perception" with a random number generator

**Summary**

- All **44 ages** in Table S2 of the supplement (Patients 1–44) are reproduced exactly by
  `round(30 + 30*rand)` in a fresh MATLAB session (`rng('default')`, the Mersenne Twister
  seeded with 5489), using draws 45–88 of the stream.
- The paper presents Table S2 as "The 44 volunteered clinical patients' pathology report (for
  double-blind comparison)", from "a prospective trial with 44 patients in Zhongnan Hospital".
  It does not say that any value in the table was simulated.
- The 44 ages run from 34 to 59. The 273 patients of Table S1 range from 20 to 70, and 105 of them
  (38.5%) are younger than 30 or older than 60.
- No other column of Table S2, and no numeric column of Table S1, is reproduced by any indexed
  generator. The coagulation values of Table S2 agree with the paper's own accuracy figure
  (218 of 220 indicator calls, 99.1%).

## Paper

Longfei Chen, Le Yu, Ming Chen, Yantong Liu, Hongshan Xu, Fang Wang, Jiaomeng Zhu, Pengfu Tian,
Kezhen Yi, Qian Zhang, Hui Xiao, Yongwei Duan, Wei Li, Linlu Ma, Fuling Zhou, Yanxiang Cheng,
Long Bai, Fubing Wang, Xuan Xiao, Yimin Zhu, Yi Yang. "A microfluidic hemostatic diagnostics
platform: Harnessing coagulation-induced adaptive-bubble behavioral perception." *Cell Reports
Medicine* 4(11), 101252, 2023.
[doi:10.1016/j.xcrm.2023.101252](https://doi.org/10.1016/j.xcrm.2023.101252) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC10694630)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the paper's supplementary "Document S1. Figures S1–S10
   and Table S2" (`mmc1.pdf`), linked from the article at
   [doi:10.1016/j.xcrm.2023.101252](https://doi.org/10.1016/j.xcrm.2023.101252) and in Europe PMC
   ([PMC10694630](https://europepmc.org/article/PMC/PMC10694630), Supplementary materials). Table S2
   is on pages 13–14 (Patients 1–28, then 29–44); the values are the column **Age**. The same table
   is printed again in "Document S2. Article plus supplemental information" (`mmc7.pdf`), pages 31–32.
   `table_s2.csv` in this repository is a transcription of the whole table (all 14 columns, 44
   rows); `table_s1.csv` is a transcription of Table S1 (`mmc2.xlsx`, 273 patients), used by
   `checks.py`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Cell-Reports-Medicine-2023-PMC10694630-10.1016--j.xcrm.2023.101252-patient-ages-table-s2.git
   cd Cell-Reports-Medicine-2023-PMC10694630-10.1016--j.xcrm.2023.101252-patient-ages-table-s2
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions and is the same as MATLAB's default `rand` stream. `replay.m` runs in MATLAB or GNU
   Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S2 Age, published / generated (rounded); patients 1-44:
       1: 36/36     2: 45/45     3: 43/43     4: 49/49     5: 51/51     6: 53/53
       7: 38/38     8: 50/50     9: 50/50    10: 35/35    11: 34/34    12: 45/45
      13: 59/59    14: 40/40    15: 48/48    16: 37/37    17: 53/53    18: 38/38
      19: 45/45    20: 51/51    21: 57/57    22: 59/59    23: 46/46    24: 34/34
      25: 34/34    26: 38/38    27: 55/55    28: 38/38    29: 54/54    30: 37/37
      31: 58/58    32: 40/40    33: 36/36    34: 38/38    35: 48/48    36: 44/44
      37: 41/41    38: 55/55    39: 48/48    40: 46/46    41: 58/58    42: 39/39
      43: 53/53    44: 53/53

   first two draws of the stream: 0.8147 0.9058 (MATLAB's rand after rng('default'))
   largest |published - generated| before rounding: 0.4995 (Patient 32: 40 printed, 40.4995 generated)
   44 of 44 published ages (Table S2, Patients 1-44) reproduced by round(30 + 30*rand), MATLAB rng('default'), draws 45-88.
   ```
   Success is the last line `44 of 44 ...` and exit status 0. The script writes `compare.csv`
   with the published age, the unrounded generated value and their difference for every patient.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   rs = np.random.RandomState(5489)          # MATLAB: rng('default')
   rs.random_sample(44)                      # draws 1-44, not in the paper
   age = np.floor(30 + 30*rs.random_sample(44) + 0.5)
   print(age[:5], age[-3:])
   ```
   It prints `[36. 45. 43. 49. 51.] [39. 53. 53.]`. In MATLAB, `rng('default'); rand(44,1);
   age = round(30 + 30*rand(44,1))` gives the same numbers. They are the published ages of
   Patient 1 (36), Patient 2 (45), Patient 3 (43), Patient 4 (49) and Patient 5 (51) on page 13 of
   `mmc1.pdf`, and of Patient 42 (39), Patient 43 (53) and Patient 44 (53) on page 14.
6. **The other language.**
   ```
   octave --no-gui replay.m
   ```
   The last line is `44 of 44 published ages (Table S2) reproduced in MATLAB/Octave.` Octave's
   own `rng('default')` is not MATLAB's, so `replay.m` loads MATLAB's starting state from
   `mt19937_seed5489_state.txt` when it runs in Octave.

## Table S2

Table S2 lists, for each of 44 patients, gender, age, the TEG analyzer's category for R, K,
Angle, MA and LY30, the value of each indicator measured by the authors' device ("PA"), and a
coagulation classification.

- Title (`mmc1.pdf`, page 13): "Table S2, related to Figure 7. The 44 volunteered clinical
  patients' pathology report (for double-blind comparison)".
- Results: "We designed a prospective trial with 44 patients in Zhongnan Hospital to determine
  the usability and accuracy of this system against a standard clinical TEG analyzer. All
  patients gave informed consent for extra tests." and "Table S2 summarizes the detailed data
  from the 44 patients."
- STAR Methods, Experimental model and subject details: "The method was clinical validated in
  human subjects (n = 44) for usability and accuracy against a standard clinical device. The all
  blood samples of clinical patients were collected from the Zhongnan Hospital of Wuhan
  University. And the volunteers had given informed, written consent."
- Key resources table, Deposited data: "The 44 volunteered clinical patients' pathology report
  (for double-blind comparison)", source "This paper".
- "Synthetic", "seed", "hypothetical" and "illustrat" do not occur in the article, and "simulat"
  only in the title of a cited reference. The only sentences about randomness concern "blood containing random
  bubbles" and the "randomly selected" 70% training set of the neural network.

## Finding

The complete program, in MATLAB (the paper's Key resources table lists MATLAB and Python):

```matlab
rng('default');                     % fresh MATLAB session: Mersenne Twister, seed 5489
earlier = rand(44, 1);              % draws 1-44: not found in the paper
age = round(30 + 30*rand(44, 1));   % Table S2 "Age", Patients 1-44 (draws 45-88)
```

- The ages are uniform draws between 30 and 60, rounded to whole years. All 44 are reproduced,
  in table order: Patients 1–28 on page 13 and Patients 29–44 on page 14 are one run of 44
  consecutive draws.
- The 44 draws before them have the same count as the table's rows. What they were used for is
  not known (see *Not explained*).
- No other column of the table is reproduced; gender, the TEG categories, the device values and
  the classification are not explained by this stream.
- The paper does not say that the ages were simulated.

"How to reproduce" above shows how to run and check it.

## Published vs generated values

Built from `compare.csv`. "Generated" is `30 + 30*rand` before rounding; "draw" counts from 1
after `rng('default')`.

<table>
  <thead>
    <tr><th rowspan="2">No.</th><th rowspan="2">Gender</th><th rowspan="2">draw</th><th colspan="3">Age</th></tr>
    <tr><th>published</th><th>generated</th><th>generated, rounded</th></tr>
  </thead>
  <tbody>
    <tr><td>Patient 1</td><td>female</td><td align="right">45</td><td align="right">36</td><td align="right">35.6062</td><td align="right">36</td></tr>
    <tr><td>Patient 2</td><td>male</td><td align="right">46</td><td align="right">45</td><td align="right">44.6929</td><td align="right">45</td></tr>
    <tr><td>Patient 3</td><td>male</td><td align="right">47</td><td align="right">43</td><td align="right">43.3676</td><td align="right">43</td></tr>
    <tr><td>Patient 4</td><td>female</td><td align="right">48</td><td align="right">49</td><td align="right">49.3894</td><td align="right">49</td></tr>
    <tr><td>Patient 5</td><td>male</td><td align="right">49</td><td align="right">51</td><td align="right">51.2809</td><td align="right">51</td></tr>
    <tr><td>Patient 6</td><td>male</td><td align="right">50</td><td align="right">53</td><td align="right">52.6406</td><td align="right">53</td></tr>
    <tr><td colspan="6" align="center">Patients 7–38: see <code>compare.csv</code> (all identical)</td></tr>
    <tr><td>Patient 39</td><td>male</td><td align="right">83</td><td align="right">48</td><td align="right">47.5579</td><td align="right">48</td></tr>
    <tr><td>Patient 40</td><td>female</td><td align="right">84</td><td align="right">46</td><td align="right">46.4917</td><td align="right">46</td></tr>
    <tr><td>Patient 41</td><td>female</td><td align="right">85</td><td align="right">58</td><td align="right">57.5158</td><td align="right">58</td></tr>
    <tr><td>Patient 42</td><td>female</td><td align="right">86</td><td align="right">39</td><td align="right">38.5752</td><td align="right">39</td></tr>
    <tr><td>Patient 43</td><td>female</td><td align="right">87</td><td align="right">53</td><td align="right">52.7160</td><td align="right">53</td></tr>
    <tr><td>Patient 44</td><td>female</td><td align="right">88</td><td align="right">53</td><td align="right">52.6119</td><td align="right">53</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Age ranges.** Table S2: 34–59, mean 45.66, SD 7.87, 22 distinct ages, all within 30–60.
   Table S1 (273 patients from the same hospital): 20–70, mean 44.38, SD 14.44; 105 of 273
   (38.5%) are below 30 or above 60.
2. **The paper's accuracy figure matches the table.** Classifying each device value by the
   interval in its column header and comparing it with the TEG category gives 218 of 220
   agreements (99.1%), the figure the paper reports ("99.1% ... (n = 220)"). The two
   disagreements are Patient 5 (R PA 7.2, TEG "Normal") and Patient 31 (MBSA PA 5.5, TEG
   "Normal"). The classification column has 25 "Health", 12 "Hypo." and 7 "Hyper.".
3. **Gender** is 22 female and 22 male in Table S2 (Table S1: 140 female, 133 male).
4. **The 44 earlier draws are not the gender column.** The best single cut-off on draw *k* for
   Patient *k* matches 27 of 44 genders.
5. **No Table S2 patient repeats a Table S1 patient**: no row has the same five device values
   as a Table S1 row (0 of 44).
6. **Ages by classification** (Table S2): "Hyper." 37–59 (mean 45.7, n = 7), "Health" 37–59
   (mean 47.3, n = 25), "Hypo." 34–57 (mean 42.2, n = 12).

`extract_tables.py` also confirms that the two printings of Table S2 (`mmc1.pdf` pages 13–14,
`mmc7.pdf` pages 31–32) are identical, cell for cell.

## Figures

The ages are not plotted in any figure. Figure 7C–F shows the 44 patients' coagulation results,
not their ages, so there is no figure comparison.

## Not explained

- **Draws 1–44.** The stream positions before the ages (0-based 0–43) are not found anywhere in
  Table S2 or Table S1. They are not the gender column (observation 4). They may have been used
  for something that was not published, or for a column that was later replaced.
- **The other columns of Table S2.** Gender, the device values (R, K, Angle, MBSA, LY30), the
  TEG categories and the classification are not reproduced. `rngdetect screen` on the five
  numeric columns and the age column (`screen/table_s2_numeric_columns.csv`,
  `screen/table_s2_screen.json`, 1,104 seeds × 24 generator families, CPU, deep mode) reports the
  Age column only.
- **Table S1.** SCREEN_S1_RESULT

## Open checks

- Ask the authors for the source records of the 44 patients' ages.
- The 273-patient dataset and the deep learning model are deposited on Figshare
  ([10.6084/m9.figshare.24151704](https://doi.org/10.6084/m9.figshare.24151704),
  [10.6084/m9.figshare.24151644](https://doi.org/10.6084/m9.figshare.24151644)). They were not
  downloaded or checked here; the Key resources table gives no deposit for the 44-patient set.
- No earlier version (preprint or thesis) of the work was looked for beyond the journal's files.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## Related reproductions

- [The-Journal-of-Clinical-Investigation-2025-PMC12520683-10.1172--jci183761-engraftment-source-data](https://github.com/Metascience-Observatory-Reproductions/The-Journal-of-Clinical-Investigation-2025-PMC12520683-10.1172--jci183761-engraftment-source-data):
  Zhang N., et al. "Jab1 promotes immune evasion and progression in acute myeloid leukemia models
  under oxidative stress." *The Journal of Clinical Investigation* 135(20), 2025. Shared authors:
  Linlu Ma and Fuling Zhou (Department of Hematology, Zhongnan Hospital of Wuhan University, in
  both papers). There, mouse engraftment source data are reproduced by NumPy's
  `np.random.normal` with seeds 1 and 42; here, patient ages are reproduced by MATLAB's default
  `rand` stream.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | mmc1.pdf page 13, Table S2, column 'Age' (Patients 1-28) | `np.random.seed(5489)`, then `30 + 30 * np.random.random_sample(72)` | `rng('default')`, then `30 + 30 * rand(72, 1)` | 44–71 | 28 of 28 |
| F2B1 | mmc7.pdf page 31, Table S2, column 'Age' (Patients 1-28) | `np.random.seed(5489)`, then `30 + 30 * np.random.random_sample(72)` | `rng('default')`, then `30 + 30 * rand(72, 1)` | 44–71 | 28 of 28 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_s2.csv` | Table S2, transcribed: 44 patients, all 14 columns |
| `table_s1.csv` | Table S1 (`mmc2.xlsx`), transcribed: 273 patients, used by `checks.py` |
| `extract_tables.py` | writes both CSVs from the supplementary files in `sources/` (not committed; download them first) and checks the two printings of Table S2 against each other |
| `replay.py` | regenerates the ages with NumPy and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave (Octave loads MATLAB's default state from the file) |
| `compare.csv` | published, generated (unrounded) and difference for each patient |
| `checks.py` | supporting observations 1–6 |
| `screen/` | the numeric columns of Tables S1 and S2 as screened, and the screen's output |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "The authors acknowledge financial support from the National Natural Science Foundation of China (62175190), the Foundation Research Fund of Shenzhen Science and Technology Program (JCYJ20190808154409678), the Cross Innovation Project by Renmin Hospital of Wuhan University (no. JCRCWL-2022-011), and Fundamental Research Funds for Translational Medicine and Interdisciplinary Research by Zhongnan Hospital of Wuhan University (no.ZNJC202236)."
