import json, glob, gzip, sys
B = '/home/user/rg42/brandprofile/'
want = [x.strip().lower() for x in sys.argv[1].split('|')]
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 700
for f in sorted(glob.glob(B + 'v2/batches/b0*/*.jsonl')):
    short = f.split('batches/')[1]
    if '/in_' in short or '/dups_' in short or 'dedupe' in short or '/sig_' in short: continue
    for l in open(f, errors='ignore'):
        try: r = json.loads(l)
        except Exception: continue
        if not isinstance(r, dict): continue
        if str(r.get('name', '')).strip().lower() in want:
            print('=====', short)
            for k, v in r.items():
                if v in ('', None, [], {}): continue
                s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
                print('  %s: %s' % (k, s[:lim]))
for r in json.load(gzip.open(B + 'data/brands.json.gz', 'rt')):
    n = str(r.get('brand', '')).strip().lower()
    if n in want:
        print('===== OLD', {k: (str(v)[:600]) for k, v in r.items() if v not in ('', None)})
