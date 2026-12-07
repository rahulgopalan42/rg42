import json,glob,sys
names=[l.strip() for l in open(sys.argv[1]) if l.strip()]
want={n.lower():n for n in names}
seen={}
for f in glob.glob('/home/user/rg42/brandprofile/v2/batches/b0*/*.jsonl'):
    if 'disc_' in f or 'dedupe' in f: continue
    try:
        for line in open(f):
            try: r=json.loads(line)
            except: continue
            if not isinstance(r,dict): continue
            n=str(r.get('name','')).lower()
            if n in want and n not in seen:
                seen[n]=1
                print('##',r.get('name'),'|',r.get('website'),'|',r.get('hq_country'),'|',r.get('sector'),'|',str(r.get('desc',''))[:220],'| parent:',r.get('parent_immediate'),'/',r.get('parent_ultimate'),'| aliases:',r.get('aliases'))
    except Exception as e: pass
for n in want:
    if n not in seen: print('-- notfound',want[n])
