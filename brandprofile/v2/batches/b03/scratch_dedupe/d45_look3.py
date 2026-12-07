import json, glob, os, sys
H='/home/user/rg42/brandprofile/v2/batches'
pairs=[l.rstrip('\n').split(' | ') for l in open(H+'/b03/scratch_dedupe/pairs_new.txt',encoding='utf-8')]
seen=set()
for p in pairs:
    a=p[0]; f=p[-1]
    if a in seen: continue
    seen.add(a)
    key=f.split('_')[0]
    print('==',a,'|',f)
    for fn in [H+'/b03/'+f+'.jsonl',H+'/b03/in_'+key+'.jsonl',H+'/b03/dups_'+f+'.jsonl']:
        if not os.path.exists(fn): continue
        for l in open(fn,encoding='utf-8'):
            if a.lower() in l.lower():
                try: r=json.loads(l)
                except Exception: print('   raw',l[:300]); continue
                b=os.path.basename(fn)
                if b.startswith('in_'):
                    print('   IN :',{k:r.get(k) for k in ('name','website','hq_country','sector','subsector','figure','desc','source','parent','investors','found_by') if r.get(k)})
                elif b.startswith('dups_'):
                    print('   DUP:',json.dumps(r,ensure_ascii=False)[:500])
                else:
                    print('   REC:',{k:r.get(k) for k in ('name','website','aliases','hq_city','hq_country','subsector','desc','ownership_type','parent_immediate','parent_ultimate','status','verdict','note','notes') if r.get(k)})
