import gzip,json,sys
d=json.load(gzip.open('data/brands.json.gz','rt',encoding='utf-8'))
names=set(n.lower() for n in sys.argv[1:])
for r in d:
  if str(r.get('brand','')).lower() in names: print('##',r['brand'],'|',r.get('country'),'|',r.get('sector'),'|',str(r.get('about',''))[:260]);print()
