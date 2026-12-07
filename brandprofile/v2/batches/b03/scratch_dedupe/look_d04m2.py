import json,glob,sys
names=sys.argv[1:]
for f in glob.glob('batches/b0*/*.jsonl'):
  for l in open(f,errors='ignore'):
    try: j=json.loads(l)
    except: continue
    if not isinstance(j,dict): continue
    nm=str(j.get('name') or j.get('company') or j.get('Company Name') or '')
    if nm in names:
      s={k:(str(v)[:220]) for k,v in j.items() if k.lower() in ('name','company','website','domain','country','hq','description','what','owner','ownership','parent','notes','note','summary','sector','business')}
      print(f.split('/')[-1],'|',json.dumps(s,ensure_ascii=False)[:700])
