# Daily paste lines for the F1 Follow Up flow: ~60 people a day, brands kept together, same order as the batches.
import json, glob, os, importlib.util, openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
RUNS = '/home/user/rg42/f1run/runs'; TK = '/home/user/rg42/f1run/toolkit'
spec = importlib.util.spec_from_file_location('v7a', f'{TK}/v7_assemble.py'); v7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v7)
PACKS = [('Public Companies Wave 1', 'wave1_15nov'), ('F1 Private Sheet - Batch 1', 'private_batch1_16nov')]
seen = set(); brands = []
for pack, d in PACKS:
    for f in sorted(glob.glob(f'{RUNS}/{d}/b[0-9][0-9]_contacts.json')):
        b = f"B{int(os.path.basename(f)[1:3]):02d}"
        for row in json.load(open(f))['rows']:
            ppl = []
            for p in [p for p in row['people'] if p.get('email')][:4]:
                k = p['email'].strip().lower()
                if k in seen: continue
                seen.add(k); ppl.append((p.get('name', ''), p.get('title', ''), p['email'].strip()))
            if ppl: brands.append((pack, b, row['brand'], ppl))
days = []; cur = []; n = 0
for br in brands:
    if n + len(br[3]) > 60 and cur: days.append(cur); cur = []; n = 0
    cur.append(br); n += len(br[3])
if cur: days.append(cur)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Daily lines'
ws.append(['Day', 'People', 'Brands', 'From', 'Copy this cell into "Emails"', 'Date run'])
for i, day in enumerate(days, 1):
    em = [p[2] for br in day for p in br[3]]
    src = f"{day[0][0].split(' - ')[0].replace('Public Companies ', '')} {day[0][1]} to {day[-1][0].split(' - ')[0].replace('Public Companies ', '')} {day[-1][1]}"
    ws.append([f'Day {i:02d}', len(em), ', '.join(br[2] for br in day), src, '; '.join(em), ''])
for c in ws[1]: c.font = Font(bold=True)
for col, w in zip('ABCDEF', (8, 8, 60, 30, 90, 12)): ws.column_dimensions[col].width = w
for r in ws.iter_rows(min_row=2):
    r[2].alignment = Alignment(wrap_text=True, vertical='top'); r[4].alignment = Alignment(vertical='top'); r[4].fill = PatternFill('solid', fgColor='FFF2CC')
ws.freeze_panes = 'A2'
ws2 = wb.create_sheet('Who is in each day')
ws2.append(['Day', 'Brand', 'Name', 'Title', 'Email'])
for i, day in enumerate(days, 1):
    for br in day:
        for p in br[3]: ws2.append([f'Day {i:02d}', br[2], p[0], p[1], p[2]])
for c in ws2[1]: c.font = Font(bold=True)
for col, w in zip('ABCDE', (8, 28, 24, 40, 36)): ws2.column_dimensions[col].width = w
out = 'F1 Follow-ups - Daily lines (60 a day).xlsx'
wb.save(out)
print('days', len(days), 'people', sum(len(p) for d in days for b in d for p in [b[3]]), 'max', max(sum(len(b[3]) for b in d) for d in days), 'min', min(sum(len(b[3]) for b in d) for d in days))
