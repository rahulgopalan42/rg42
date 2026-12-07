import json, gzip, sys
B = '/home/user/rg42/brandprofile/'
want = [x.strip().lower() for x in sys.argv[1].split('|')]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 700
for r in json.load(gzip.open(B + 'data/brands.json.gz', 'rt')):
    b = str(r.get('brand', '')).lower(); ob = str(r.get('orig_brand', '')).lower()
    if any(w in b or w in ob for w in want):
        print('== OLD', r.get('brand'), '| orig:', r.get('orig_brand'), '| tab:', r.get('tab'), '| ctry:', r.get('country'), '| loc:', r.get('loc'))
        print('     ', str(r.get('about'))[:n])
        for k in ('website', 'url', 'funding', 'notes', 'owner', 'ownership'):
            if r.get(k): print('     ', k, ':', str(r.get(k))[:300])
for m in json.load(gzip.open(B + 'v2/master_names.json.gz', 'rt')):
    if any(w in str(m[0]).lower() for w in want): print('== MASTER', m)
for f in ('older', 'b01', 'b02', 'b03'):
    for d in json.load(open(B + 'v2/delivered/%s.json' % f)):
        if any(w in str(d[0]).lower() for w in want): print('== DELIVERED', f, d)
