import json,glob,sys,re
names=sys.argv[1:]
files=glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl')
files=[f for f in files if '/disc_' not in f and 'dedupe' not in f]
want={n.lower():n for n in names}
seen=set()
for f in files:
    for l in open(f,errors='ignore'):
        low=l.lower()
        if not any(('"name": "'+w+'"') in low for w in want): continue
        try: d=json.loads(l)
        except: continue
        n=d.get('name','')
        if n.lower() not in want: continue
        k=(n,d.get('website'))
        if k in seen: continue
        seen.add(k)
        print('##',n,'|',d.get('hq_city'),d.get('hq_country'),'|',d.get('website'),'|',d.get('parent_ultimate') or d.get('parent_immediate'),'|',(d.get('desc') or '')[:220],'|',f.split('/')[-1])
