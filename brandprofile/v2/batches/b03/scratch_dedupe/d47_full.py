import json, glob, sys
B = '/home/user/rg42/brandprofile/'
want = [x.strip().lower() for x in sys.argv[1].split('|')]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 700
for f in sorted(glob.glob(B + 'v2/batches/b03/*h5[123]*_queue.jsonl')):
    short = f.split('batches/')[1]
    for l in open(f, errors='ignore'):
        try: r = json.loads(l)
        except Exception: continue
        if not isinstance(r, dict): continue
        if any(w in str(r.get('name', '')).strip().lower() for w in want):
            print('=====', short)
            for k, v in r.items():
                if v in ('', None, [], {}): continue
                s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
                print('  %s: %s' % (k, s[:n]))
