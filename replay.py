"""Regenerate the P-value column of Supplementary Table 2 ("Clinical Characteristics of
Independent Cohort 2") with NumPy's legacy generator, and compare every row with the
published cell text.

Recipe: np.random.seed(42); draw 100 uniforms; P-value of row k (k = 1..20) is
0.01 + 0.98 * u[79 + k], printed to 3 decimals. Draws 0-79 are drawn but not used by the
P-value column.

Writes compare.csv (published, generated, diff for every row) and exits non-zero unless
every row other than the one listed in NOT_CLAIMED prints as published.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FIRST_DRAW = 80          # 0-based stream position of row 1's P-value
NOT_CLAIMED = {5: 'BMI: published value differs from draw 84; see README "Not explained"'}

rows = list(csv.DictReader(open(HERE / 'supplementary_table_2.csv', encoding='utf-8')))

rs = np.random.RandomState(42)        # np.random.seed(42)
u = rs.random_sample(100)             # np.random.rand(100) / np.random.uniform(size=100)

out, ok, n_claimed = [], 0, 0
for r in rows:
    k = int(r['row'])
    pos = FIRST_DRAW + k - 1
    gen = 0.01 + 0.98 * u[pos]
    text = r['P-value'].strip()
    printed = f'{gen:.{len(text.split(".")[1])}f}'
    pub = float(text)
    d = pub - gen
    claimed = k not in NOT_CLAIMED
    if claimed:
        n_claimed += 1
        ok += printed == text
    out.append({'row': k, 'Characteristics': r['Characteristics'], 'stream_position': pos,
                'published': text, 'generated': repr(float(gen)),
                'diff': '0' if d == 0 else f'{d:.2e}'})
    flag = '' if printed == text else ('  <- not reproduced' + ('' if claimed else ' (not claimed)'))
    print(f'row {k:2d} {r["Characteristics"]:<20s} draw {pos:2d}  published {text:>6s}  generated {printed:>6s}{flag}')

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f'\nRow 5 (BMI) is listed but not claimed: {NOT_CLAIMED[5]}.')
print(f'{ok} of {n_claimed} claimed P-values of Supplementary Table 2 reproduced by '
      f'0.01 + 0.98 * u, NumPy RandomState(42) draws 80-99.')
sys.exit(0 if ok == n_claimed else 1)
