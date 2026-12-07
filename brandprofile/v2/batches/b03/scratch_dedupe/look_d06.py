import json,glob,sys
names=sys.argv[1:]; seen=set()
for f in sorted(glob.glob('batches/b0*/*.jsonl')):
  for l in open(f,errors='ignore'):
    try: j=json.loads(l)
    except: continue
    if not isinstance(j,dict): continue
    nm=str(j.get('name') or j.get('company') or '')
    if nm in names and nm not in seen:
      t=' '.join(str(v) for k,v in j.items() if isinstance(v,str) and len(v)>40)
      if len(t)<80: continue
      seen.add(nm); print('##',nm,'|',j.get('website'),'|',j.get('country') or j.get('hq'),'|',t[:500]); print()
