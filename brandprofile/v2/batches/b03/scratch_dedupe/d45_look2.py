import json, glob, os, sys
H='/home/user/rg42/brandprofile/v2/batches'
pairs=[l.rstrip('\n').split(' | ') for l in open(H+'/b03/scratch_dedupe/pairs_new.txt',encoding='utf-8')]
seen=set()
for p in pairs:
    a=p[0]; f=p[-1]
    if a in seen: continue
    seen.add(a)
    key=f.split('_')[0]
    fns=[H+'/b03/'+f+'.jsonl',H+'/b03/in_'+key+'.jsonl',H+'/b03/dups_'+f+'.jsonl']+glob.glob(H+'/b03/prompts/'+key+'*')
    print('==',a,'|',f)
    for fn in fns:
        if not os.path.exists(fn): continue
        for l in open(fn,encoding='utf-8'):
            if a.lower() in l.lower():
                print('  ',os.path.basename(fn),':',l.strip()[:900])
