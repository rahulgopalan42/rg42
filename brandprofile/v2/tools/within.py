import sys, re, collections
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import build as B, older as O, fuzzy as F
from register import norm
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
rows = [(B.clean(d['name']), B.clean(d.get('website')), B.clean(d.get('hq_country')), d['sector'], d['_batch'] + ':' + d['_cluster']) for d in Q + W]
have = {norm(r[0]) for r in rows}
for v in O.gap():
    d = O.record(v)
    if norm(d['name']) not in have: rows.append((d['name'], B.clean(d.get('website')), B.clean(d.get('hq_country')), d.get('sector', ''), 'older sheet'))
def dom(u):
    u = re.sub(r'^https?://', '', (u or '').lower().strip()); u = u.split('/')[0].split('?')[0]; u = re.sub(r'^www\d*\.', '', u)
    return u if '.' in u and not re.search(r'linkedin|wikipedia|facebook|crunchbase|bloomberg|google|twitter|instagram|youtube', u) else ''
out = []; byd = collections.defaultdict(list)
for r in rows:
    if dom(r[1]): byd[dom(r[1])].append(r)
for d, L in byd.items():
    if len({norm(x[0]) for x in L}) > 1:
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if norm(L[i][0]) != norm(L[j][0]): out.append(('DOMAIN ' + d, L[i], L[j]))
idx = collections.defaultdict(list); freq = collections.Counter(); T = {}
for r in rows:
    t = frozenset(F.toks(r[0])); T[r] = t
    for x in t: idx[x].append(r); freq[x] += 1
seen = set()
for r in rows:
    t = T[r]
    if not t: continue
    for x in t:
        if freq[x] > 6 or len(x) < 4: continue
        for s in idx[x]:
            if s is r or norm(s[0]) == norm(r[0]): continue
            k = tuple(sorted([r[0], s[0]]))
            if k in seen: continue
            if (t <= T[s] or T[s] <= t): seen.add(k); out.append(('NAME', r, s))
dk = set()
with open('/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/within.txt', 'w') as f:
    for why, a, b in out:
        k = tuple(sorted([a[0], b[0]]))
        if (k, why[:4]) in dk: continue
        dk.add((k, why[:4])); f.write(' | '.join([why, a[0], a[2], a[4], b[0], b[2], b[4]]) + '\n')
print(len(dk), collections.Counter(w.split()[0] for w, a, b in out))
