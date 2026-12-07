import json, glob, gzip, sys
B = '/home/user/rg42/brandprofile/'
pairs = []
for l in open(B + 'v2/batches/b03/scratch_dedupe/within_27', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l.strip(): continue
    p = [x.strip() for x in l.split(' | ')]
    pairs.append(p)
names = set()
for p in pairs:
    names.add(p[1].lower()); names.add(p[4].lower())
rec = {}
for f in sorted(glob.glob(B + 'v2/batches/b0*/*.jsonl')):
    short = f.split('batches/')[1]
    if short.startswith('b03/disc_') or 'dedupe' in short: continue
    for l in open(f, errors='ignore'):
        try: r = json.loads(l)
        except Exception: continue
        if not isinstance(r, dict): continue
        n = str(r.get('name', '')).strip().lower()
        if n in names:
            rec.setdefault(n, []).append((short, r))
old = {}
for r in json.load(gzip.open(B + 'data/brands.json.gz', 'rt')):
    n = str(r.get('brand', '')).strip().lower()
    if n in names: old.setdefault(n, []).append(r)
def show(n):
    k = n.lower(); out = []
    for short, r in rec.get(k, []):
        out.append('   REC %s | web=%s | %s, %s | %s / %s | %s | own=%s parent=%s / %s | al=%s' % (
            short, r.get('website'), r.get('hq_city'), r.get('hq_country'), r.get('sector'), r.get('subsector'),
            str(r.get('desc'))[:230], r.get('ownership_type'), r.get('parent_immediate'), r.get('parent_ultimate'), r.get('aliases')))
    for r in old.get(k, []):
        out.append('   OLD %s | %s | web=%s | %s' % (r.get('tab'), r.get('country'), r.get('website') or r.get('url'), str(r.get('about'))[:230]))
    return out or ['   (no record found)']
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 1
hi = int(sys.argv[2]) if len(sys.argv) > 2 else len(pairs)
for i, p in enumerate(pairs, 1):
    if i < lo or i > hi: continue
    print('#%d %s' % (i, p[0]))
    print(' A: %s [%s] %s' % (p[1], p[2], p[3]))
    for x in show(p[1]): print(x)
    print(' B: %s [%s] %s' % (p[4], p[5], p[6]))
    for x in show(p[4]): print(x)
