import json,sys,glob,os
names=[n.lower() for n in sys.argv[1:]]
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    for l in open(f,errors='ignore'):
        if not any(n in l.lower() for n in names): continue
        try: r=json.loads(l)
        except: continue
        if str(r.get('name','')).lower() in names:
            print(os.path.basename(f),'|',r.get('name'),'|',r.get('website'),'|',r.get('hq_country'),'|',r.get('parent_immediate') or r.get('parent'),'/',r.get('parent_ultimate'),'|',str(r.get('desc') or r.get('subsector') or r.get('why'))[:250])
