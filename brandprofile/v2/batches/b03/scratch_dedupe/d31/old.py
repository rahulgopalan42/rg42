import gzip,json,sys
S=json.load(gzip.open('/home/user/rg42/brandprofile/data/brands.json.gz','rt'))
names=set()
for f in ['within_16','within_17']:
    for l in open('/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'+f):
        p=[x.strip() for x in l.split('|')]
        if p[3]=='older sheet': names.add(p[1])
        if p[6]=='older sheet': names.add(p[4])
for r in S:
    if r['brand'] in names:
        print(r['brand'],'|',r['country'],'|',r['subsector'],'|',r.get('loc',''),'|',(r['about'] or '')[:200])
