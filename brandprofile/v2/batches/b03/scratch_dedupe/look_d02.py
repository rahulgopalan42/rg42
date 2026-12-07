import gzip, json, glob, sys, os
H='/home/user/rg42/brandprofile/v2'
names=[n.strip().lower() for n in sys.argv[1:]]
sheet=json.load(gzip.open(H+'/../data/brands.json.gz','rt'))
for n in names:
    print('=== ',n)
    for d in sheet:
        if str(d.get('brand','')).strip().lower()==n or str(d.get('orig_brand','')).strip().lower()==n:
            print('  OLDER', d['tab'],'|',d['country'],'|',d['loc'],'|',(d.get('about') or d.get('cb_desc') or '')[:300])
    for f in glob.glob(H+'/batches/b0*/*.jsonl'):
        for line in open(f):
            try: r=json.loads(line)
            except: continue
            if str(r.get('name','')).strip().lower()==n:
                print('  ',os.path.basename(f),'|',r.get('website'),'|',r.get('hq_country'),'|',r.get('sector'),'|',str(r.get('subsector'))[:60],'|',str(r.get('description') or r.get('about') or r.get('why') or '')[:250])
                break
