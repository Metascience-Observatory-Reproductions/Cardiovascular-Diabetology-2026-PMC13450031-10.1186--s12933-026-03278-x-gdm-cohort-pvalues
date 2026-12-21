"""Consistency checks on Supplementary Tables 1-5 that need no generator except where noted.

1. Supplementary Table 2: P-values recomputed from the table's own means, SDs and n
   (Welch and Student two-sample t-tests) next to the published P-values.
2. The same comparison for Supplementary Tables 1, 3, 4 and 5 (agreement with P < 0.05).
3. The P-value columns of Supplementary Tables 1, 3, 4 and 5 against the seed-42 stream
   (0.01 + 0.98 * u, every start position in the first 10,000 draws).
4. Range of the reproduced P-values.
"""

import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
t2 = list(csv.DictReader(open(HERE / 'supplementary_table_2.csv', encoding='utf-8')))
long = list(csv.DictReader(open(HERE / 'supplementary_tables_1_to_5.csv', encoding='utf-8')))


def ttests(m1, s1, n1, m2, s2, n2):
    w = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=False).pvalue
    s = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=True).pvalue
    return w, s


def pval(text):
    text = text.strip()
    if text.startswith('<'):
        return float(re.sub(r'[^\d.]', '', text)) / 2   # "< 0.0001" -> below the bound
    return float(text)


print('1. Supplementary Table 2 (GDM n = 48, HC n = 49): published P-value vs t-tests '
      'from the printed means and SDs')
print(f'   {"row":>3s} {"Characteristics":<20s} {"published":>9s} {"Welch t":>10s} {"Student t":>10s}')
n_disagree = n_pub_sig = n_calc_sig = 0
for r in t2:
    w, s = ttests(float(r['GDM mean']), float(r['GDM SD']), 48, float(r['HC mean']), float(r['HC SD']), 49)
    pub = float(r['P-value'])
    n_pub_sig += pub < 0.05
    n_calc_sig += w < 0.05
    n_disagree += (pub < 0.05) != (w < 0.05)
    print(f'   {r["row"]:>3s} {r["Characteristics"]:<20s} {r["P-value"]:>9s} {w:10.2g} {s:10.2g}')
print(f'   Published P < 0.05 in {n_pub_sig} of 20 rows; Welch t-test P < 0.05 in {n_calc_sig} of 20; '
      f'the two disagree about P < 0.05 in {n_disagree} of 20 rows.')

print('\n2. The same comparison in the other cohort tables (Welch t-test, GDM vs HC):')
for tab in ['Supplementary Table 1', 'Supplementary Table 2', 'Supplementary Table 3',
            'Supplementary Table 4', 'Supplementary Table 5']:
    rows = [r for r in long if r['table'] == tab]
    by_row = {}
    for r in rows:
        by_row.setdefault(int(r['row']), {})[r['group']] = r
    agree = 0
    for k, g in by_row.items():
        a, b = g['GDM'], g['HC']
        w, _ = ttests(float(a['mean']), float(a['SD']), int(a['n']), float(b['mean']), float(b['SD']), int(b['n']))
        agree += (pval(a['P-value']) < 0.05) == (w < 0.05)
    print(f'   {tab}: published and recomputed P agree about P < 0.05 in {agree} of {len(by_row)} rows')

print('\n3. P-value columns of the other cohort tables against np.random.seed(42), 0.01 + 0.98 * u')
u = np.random.RandomState(42).random_sample(10_000 + 20)
for tab in ['Supplementary Table 1', 'Supplementary Table 3', 'Supplementary Table 4', 'Supplementary Table 5']:
    ps = {}
    for r in long:
        if r['table'] == tab:
            ps[int(r['row'])] = r['P-value'].strip()
    texts = [ps[k] for k in sorted(ps)]
    best = 0
    for start in range(10_000):
        hits = sum(1 for i, t in enumerate(texts)
                   if not t.startswith('<') and f'{0.01 + 0.98 * u[start + i]:.3f}' == t)
        best = max(best, hits)
    print(f'   {tab}: at most {best} of {len(texts)} P-values equal consecutive draws at any start position 0-9999')
print('   (Supplementary Table 2 for comparison: 19 of 20, start position 80; see replay.py.)')

print('\n4. Range of the reproduced P-values')
rep = [float(r['P-value']) for r in t2 if r['row'] != '5']
print(f'   19 values from {min(rep):.3f} to {max(rep):.3f}; recipe range 0.01 to 0.99; '
      f'{sum(p < 0.05 for p in rep)} below 0.05 (PLT 0.035).')

print('\n5. Draws 0-79 of the same stream against the means and SDs of Supplementary Table 2')
u80 = np.random.RandomState(42).random_sample(80)
mg = np.array([float(r['GDM mean']) for r in t2]); sg = np.array([float(r['GDM SD']) for r in t2])
mh = np.array([float(r['HC mean']) for r in t2]); sh = np.array([float(r['HC SD']) for r in t2])
features = {'GDM mean': mg, 'GDM SD': sg, 'HC mean': mh, 'HC SD': sh,
            'GDM SD/mean': sg / mg, 'HC SD/mean': sh / mh, 'HC mean/GDM mean': mh / mg,
            'HC SD/GDM SD': sh / sg, '(HC mean - GDM mean)/GDM SD': (mh - mg) / sg}
layouts = {}
for k in range(4):
    layouts[f'draws 4i+{k}'] = u80[4 * np.arange(20) + k]
for s in range(61):
    layouts[f'draws {s}-{s + 19}'] = u80[s:s + 20]
for name, v in features.items():
    c, lay = max((abs(np.corrcoef(v, a)[0, 1]), n) for n, a in layouts.items())
    print(f'   {name:<28s} largest |correlation| with any of {len(layouts)} draw layouts: {c:.2f} ({lay})')
print('   An exact affine map (value = a + b * draw) would give |correlation| 1.00.')
