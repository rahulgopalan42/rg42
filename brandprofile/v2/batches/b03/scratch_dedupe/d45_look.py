import json, glob, os, sys
H='/home/user/rg42/brandprofile/v2/batches'
pairs=[l.rstrip('\n').split(' | ') for l in open(H+'/b03/scratch_dedupe/pairs_new.txt',encoding='utf-8')]
def recs(fn):
    out=[]
    for l in open(fn,encoding='utf-8'):
        l=l.strip()
        if not l: continue
        try: out.append(json.loads(l))
        except Exception: pass
    return out
cache={}
seen=set()
for p in pairs:
    a=p[0]; f=p[-1]
    if a in seen: continue
    seen.add(a)
    fn=H+'/b03/'+f+'.jsonl'
    if fn not in cache: cache[fn]=recs(fn) if os.path.exists(fn) else []
    hit=[r for r in cache[fn] if (r.get('name') or r.get('company') or '')==a]
    if not hit:
        hit=[r for r in cache[fn] if a.lower() in json.dumps(r,ensure_ascii=False).lower()][:1]
    print('==',a,'|',f)
    for r in hit[:1]:
        print('   name:',r.get('name'),'| web:',r.get('website'),'| aliases:',r.get('aliases'),'|',r.get('hq_city'),r.get('hq_country'),'|',r.get('sector'),'/',r.get('subsector'))
        print('   desc:',(r.get('desc') or '')[:300])
        print('   own:',r.get('ownership_type'),'| parent:',r.get('parent_immediate'),'/',r.get('parent_ultimate'),'| listed:',r.get('parent_listed'))
    if not hit: print('   NO RECORD')
