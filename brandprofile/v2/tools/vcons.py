"""checks the consolidated workbook: vcons.py <xlsx>"""
import sys, collections
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
from openpyxl import load_workbook
import check as C
from register import norm, loose
wb = load_workbook(sys.argv[1], read_only=True); names = wb.sheetnames; print(len(names), 'tabs')
T = {ws.title: list(ws.iter_rows(values_only=True)) for ws in wb.worksheets}; SUM = T.pop('Summary', None)
import re
tr = lambda v: int(re.match(r'\s*Tier\s*([1-5])', str(v or '')).group(1)) if re.match(r'\s*Tier\s*([1-5])', str(v or '')) else 6
h0 = T['All New Brands'][0]; bad = 0
for t, rows in T.items():
    if rows[0] != h0: print('HEADER DIFFERS', t); bad += 1
allr = [r for r in T['All New Brands'][1:] if r and r[0]]; ver = [r for r in T['Verification Required'][1:] if r and r[0]]
si = h0.index('Priority Score (0-100)'); pi = h0.index('Outreach Priority'); ti = h0.index('F1 Investment Category')
by_score = lambda L: all(L[i][si] >= L[i + 1][si] for i in range(len(L) - 1))
by_tier = lambda L: all((tr(L[i][ti]), -L[i][si]) <= (tr(L[i + 1][ti]), -L[i + 1][si]) for i in range(len(L) - 1))     # Tier 1 first, score inside a tier
print('all new brands', len(allr), '| verification', len(ver), '| columns', len(h0))
print('cross-sector tab ordered by score:', by_score(allr), '| by tier then score:', by_tier(allr))
if not (by_score(allr) or by_tier(allr)): print('CROSS-SECTOR TAB NOT IN ORDER'); bad += 1
sect = [t for t in names if t[:2].isdigit()]; tot = 0
for t in sect:
    rows = [r for r in T[t][1:] if r and r[0]]; tot += len(rows)
    if not (by_score(rows) or by_tier(rows)): print('NOT IN ORDER (score, or tier then score)', t); bad += 1
    if SUM is not None:
        line = next((r for r in SUM if r and r[0] == t), None)
        if not line or line[1] != len(rows) or sum(line[2:8]) != len(rows): print('SUMMARY TAB DISAGREES', t, line and line[:8], len(rows)); bad += 1
print('sector tabs', len(sect), '| rows on sector tabs', tot, '| equals cross-sector tab:', tot == len(allr))
c = collections.Counter(norm(str(r[0])) for r in allr); rep = [k for k, v in c.items() if v > 1]; print('names appearing twice:', len(rep), rep[:10])
cl = collections.Counter(loose(str(r[0])) for r in allr); repl = [k for k, v in cl.items() if v > 1 and k]; print('names twice under loose matching:', len(repl), repl[:12])
both = {norm(str(r[0])) for r in ver} & set(c); print('on both the ranked and the verification tab:', len(both), list(both)[:5])
onm = []; f1 = []
for r in allr + ver:
    st, disp, src, hits = C.lookup(str(r[0]), batch='zz')        # 'zz': no batch is treated as the current one, so every delivered list counts
    if st == 'dup' and src.startswith('master'): onm.append((r[0], disp, src))
    if st == 'f1': f1.append((r[0], disp, src))
print('names that match the master:', len(onm), onm[:8]); print('names that match a current F1 partner:', len(f1), f1[:8])
print('priority', dict(collections.Counter(r[pi] for r in allr)))
if SUM is not None:
    tl = next((r for r in SUM if r and str(r[0]).startswith('TOTAL')), None); print('summary tab total:', tl and tl[1], '| equals the brands on the list:', bool(tl) and tl[1] == len(allr))
    if not tl or tl[1] != len(allr): bad += 1
print('PROBLEMS' if bad or rep or both or onm or f1 else 'OK')
