import json, glob, gzip, sys
B = '/home/user/rg42/brandprofile/'
pairs = []
for l in open(B + 'v2/batches/b03/scratch_dedupe/pairs_new.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l.strip(): continue
    pairs.append([x.strip() for x in l.split(' | ')])
names = set()
for p in pairs:
    names.add(p[0].lower()); names.add(p[1].lower())
rec = {}
for f in sorted(glob.glob(B + 'v2/batches/b0*/*.jsonl')):
    short = f.split('batches/')[1]
    if short.startswith('b03/disc_') or 'dedupe' in short or '/in_' in short or '/dups_' in short: continue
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
mast = {}
for m in json.load(gzip.open(B + 'v2/master_names.json.gz', 'rt')):
    n = str(m[0]).strip().lower()
    if n in names: mast.setdefault(n, []).append(m)
def show(n, only=None):
    k = n.lower(); out = []
    for short, r in rec.get(k, []):
        if only and only not in short: continue
        out.append('   REC %s | web=%s | %s, %s | %s / %s | %s | own=%s parent=%s / %s | al=%s' % (
            short, r.get('website'), r.get('hq_city'), r.get('hq_country'), r.get('sector'), r.get('subsector'),
            str(r.get('desc'))[:260], r.get('ownership_type'), r.get('parent_immediate'), r.get('parent_ultimate'), r.get('aliases')))
    if only: return out or ['   (no record found in %s)' % only]
    for r in old.get(k, []):
        out.append('   OLD %s | %s | web=%s | %s' % (r.get('tab'), r.get('country'), r.get('website') or r.get('url'), str(r.get('about'))[:260]))
    for m in mast.get(k, []):
        out.append('   MASTER %s' % (m,))
    return out or ['   (no record found)']
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 1
hi = int(sys.argv[2]) if len(sys.argv) > 2 else len(pairs)
for i, p in enumerate(pairs, 1):
    if i < lo or i > hi: continue
    print('#%d  [%s] ctry=%s sec=%s file=%s' % (i, p[2], p[3], p[4], p[5]))
    print(' A: %s' % p[0])
    for x in show(p[0], p[5]): print(x)
    print(' B: %s' % p[1])
    for x in show(p[1]): print(x)
