import json,glob,sys
names=[n.lower() for n in sys.argv[1:]]
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    for l in open(f,encoding='utf-8'):
        try: r=json.loads(l)
        except: continue
        if not isinstance(r,dict): continue
        n=str(r.get('name') or r.get('company') or '').lower()
        if n in names:
            print(f.split('batches/')[1],'|',r.get('name') or r.get('company'),'|',r.get('website'),'|',r.get('hq_country'),'|',str(r.get('desc'))[:200],'| parent:',r.get('parent_immediate'),r.get('parent_ultimate'))
