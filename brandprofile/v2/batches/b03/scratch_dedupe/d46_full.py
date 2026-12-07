import json, glob, gzip, sys
B = '/home/user/rg42/brandprofile/'
want = [x.strip().lower() for x in sys.argv[1].split('|')]
for f in sorted(glob.glob(B + 'v2/batches/b0*/*.jsonl')):
    short = f.split('batches/')[1]
    if '/in_' in short or '/dups_' in short or 'dedupe' in short: continue
    for l in open(f, errors='ignore'):
        try: r = json.loads(l)
        except Exception: continue
        if not isinstance(r, dict): continue
        if str(r.get('name', '')).strip().lower() in want:
            print('=====', short)
            for k, v in r.items():
                if v in ('', None, [], {}): continue
                s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
                print('  %s: %s' % (k, s[:900]))
for r in json.load(gzip.open(B + 'data/brands.json.gz', 'rt')):
    n = str(r.get('brand', '')).strip().lower()
    if any(w in n for w in want):
        print('===== OLD', {k: (str(v)[:500]) for k, v in r.items() if v not in ('', None)})
