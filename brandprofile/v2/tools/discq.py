"""discq.py <first h number> [rows per file, default 80]      (venv python, -I; run from anywhere)
Turns what the sweeps of the fourth instruction found (batches/b03/disc_[vyk]*.jsonl and disc_x09 to disc_x14) into research
queue files in_hNN.jsonl with their prompts, and puts the new keys in pending.txt ahead of the older r / g queue files.
Only names that check.py still answers as new, and that no queue file already holds, are queued. Order: a figure that meets a
standard threshold, then an exceptional band, then operational indicators, then names with no figure yet (none is dropped)."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import check as C
from register import norm
bd = os.path.join(H, 'batches', 'b03'); os.chdir(bd)
start = int(sys.argv[1]); per = int(sys.argv[2]) if len(sys.argv) > 2 else 80
STD = {'equity_funding': 100, 'revenue': 150, 'arr': 50, 'ebitda': 20, 'valuation': 1000, 'acquisition_value': 1000, 'aum': 5000}
EXC = {'equity_funding': 75, 'revenue': 75, 'valuation': 500, 'acquisition_value': 0.01}
def tier(d):
    m = str(d.get('metric') or '').lower(); v = d.get('usd_m')
    try: v = float(v)
    except Exception: v = None
    if m in ('sponsorship', 'parent_backing'): return 0
    if v is not None and m in STD and v >= STD[m]: return 0
    if v is not None and m in EXC and v >= EXC[m]: return 1
    if m in ('employees', 'sites') or str(d.get('route_hint', '')).startswith('C'): return 2
    return 3
queued = set()
for p in glob.glob('in_[qfgeh]*.jsonl'):
    for l in open(p, encoding='utf-8'):
        try: queued.add(norm(json.loads(l)['name']))
        except Exception: pass
files = sorted(set(glob.glob('disc_[vyk]*.jsonl')) | {p for p in glob.glob('disc_x*.jsonl') if re.match(r'disc_x(09|1\d)', p)})
files = [p for p in files if not re.match(r'disc_k(0\d|1\d|20)_', p)]            # the country tasks of 28 Nov were queued by queue.py
rows = []; seen = set(); skipped = {}
for p in files:
    key = p[5:-6]
    for l in open(p, encoding='utf-8'):
        try: d = json.loads(l)
        except Exception: continue
        n = str(d.get('name') or '').strip(); k = norm(n)
        if not k or k in queued or k in seen: continue
        st = C.lookup(n + (' | ' + d['website'] if d.get('website') else ''), batch='b03')[0]
        if st != 'new': skipped[st] = skipped.get(st, 0) + 1; continue
        seen.add(k)
        rows.append((tier(d), {'name': n, 'website': d.get('website', ''), 'hq_country': d.get('hq_country', ''), 'sector': d.get('sector', ''), 'subsector': d.get('subsector', ''),
                               'figure': d.get('figure', ''), 'metric': d.get('metric', ''), 'usd_m': d.get('usd_m'), 'figure_date': d.get('figure_date', ''), 'evidence': d.get('evidence', ''),
                               'ownership_hint': d.get('ownership_hint', ''), 'parent': d.get('parent', ''), 'investors': d.get('investors', ''), 'source': d.get('source', ''),
                               'via': 'Independent web research', 'audit': key + (': test set ' + str(d['test_set']) if d.get('test_set') else '')}))
rows.sort(key=lambda t: t[0])
T = open('prompts/h11_queue.txt', encoding='utf-8').read(); new = []; n = start
for i in range(0, len(rows), per):
    part = rows[i:i + per]; k = f'h{n:02d}_queue'
    with open(f'in_h{n:02d}.jsonl', 'w', encoding='utf-8') as f:
        for t, r in part: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    open(f'prompts/{k}.txt', 'w', encoding='utf-8').write(T.replace('h11', f'h{n:02d}'))
    new.append(k); print(k, len(part), '| tiers', [sum(1 for t, r in part if t == x) for x in range(4)], '| first:', part[0][1]['name']); n += 1
pend = [l.strip() for l in open('pending.txt') if l.strip()]
cut = next((i for i, x in enumerate(pend) if re.match(r'^[rge]\d\d_queue$', x)), len(pend))
open('pending.txt', 'w').write('\n'.join(pend[:cut] + new + pend[cut:]) + '\n')
print('files read', len(files), '| new names queued', len(rows), 'in', len(new), 'files | by tier', [sum(1 for t, r in rows if t == x) for x in range(4)], '| not new any more', skipped)
