import json,glob,sys
names=[n.lower() for n in sys.argv[1:]]
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    for line in open(f,errors='ignore'):
        try: r=json.loads(line)
        except: continue
        if not isinstance(r,dict): continue
        n=str(r.get('company') or r.get('name') or r.get('company_name') or '').lower()
        if n in names:
            keep={k:(str(v)[:220]) for k,v in r.items() if k in ('company','name','company_name','country','website','domain','description','sector','ownership','parent','owner','notes','what','summary')}
            print(f.split('/')[-1], keep)
