import sys
from openpyxl import load_workbook
W='/home/user/rg42/reports/F1-NON-LISTED-PROSPECTS-ALL-SECTORS-v3-2026-11-23.xlsx'
names={n.lower() for n in sys.argv[1:]}
ws=load_workbook(W,read_only=True)['Prospects - All Sectors']; rows=ws.iter_rows(values_only=True); h=list(next(rows))
print(h[:12])
for r in rows:
    if r[0] and str(r[0]).strip().lower() in names:
        print(' || '.join(f'{a}={str(b)[:160]}' for a,b in zip(h,r) if b not in (None,'') and a in h[:10]))
