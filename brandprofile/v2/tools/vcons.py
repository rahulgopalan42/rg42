"""checks the consolidated workbook: vcons.py <xlsx>"""
import sys, collections
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
from openpyxl import load_workbook
import check as C
from register import norm, loose
wb = load_workbook(sys.argv[1], read_only=True); names = wb.sheetnames; print(len(names), 'tabs')
T = {ws.title: list(ws.iter_rows(values_only=True)) for ws in wb.worksheets}
h0 = T['All New Brands'][0]; bad = 0
for t, rows in T.items():
    if rows[0] != h0: print('HEADER DIFFERS', t); bad += 1
allr = [r for r in T['All New Brands'][1:] if r and r[0]]; ver = [r for r in T['Verification Required'][1:] if r and r[0]]
si = h0.index('Priority Score (0-100)'); pi = h0.index('Outreach Priority')
print('all new brands', len(allr), '| verification', len(ver), '| columns', len(h0))
print('scores descending on the cross-sector tab:', all(allr[i][si] >= allr[i + 1][si] for i in range(len(allr) - 1)))
sect = [t for t in names if t[:2].isdigit()]; tot = 0
for t in sect:
    rows = [r for r in T[t][1:] if r and r[0]]; tot += len(rows)
    if not all(rows[i][si] >= rows[i + 1][si] for i in range(len(rows) - 1)): print('NOT RANKED BY SCORE', t); bad += 1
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
print('PROBLEMS' if bad or rep or both or onm or f1 else 'OK')
