import json, glob, os
H='/home/user/rg42/brandprofile/v2/batches'
pairs=[l.rstrip('\n').split(' | ') for l in open(H+'/b03/scratch_dedupe/pairs_new.txt',encoding='utf-8')]
seen=set()
for p in pairs:
    a=p[0]; f=p[-1]
    if a in seen: continue
    seen.add(a)
    for fn in [H+'/b03/watch_'+f+'.jsonl']:
        if not os.path.exists(fn): continue
        for l in open(fn,encoding='utf-8'):
            try: r=json.loads(l)
            except Exception: continue
            if r.get('name')==a:
                print('==',a,'| WATCH',{k:r.get(k) for k in ('website','aliases','hq_city','hq_country','subsector','desc','ownership_type','parent_immediate','parent_ultimate','reason','why') if r.get(k)})
