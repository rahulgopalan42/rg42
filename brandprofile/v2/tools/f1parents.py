import sys, re
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import build as B, check as C
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
n = 0
for d in Q + W:
    own = B.clean(d.get('ownership_type')).lower()
    for f in ('parent_immediate', 'parent_ultimate'):
        for pn in re.split(r'\s*(?:;|/| and |,| & )\s*', B.clean(d.get(f))):
            pn = re.split(r'\s*\(', pn)[0].strip()
            if len(pn) < 3 or pn.lower() in ('none', 'n/a', 'na', 'unknown', 'requires verification'): continue
            st, disp, src, hits = C.lookup(pn, batch=d['_batch'])
            if st == 'f1':
                n += 1; print(f"{B.clean(d['name'])} [{d['_batch']}:{d['_cluster']}, {'ranked' if d in Q else 'verify'}, {d['A']['total']}] <- parent '{pn}' = {disp} | {src[:70]} | own: {own[:30]}"); break
        else: continue
        break
print(n)
