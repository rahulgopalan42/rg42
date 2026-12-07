import json,glob,sys
names=[l.strip().lower() for l in sys.argv[1:]]
for f in sorted(glob.glob('batches/b0*/*.jsonl')):
    for line in open(f,errors='ignore'):
        try: r=json.loads(line)
        except: continue
        if not isinstance(r,dict): continue
        n=str(r.get('company') or r.get('name') or r.get('company_name') or '').strip().lower()
        if n in names:
            keep={k:(str(v)[:220]) for k,v in r.items() if k in ('company','name','company_name','country','hq','headquarters','website','domain','description','what','ownership','owner','parent','sector','notes','summary','business')}
            print(f.split('/')[-1], json.dumps(keep,ensure_ascii=False)); 
