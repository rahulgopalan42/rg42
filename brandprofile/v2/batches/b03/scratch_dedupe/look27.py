import json, glob, gzip, sys, os
H='/home/user/rg42/brandprofile'
names=[n.lower() for n in sys.argv[1:]]
for f in glob.glob(H+'/v2/batches/b0*/*.jsonl'):
    b=os.path.basename(f)
    if b.startswith(('disc_','dups_','watch_','dedupe','dec_')): continue
    for l in open(f,errors='ignore'):
        if not any(n in l.lower() for n in names): continue
        try: r=json.loads(l)
        except: continue
        nm=str(r.get('name','')).lower()
        if nm in names:
            print(b,'|',r.get('name'),'|',r.get('website'),'|',r.get('hq_country'),'|',r.get('parent_immediate'),'/',r.get('parent_ultimate'),'|',str(r.get('desc'))[:220])
S=json.load(gzip.open(H+'/data/brands.json.gz','rt'))
it = S if isinstance(S,list) else list(S.values())
for r in it:
    s=json.dumps(r,ensure_ascii=False)
    for n in names:
        if isinstance(r,dict) and any(str(v).lower()==n for v in r.values() if isinstance(v,str)):
            print('OLDER|',s[:500])
