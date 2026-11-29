import sys, re
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import build as B
from register import norm
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
qn = {norm(B.clean(d['name'])): d for d in Q}; wn = {norm(B.clean(d['name'])): d for d in W}
ex = {}
for e in D['excluded']: ex.setdefault(norm(e[0]), e[1])
for n in sys.argv[1:]:
    k = norm(n); hits = [(('RANKED', d) if d in Q else ('VERIFY', d)) for kk, d in list(qn.items()) + list(wn.items()) if kk == k or (len(k) > 5 and k in kk)]
    if hits:
        for st, d in hits[:3]: print(f"{n}: {st} as '{B.clean(d['name'])}' [{d['_batch']}:{d['_cluster']}] score {d['A']['total']} {d['A']['priority']} | parent: {B.clean(d.get('parent_ultimate'))[:40]}")
    elif k in ex: print(f"{n}: EXCLUDED - {ex[k][:110]}")
    else: print(f"{n}: not on the list")
