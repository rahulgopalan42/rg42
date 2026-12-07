import json,glob,sys
names=[n.strip() for n in sys.argv[1:]]
want={n.lower():n for n in names}
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    if 'disc_' in f or 'dec' in f: continue
    for l in open(f,errors='ignore'):
        try: r=json.loads(l)
        except: continue
        if not isinstance(r,dict): continue
        n=str(r.get('name','')).lower()
        if n in want:
            print('==',r.get('name'),'|',f.split('/')[-1],'|',r.get('website'),'|',r.get('hq_country'),'|',str(r.get('desc'))[:220],'| parent:',str(r.get('parent_immediate'))[:100],'| aliases:',str(r.get('aliases'))[:120])
