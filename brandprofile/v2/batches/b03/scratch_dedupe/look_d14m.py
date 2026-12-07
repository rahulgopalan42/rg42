import openpyxl,sys
names=set(a.lower() for a in sys.argv[1:])
for f in ['reports/PRIVATE NEW- 27_11 - TABS WITH NO MARKINGS.xlsx','reports/PRIVATE NEW- 27_11 - X MARKED ONLY.xlsx']:
  wb=openpyxl.load_workbook(f,read_only=True)
  for ws in wb.worksheets:
    for row in ws.iter_rows(values_only=True):
      cells=[str(c) for c in row if c is not None]
      if any(c.strip().lower() in names for c in cells[:3]): print(ws.title,'|',' | '.join(cells)[:400])
