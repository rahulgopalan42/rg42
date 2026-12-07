import json,glob,sys
names=set(sys.argv[1:])
seen=set()
for f in sorted(glob.glob('/home/user/rg42/brandprofile/v2/batches/b03/watch_h*_queue.jsonl')+glob.glob('/home/user/rg42/brandprofile/v2/batches/b03/h*_queue.jsonl')):
    for l in open(f):
        try: r=json.loads(l)
        except: continue
        n=r.get('name')
        if n in names and n not in seen:
            seen.add(n)
            print('*',n,'|',r.get('website'),'|',r.get('hq_country'),'|',r.get('subsector'),'|',(r.get('desc') or '')[:220],'| par:',r.get('parent_immediate'),'/',r.get('parent_ultimate'),'| al:',r.get('aliases'))
print('missing',names-seen)
