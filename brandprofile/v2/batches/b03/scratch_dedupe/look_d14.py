import json,glob,sys,gzip
names=[n.lower() for n in sys.argv[1:]]
for f in glob.glob('v2/batches/b0*/*.jsonl')+glob.glob('v2/batches/b0*/*/*.jsonl'):
  try: lines=open(f,encoding='utf-8')
  except: continue
  for l in lines:
    try: r=json.loads(l)
    except: continue
    if not isinstance(r,dict): continue
    nm=str(r.get('company') or r.get('name') or r.get('brand') or '').lower()
    if nm in names:
      print('##',f.split('/')[-1],'|',nm,'|',r.get('country') or r.get('hq'),'|',r.get('website') or r.get('domain'),'|',str(r.get('description') or r.get('about') or r.get('notes') or '')[:250])
try:
  d=json.load(gzip.open('data/brands.json.gz','rt',encoding='utf-8'))
  for r in d:
    if str(r.get('brand','')).lower() in names: print('@@older',r['brand'],'|',r.get('country'),'|',r.get('sector'),'|',str(r.get('about',''))[:250])
except Exception as e: print('err',e)
