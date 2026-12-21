# Reproducing data in "A three-metabolite microbiota-associated signature for early risk stratification of gestational diabetes mellitus" with a random number generator

**Summary**

- 19 of the 20 P-values in Supplementary Table 2 ("Clinical Characteristics of Independent Cohort 2", in Supplementary Material 6) are reproduced exactly, to the 3 printed decimals, by NumPy's legacy generator: `np.random.seed(42)`, then `0.01 + 0.98 * u` for uniform draws 80 to 99, one draw per row in table order.
- The one row that does not reproduce is BMI (published 0.068; draw 84 gives 0.315). The draws on either side of it reproduce the rows on either side of it.
- The paper presents these values as group-comparison P-values between 48 women with gestational diabetes and 49 healthy controls, from "the independent t-test or Mann–Whitney U test, as appropriate" (Methods, Statistical analysis). It does not say that any value was simulated.
- The P-values do not follow from the table's own means and SDs: for TC (4.02 ± 0.39 vs 4.83 ± 0.16) the table prints P = 0.879, while a t-test from these summaries gives about 1e-19 (`checks.py`).

## Paper

Shuo Ma, Chen Zhang, Yuming Yao, Meiling Zhou, Ai Chen, Yaya Chen, Yinhao Chen, Jiwei Wang, Gulinaizhaer Abudushalamu, Shijie Cai, Fengfeng Zhao, Dawen Chen, Xiao Li, Yue Zheng, Juxiang Fan, Xun Gao, Yonghui Liu, Weimin Fan, Feng Zhu, Jin Yang, Miao Miao, Xiaobo Fan, Guoqiu Wu. "A three-metabolite microbiota-associated signature for early risk stratification of gestational diabetes mellitus". *Cardiovascular Diabetology* 25, 214 (2026).
DOI: [10.1186/s12933-026-03278-x](https://doi.org/10.1186/s12933-026-03278-x) · Europe PMC: [PMC13450031](https://europepmc.org/article/PMC/PMC13450031)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article ([doi.org/10.1186/s12933-026-03278-x](https://doi.org/10.1186/s12933-026-03278-x)) and download "Supplementary Material 6", the file `12933_2026_3278_MOESM6_ESM.docx` (also at [europepmc.org/articles/PMC13450031/bin/12933_2026_3278_MOESM6_ESM.docx](https://europepmc.org/articles/PMC13450031/bin/12933_2026_3278_MOESM6_ESM.docx)). In it, find "Supplementary Table 2. Clinical Characteristics of Independent Cohort 2" (the second table of the document). The values are the 20 cells of its last column, `P-value`, from the row `Age (years)` to the row `HGB (g/L)`. `supplementary_table_2.csv` in this repository is a transcription of the whole table, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Cardiovascular-Diabetology-2026-PMC13450031-10.1186--s12933-026-03278-x-gdm-cohort-pvalues.git
   cd Cardiovascular-Diabetology-2026-PMC13450031-10.1186--s12933-026-03278-x-gdm-cohort-pvalues
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` and `np.random.rand` use), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   row  1 Age (years)          draw 80  published  0.856  generated  0.856
   row  2 Gestation (weeks)    draw 81  published  0.621  generated  0.621
   row  3 SBP (mmHg)           draw 82  published  0.334  generated  0.334
   row  4 DBP (mmHg)           draw 83  published  0.072  generated  0.072
   row  5 BMI                  draw 84  published  0.068  generated  0.315  <- not reproduced (not claimed)
   row  6 FBG (mmol/L)         draw 85  published  0.329  generated  0.329
   row  7 OGTT-1 h (mmol/L)    draw 86  published  0.725  generated  0.725
   row  8 OGTT-2 h (mmol/L)    draw 87  published  0.635  generated  0.635
   row  9 TC (mmol/L)          draw 88  published  0.879  generated  0.879
   row 10 TG (mmol/L)          draw 89  published  0.473  generated  0.473
   row 11 HDL-C (mmol/L)       draw 90  published  0.127  generated  0.127
   row 12 LDL-C (mmol/L)       draw 91  published  0.709  generated  0.709
   row 13 ALT (U/L)            draw 92  published  0.756  generated  0.756
   row 14 AST (U/L)            draw 93  published  0.560  generated  0.560
   row 15 SCr (μmol/L)         draw 94  published  0.766  generated  0.766
   row 16 BUN (mmol/L)         draw 95  published  0.494  generated  0.494
   row 17 RBC (×1012/L)        draw 96  published  0.522  generated  0.522
   row 18 WBC (×109/L)         draw 97  published  0.429  generated  0.429
   row 19 PLT (×109/L)         draw 98  published  0.035  generated  0.035
   row 20 HGB (g/L)            draw 99  published  0.116  generated  0.116

   Row 5 (BMI) is listed but not claimed: BMI: published value differs from draw 84; see README "Not explained".
   19 of 19 claimed P-values of Supplementary Table 2 reproduced by 0.01 + 0.98 * u, NumPy RandomState(42) draws 80-99.
   ```
   Success is the last line `19 of 19 ...` and exit status 0. The script also writes `compare.csv` with the published value, the exact generated value and their difference for every row.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   u = np.random.rand(100)
   for k in [80, 81, 85, 88, 98]:
       print(k, round(0.01 + 0.98 * u[k], 3))
   ```
   It prints:
   ```
   80 0.856
   81 0.621
   85 0.329
   88 0.879
   98 0.035
   ```
   | draw | printed | Supplementary Table 2, `P-value` cell |
   |---|---|---|
   | 80 | 0.856 | Age (years): 0.856 |
   | 81 | 0.621 | Gestation (weeks): 0.621 |
   | 85 | 0.329 | FBG (mmol/L): 0.329 |
   | 88 | 0.879 | TC (mmol/L): 0.879 |
   | 98 | 0.035 | PLT (×109/L): 0.035 |

## Table

Supplementary Material 6 is the paper's supplementary document (methods, tables and figures). Its Supplementary Table 2 has the caption "Supplementary Table 2. Clinical Characteristics of Independent Cohort 2" and the columns `Characteristics`, `GDM（n = 48）`, `HC（n = 49）` and `P-value`. Its 20 rows are age, gestational week, blood pressure, BMI, glucose tolerance, lipids, liver and kidney markers and blood counts, each as mean ± SD per group and one P-value.

What the paper says about the cohort and the test:

- "independent cohort 2 included 48 GDM cases and 49 healthy controls from Changzhou Maternity and Child Health Care Hospital. These cohorts were used for first-trimester replication of candidate metabolite signals rather than for de novo biomarker discovery." (Methods)
- "Statistical analyses were performed in R (v4.3.0). Continuous variables were compared using the independent t-test or Mann–Whitney U test, as appropriate, and categorical variables were compared using the χ² test or Fisher’s exact test." (Methods, Statistical analysis)
- Data availability: "The datasets used and/or analyzed during the current study are available from the corresponding author on reasonable request."

The words "simulated", "synthetic" and "seed" do not occur in the article. "Random" occurs only for "stratified random sampling" of the training and validation split and for the random forest model, neither of which concerns this table.

## Finding

```python
import numpy as np

np.random.seed(42)

# Draws 0-79: drawn first; no published value has been matched to them
# (80 draws = 20 rows x 4 mean/SD cells, but the printed means and SDs do not follow them).
first_80 = np.random.rand(80)

# Draws 80-99: one P-value per row of Supplementary Table 2, in table order,
# uniform between 0.01 and 0.99, rounded to 3 decimals.
characteristics = [
    "Age (years)", "Gestation (weeks)", "SBP (mmHg)", "DBP (mmHg)", "BMI",
    "FBG (mmol/L)", "OGTT-1 h (mmol/L)", "OGTT-2 h (mmol/L)", "TC (mmol/L)",
    "TG (mmol/L)", "HDL-C (mmol/L)", "LDL-C (mmol/L)", "ALT (U/L)", "AST (U/L)",
    "SCr (μmol/L)", "BUN (mmol/L)", "RBC (×1012/L)", "WBC (×109/L)",
    "PLT (×109/L)", "HGB (g/L)",
]
p_values = {}
for name in characteristics:
    u = np.random.rand()
    p_values[name] = round(0.01 + 0.98 * u, 3)

# The published BMI P-value is 0.068, not the 0.315 this gives.
for name in characteristics:
    print(f"{name}\t{p_values[name]:.3f}")
```

- **Distribution.** Uniform on 0.01 to 0.99 (`0.01 + 0.98 * u`), printed to 3 decimals. The 19 reproduced values run from 0.035 to 0.879.
- **Stream positions.** Draws 80 to 99 of `np.random.seed(42)`, one per row, in the table's row order. The automated screen matched rows 6 to 20 (draws 85 to 99); rows 1 to 4 (draws 80 to 83) were found in this review.
- **Not reproduced.** Row 5, BMI: published 0.068, draw 84 gives 0.315.
- **Derived values.** None: each P-value is one draw.
- The paper does not say that these P-values were simulated; it presents them as the results of group comparisons.

To run and check it, see "How to reproduce".

## Published vs generated values

From `compare.csv` (generated values rounded to 3 decimals as printed).

| row | Characteristics | draw | published P-value | generated |
|---|---|---|---|---|
| 1 | Age (years) | 80 | 0.856 | 0.856 |
| 2 | Gestation (weeks) | 81 | 0.621 | 0.621 |
| 3 | SBP (mmHg) | 82 | 0.334 | 0.334 |
| 4 | DBP (mmHg) | 83 | 0.072 | 0.072 |
| 5 | BMI | 84 | 0.068 | 0.315 (not reproduced) |
| 6 | FBG (mmol/L) | 85 | 0.329 | 0.329 |
| 7 | OGTT-1 h (mmol/L) | 86 | 0.725 | 0.725 |
| 8 | OGTT-2 h (mmol/L) | 87 | 0.635 | 0.635 |
| 9 | TC (mmol/L) | 88 | 0.879 | 0.879 |
| 10 | TG (mmol/L) | 89 | 0.473 | 0.473 |
| 11 | HDL-C (mmol/L) | 90 | 0.127 | 0.127 |
| 12 | LDL-C (mmol/L) | 91 | 0.709 | 0.709 |
| 13 | ALT (U/L) | 92 | 0.756 | 0.756 |
| 14 | AST (U/L) | 93 | 0.560 | 0.560 |
| 15 | SCr (μmol/L) | 94 | 0.766 | 0.766 |
| 16 | BUN (mmol/L) | 95 | 0.494 | 0.494 |
| 17 | RBC (×1012/L) | 96 | 0.522 | 0.522 |
| 18 | WBC (×109/L) | 97 | 0.429 | 0.429 |
| 19 | PLT (×109/L) | 98 | 0.035 | 0.035 |
| 20 | HGB (g/L) | 99 | 0.116 | 0.116 |

## Supporting observations

From `python checks.py`:

1. **The P-values do not follow from the table's means and SDs.** Recomputed with Welch's t-test from the printed mean, SD and n (48 and 49): TC 4.02 ± 0.39 vs 4.83 ± 0.16 gives P = 6.9e-20 (published 0.879); SBP 124.64 ± 3.06 vs 116.5 ± 3.72 gives 4.3e-20 (published 0.334); RBC 4.08 ± 0.19 vs 4.73 ± 0.73 gives 1.5e-07 (published 0.522); FBG 4.39 ± 1.21 vs 3.57 ± 0.75 gives 0.00014 (published 0.329). In the other direction, PLT gives 0.19 (published 0.035). Published and recomputed P-values fall on different sides of 0.05 in 7 of 20 rows. A Mann–Whitney test, which the Methods also allow, cannot be recomputed from means and SDs; the differences in the four rows above are many SDs wide.
2. **The same check in the other cohort tables.** Published and recomputed (Welch) P-values agree about P < 0.05 in 15 of 20 rows of Supplementary Table 1, 13 of 20 of Table 2, 12 of 20 of Table 3, 15 of 20 of Table 4 and 11 of 20 of Table 5. Disagreement between printed summaries and printed P-values is therefore not limited to Supplementary Table 2.
3. **The other P-value columns are not from this stream.** For Supplementary Tables 1, 3, 4 and 5, no start position in the first 10,000 draws of `np.random.seed(42)` matches more than 2 of the 20 P-values under `0.01 + 0.98 * u`, against 19 of 20 for Supplementary Table 2.
4. **Range.** The 19 reproduced values lie between 0.035 and 0.879, inside the recipe's 0.01 to 0.99; one is below 0.05.
5. **Draws 0 to 79.** Against the means, SDs and their ratios in Supplementary Table 2, the largest absolute correlation with any of 65 layouts of these draws (4 per row, or 20 consecutive draws) is 0.65; an exact affine map would give 1.00.

## Not explained

- **BMI P-value (row 5).** Published 0.068; draw 84 gives 0.315. Draws 83 and 85 reproduce the rows above and below, so the program drew a value for this row that was not printed. The printed 0.068 is close to the Welch t-test from the table's BMI summaries (0.027), but not equal to it. How it was obtained is not known.
- **Draws 0 to 79.** Eighty draws come before the P-values. That is 4 per row (two means and two SDs), but no simple relation between these draws and the printed means, SDs, their ratios or differences was found (`checks.py` observation 5: the largest correlation over 65 layouts of the draws is 0.65, where an exact map would give 1.00), and an `rngdetect screen` of the 22 mean and SD columns of Supplementary Tables 1 to 5 (saved under `screen/`) found no generator match. That screen ran on the CPU in its standard mode (ordered, sorted and trend matchers); the slower `--deep` mode exceeded its 600-second limit per file and was not completed. What these draws were used for is not known.
- **The means and SDs of Supplementary Table 2**, and all values of Supplementary Tables 1, 3, 4 and 5, are not reproduced by any generator in the screen's index.

## Open checks

- A `--deep` (order-free) screen of the mean and SD columns.
- Whether a corrected version of Supplementary Material 6 exists on the journal's site.
- Whether the means and SDs of Supplementary Table 2 follow the 80 earlier draws through some row-specific range that was not tried here.
- No preprint or earlier version of this work was found in Europe PMC (title and author search, including preprints).

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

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
| F1B1 | Supplementary Material 6, 12933_2026_3278_MOESM6_ESM.docx [table 2] | `np.random.seed(42)`, then `0.01 + 0.98 * np.random.random_sample(100)` | `rng(42)`, then `0.01 + 0.98 * rand(100, 1)` | 85–99 | 15 of 15 |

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
| `README.md` | this write-up |
| `supplementary_table_2.csv` | Supplementary Table 2, transcribed: printed cells and parsed means and SDs |
| `supplementary_tables_1_to_5.csv` | Supplementary Tables 1 to 5 in long form (table, row, group, n, mean, SD, P-value) |
| `replay.py` | regenerates the P-values with NumPy and compares every row; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference for each row |
| `checks.py` | t-tests recomputed from the printed summaries; seed-42 search of the other P-value columns |
| `screen/` | the mean and SD columns of Supplementary Tables 1 to 5, one CSV per group, and the `rngdetect screen` output for each |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was Supported by the National Natural Science Foundation of China (82373781 and 82302609), Natural Science Foundation of Jiangsu Province (BK20230840), the Jiangsu Provincial Key Laboratory of Critical Care Medicine (JSKLCCM202202015)."
