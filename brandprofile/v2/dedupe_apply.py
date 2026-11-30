"""Usage: dedupe_apply.py <batch>
Applies the duplicate review (the reviewers' decisions on name-overlap pairs; see batches/<batch>/prompts/d0*_dedupe_*.txt).
Reads batches/<batch>/scratch_dedupe/pairs.txt + dec_master.jsonl (new name against the master and delivered batches) and
within_* + dec_within_*.jsonl (two names inside the new list, older-sheet brands included), and writes
  batches/<batch>/dedupe_decisions.jsonl   every decision that is not DIFFERENT, with where each name sits (the record)
  batches/<batch>/manual_dups.json         names left out: same company as a master or delivered name, or entered twice on the list
  older_dups.json                          older-sheet brands left out as the same company as another entry
  batches/<batch>/related.json             parent and subsidiary links: kept, and the row says so
For two entries that are the same company the one delivered first is kept (b01, b02, b03, then the older sheet); inside a
batch the ranked record beats the watchlist one, then the one whose news was read, then the one with more sources."""
import glob, json, os, sys
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import build as B
from register import norm
batch = sys.argv[1]; bd = os.path.join(H, 'batches', batch); sd = os.path.join(bd, 'scratch_dedupe')
def jl(p): return [x for x in B.read_jsonl(p) if isinstance(x, dict)] if os.path.exists(p) else []
rec = []; manual = {}; older = {}; related = {}; unsure = []; missing = 0
# 1. against the master and delivered batches
ctx = {}
for l in open(os.path.join(sd, 'pairs.txt'), encoding='utf-8'):
    p = [x.strip() for x in l.rstrip('\n').split(' | ')]
    if len(p) >= 6: ctx[(norm(p[0]), norm(p[1]))] = p
dm = {(norm(B.clean(x.get('a'))), norm(B.clean(x.get('b')))): x for fp in sorted(glob.glob(os.path.join(sd, 'dec_master*.jsonl'))) for x in jl(fp)}
for k, p in ctx.items():
    x = dm.get(k)
    if not x: missing += 1; continue
    dec = B.clean(x.get('decision')).upper(); why = B.clean(x.get('why'))
    if dec == 'DIFFERENT': continue
    rec.append({'kind': 'master', 'a': p[0], 'b': p[1], 'b_where': p[2], 'decision': dec, 'why': why})
    if dec == 'SAME':
        # the existing name is only on the older-sheet delivery record: since 29 Nov 2026 the lead file is research-only, so the research
        # record is the one that stays and the older-sheet brand is the repeat (it was wrongly the other way round until 19:40 UTC that day)
        if 'older' in p[2]: older[p[1]] = [p[1], f'the same company as "{p[0]}" (new research), which is kept: {why}']
        else: manual[p[0]] = [p[0], f'the same company as "{p[1]}" ({p[2]}): {why}']
    elif dec in ('PARENT', 'SUBSIDIARY'):
        related[norm(p[0])] = ('Parent of' if dec == 'PARENT' else 'Subsidiary or brand of') + f' "{p[1]}", which is already with you ({p[2]}): {why}'
    else: unsure.append(('master', p[0], p[1], p[2], why))
# 2. inside the new list
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
info = {}
for d in Q + W:
    info[norm(B.clean(d['name']))] = (int(d['_batch'][1:]), 0 if not d.get('_watchfile') else 1, 0 if B.clean(d.get('signals_checked')).lower() == 'yes' else 1, -len(d.get('sources') or []), B.clean(d['name']))
wctx = {}
for fp in sorted(glob.glob(os.path.join(sd, 'within_[0-9][0-9]'))):
    for l in open(fp, encoding='utf-8'):
        p = [x.strip() for x in l.rstrip('\n').split(' | ')]
        if len(p) >= 7: wctx[(norm(p[1]), norm(p[4]))] = p
dw = {}
for fp in sorted(glob.glob(os.path.join(sd, 'dec_within_*.jsonl'))):
    for x in jl(fp): dw[(norm(B.clean(x.get('a'))), norm(B.clean(x.get('b'))))] = x
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
disp = {}; where = {}; whys = defaultdict(list)
for k, p in wctx.items():
    x = dw.get(k)
    if not x: missing += 1; continue
    dec = B.clean(x.get('decision')).upper(); why = B.clean(x.get('why'))
    if dec == 'DIFFERENT': continue
    rec.append({'kind': 'within', 'a': p[1], 'a_where': p[3], 'b': p[4], 'b_where': p[6], 'decision': dec, 'why': why})
    a, b = norm(p[1]), norm(p[4]); disp[a] = p[1]; disp[b] = p[4]; where[a] = p[3]; where[b] = p[6]
    if dec == 'SAME': par[find(a)] = find(b); whys[a].append(why); whys[b].append(why)
    elif dec in ('PARENT', 'SUBSIDIARY'):
        related.setdefault(a, ('Parent of' if dec == 'PARENT' else 'Subsidiary or brand of') + f' "{p[4]}", which is also on this list: {why}')
        related.setdefault(b, ('Subsidiary or brand of' if dec == 'PARENT' else 'Parent of') + f' "{p[1]}", which is also on this list: {why}')
    else: unsure.append(('within', p[1], p[4], p[3] + ' / ' + p[6], why))
groups = defaultdict(list)
for x in list(par): groups[find(x)].append(x)
_r0 = lambda n: info.get(n) or (9 if where.get(n) == 'older sheet' else 8, 0, 0, 0, disp.get(n, n))
rank = lambda n: (1 if where.get(n) == 'older sheet' else 0,) + tuple(_r0(n))   # a researched row is always kept over an older-sheet row: the lead file holds research rows only (fixed 30 Nov 2026)
for g in groups.values():
    if len(g) < 2: continue
    g.sort(key=rank); keep = g[0]
    for n in g[1:]:
        why = f'the same company as "{disp[keep]}" ({where[keep]}), which is kept: ' + '; '.join(dict.fromkeys(whys[n]))[:200]
        if where.get(n) == 'older sheet': older[disp[n]] = [disp[n], why]
        elif disp[n] not in manual: manual[disp[n]] = [disp[n], why, 'list']
mp = os.path.join(bd, 'manual_dups.json'); have = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else []
auto = {norm(v[0]) for v in manual.values()}; out = [x for x in have if norm(x[0]) not in auto and not (len(x) > 3 and x[3] == 'review')] + [v + (['master'] if len(v) == 2 else []) + ['review'] for v in manual.values()]
json.dump(out, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(sorted(older.values()), open(os.path.join(H, 'older_dups.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(related, open(os.path.join(bd, 'related.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
with open(os.path.join(bd, 'dedupe_decisions.jsonl'), 'w', encoding='utf-8') as f:
    for r in rec: f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('pairs with no decision:', missing, '| same as a master or delivered name:', sum(1 for v in manual.values() if len(v) == 2), '| entered twice on the list (research):', sum(1 for v in manual.values() if len(v) == 3),
      '| older-sheet brands that repeat another entry:', len(older), '| parent or subsidiary links noted:', len(related), '| unsure:', len(unsure))
for u in unsure: print('UNSURE', ' | '.join(u))
