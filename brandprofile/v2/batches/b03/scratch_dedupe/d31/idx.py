import json,glob,sys,os
base='/home/user/rg42/brandprofile/v2/batches'
names={}
for f in ['within_16','within_17']:
    for i,l in enumerate(open(f'{base}/b03/scratch_dedupe/{f}')):
        p=[x.strip() for x in l.split('|')]
        names.setdefault(p[1],[]);names.setdefault(p[4],[])
out={}
for fn in glob.glob(base+'/b0*/*.jsonl'):
    if 'scratch' in fn or os.path.basename(fn).startswith(('disc_','dedupe')): continue
    try:
        for l in open(fn,errors='ignore'):
            if '"name"' not in l: continue
            try: r=json.loads(l)
            except: continue
            n=r.get('name') if isinstance(r,dict) else None
            if n in names:
                out.setdefault(n,[]).append({'f':os.path.basename(fn),'w':r.get('website',''),'c':r.get('hq_country',''),'s':r.get('sector',''),'ss':r.get('subsector',''),'d':(r.get('desc') or r.get('why') or '')[:220],'pi':r.get('parent_immediate',''),'pu':r.get('parent_ultimate',''),'al':r.get('aliases',[])})
    except Exception as e: pass
json.dump(out,open(base+'/b03/scratch_dedupe/d31/idx.json','w'))
print(len(names),len(out))
