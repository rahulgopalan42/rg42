import sys, json, glob, gzip, os
H='/home/user/rg42/brandprofile/v2'
names=[n.strip().lower() for n in sys.argv[1:]]
sheet=json.load(gzip.open(H+'/../data/brands.json.gz','rt',encoding='utf-8'))
for d in sheet:
    for k in ('brand','orig_brand'):
        if str(d.get(k) or '').strip().lower() in names:
            print('OLDER', {k:v for k,v in d.items() if v not in (None,'',[])}); break
seen=set()
for f in glob.glob(H+'/batches/b0*/*.jsonl'):
    if '/disc_' in f or '/dups_' in f: continue
    for line in open(f, errors='ignore'):
        if not any(n in line.lower() for n in names): continue
        try: r=json.loads(line)
        except: continue
        if str(r.get('name','')).strip().lower() not in names: continue
        key=(r.get('name'),r.get('website'),r.get('desc','')[:50])
        if key in seen: continue
        seen.add(key)
        print(os.path.basename(f), '|', r.get('name'), '|', r.get('website'), '|', r.get('hq_country'), '|', (r.get('desc') or r.get('why') or '')[:250], '| parent:', r.get('parent_immediate') or r.get('parent'), '/', r.get('parent_ultimate'), '| aliases', r.get('aliases'))
