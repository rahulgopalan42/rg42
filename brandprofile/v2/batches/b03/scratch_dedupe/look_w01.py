import json,glob,sys,os
from openpyxl import load_workbook
H='/home/user/rg42/brandprofile/v2'
names=[a.lower() for a in sys.argv[1:]]
for f in glob.glob(H+'/batches/b0*/*.jsonl'):
    for l in open(f,encoding='utf-8'):
        try: d=json.loads(l)
        except: continue
        if str(d.get('name','')).lower() in names:
            print('JL',os.path.basename(f),'|',d.get('name'),'|',d.get('website'),'|',d.get('hq_country'),'|',d.get('parent_immediate'),'/',d.get('parent_ultimate'),'|',str(d.get('desc'))[:220])
ws=load_workbook(H+'/../../reports/F1-NON-LISTED-PROSPECTS-ALL-SECTORS-v3-2026-11-23.xlsx',read_only=True)['Prospects - All Sectors']
rows=ws.iter_rows(values_only=True);h=list(next(rows))
for r in rows:
    if r[0] and str(r[0]).strip().lower() in names:
        d=dict(zip(h,r)); print('OLD','|',' | '.join(f"{k}={str(v)[:160]}" for k,v in d.items() if k and v and any(x in k for x in ['Company','Brand','Website','Head','Sector','Parent','Descr','Ownership'])))
