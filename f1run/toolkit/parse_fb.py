# Parse "Final Batch of Public Companies" (29 Nov 2026) into fb/items_all.json
import openpyxl, json, re, collections, sys
wb = openpyxl.load_workbook('fb/src/Final Batch of Public Companies.xlsx')
STD = None; items = []; notes = []
for ws in wb.worksheets:
    rows = [list(r) for r in ws.iter_rows(values_only=True) if any(v not in (None, '') for v in r)]
    if not rows: notes.append(f'{ws.title}: empty'); continue
    hdr = [str(v).strip() if v is not None else '' for v in rows[0]]
    if 'Headquarters – City and country' in hdr:
        data = rows[1:]
        if hdr[0] in ('', 'Company Name') : hdr[0] = 'Template'
        if STD is None: STD = hdr
    else:                      # no header row (first row is data): use the most common column order
        data = rows; hdr = ['Template', 'Company Name', 'Geographic Reach', 'Headquarters – City and country'] + [h for h in (STD or []) if h not in ('Template', 'Company Name', 'Geographic Reach', 'Headquarters – City and country')]
        notes.append(f'{ws.title}: no header row, {len(data)} data rows; assumed order Template, Company Name, Geographic Reach, Headquarters')
    for n, r in enumerate(data):
        d = {}
        for h, v in zip(hdr, r):
            if h and h not in d: d[h] = v
            elif h: d[h + ' (2)'] = v
        name = str(d.get('Company Name') or '').strip()
        if not name: continue
        items.append({'tab': ws.title, 'row': n + 2, 'user_name': name, 'mark': str(d.get('Template') or '').strip(), 'sheet': {k: (v if isinstance(v, (int, float)) else (str(v).strip() if v is not None else '')) for k, v in d.items() if k not in ('Template',)}})
json.dump(items, open('fb/items_all.json', 'w'), indent=1, ensure_ascii=False)
print('items', len(items), 'tabs', len({i['tab'] for i in items})); [print(' ', n) for n in notes]
