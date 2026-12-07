import gzip,json,sys
d=json.load(gzip.open('/home/user/rg42/brandprofile/data/brands.json.gz','rt'))
names=[n.strip().lower() for n in sys.argv[1].split('|')]
for r in d:
    if str(r.get('brand','')).strip().lower() in names:
        print('OLD |',r['brand'],'|',r.get('country'),'|',r.get('tab'),'|',str(r.get('about'))[:260])
dec=[json.loads(l) for l in open('/home/user/rg42/brandprofile/v2/batches/b03/dedupe_decisions.jsonl')]
for x in dec:
    if str(x.get('b','')).lower() in names or str(x.get('a','')).lower() in names:
        print('DEC |',x['a'],'|',x['b'],'|',x['decision'],'|',x.get('why'))
