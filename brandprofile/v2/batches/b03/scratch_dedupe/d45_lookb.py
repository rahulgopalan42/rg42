import json, glob, os, sys, gzip
R='/home/user/rg42/brandprofile'
H=R+'/v2/batches'
pairs=[l.rstrip('\n').split(' | ') for l in open(H+'/b03/scratch_dedupe/pairs_new.txt',encoding='utf-8')]
deliv={}
for b in ('b01','b02','older'):
    for n,w in json.load(open(R+'/v2/delivered/'+b+'.json')): deliv.setdefault(n,[]).append((b,w))
master={}
for n,t,w in json.load(gzip.open(R+'/v2/master_names.json.gz','rt')): master.setdefault(n,[]).append((t,w))
SHEET=json.load(gzip.open(R+'/data/brands.json.gz','rt',encoding='utf-8'))
sheet={}
for d in SHEET:
    for nm in {str(d.get('brand') or '').strip(), str(d.get('orig_brand') or '').strip()}-{''}: sheet.setdefault(nm.lower(),[]).append(d)
# batch records b01, b02
recs={}
for fn in glob.glob(H+'/b01/*.jsonl')+glob.glob(H+'/b02/*.jsonl'):
    b=os.path.basename(fn)
    if b.startswith(('dups_','disc_','in_')): continue
    for l in open(fn,encoding='utf-8'):
        try: r=json.loads(l)
        except Exception: continue
        if isinstance(r,dict) and r.get('name'): recs.setdefault(r['name'],[]).append((b,r))
seen=set()
for p in pairs:
    b=p[1]
    if b in seen: continue
    seen.add(b)
    print('==',b,'|',p[2])
    if b in deliv: print('   delivered:',deliv[b])
    if b in master: print('   master:',master[b])
    for fb,r in recs.get(b,[])[:1]:
        print('   REC',fb,{k:r.get(k) for k in ('website','aliases','hq_city','hq_country','sector','subsector','desc','ownership_type','parent_immediate','parent_ultimate') if r.get(k)})
    for d in sheet.get(b.lower(),[])[:2]:
        print('   SHEET',json.dumps({k:v for k,v in d.items() if v},ensure_ascii=False)[:700])
