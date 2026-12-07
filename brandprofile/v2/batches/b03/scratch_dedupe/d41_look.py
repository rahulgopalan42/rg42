import json,glob,sys
names=[n.strip().lower() for n in sys.argv[1].split('|')]
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    for l in open(f,errors='ignore'):
        try: r=json.loads(l)
        except: continue
        if not isinstance(r,dict): continue
        n=str(r.get('name','')).strip().lower()
        al=[str(a).lower() for a in (r.get('aliases') or []) if isinstance(r.get('aliases'),list)]
        if n in names:
            print(f.split('batches/')[1],'|',r.get('name'),'|',r.get('website'),'|',r.get('hq_country'),'|',str(r.get('desc'))[:200],'| parent:',r.get('parent_immediate'),'/',r.get('parent_ultimate'),'| al:',r.get('aliases'))
