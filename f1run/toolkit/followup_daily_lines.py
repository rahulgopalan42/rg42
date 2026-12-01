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
# Brands to leave out (already replied / in talks). Days stay the same; the brand's people are just removed from its day.
EXF = 'fu/exclude_brands.json'
EXCL = {b.lower() for b in json.load(open(EXF))} if os.path.exists(EXF) else set()
FREE = {'gmail.com', 'outlook.com', 'hotmail.com', 'yahoo.com', 'icloud.com', 'me.com', 'live.com'}
XDOM = {p[2].split('@')[-1].lower() for d in days for br in d if br[2].lower() in EXCL for p in br[3]} - FREE
removed = []
def keep(br):
    if br[2].lower() in EXCL: removed.append((br[2], len(br[3]))); return None
    ppl = [p for p in br[3] if p[2].split('@')[-1].lower() not in XDOM]
    if len(ppl) < len(br[3]): removed.append((br[2] + ' (same email domain)', len(br[3]) - len(ppl)))
    return (br[0], br[1], br[2], ppl) if ppl else None
days = [[k for k in (keep(br) for br in d) if k] for d in days]
import math
from openpyxl.styles import Border, Side
from openpyxl.utils import get_column_letter
THIN = Side(style='thin', color='BFBFBF'); BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD_FILL = PatternFill('solid', fgColor='1F3864'); HEAD_FONT = Font(bold=True, color='FFFFFF', size=11)
BAND = PatternFill('solid', fgColor='F2F2F2'); YELLOW = PatternFill('solid', fgColor='FFF2CC')
WRAP = Alignment(wrap_text=True, vertical='top'); CENTER = Alignment(wrap_text=True, vertical='top', horizontal='center')


def lines(text, width):                       # rough number of wrapped lines in a cell of this column width
    return max(1, math.ceil(len(str(text or '')) / max(1, width * 1.15)))


def table(ws, start_row, headers, widths, rows, centre=(), yellow=None, small=()):
    for j, (h, w) in enumerate(zip(headers, widths), 1):
        c = ws.cell(row=start_row, column=j, value=h); c.fill = HEAD_FILL; c.font = HEAD_FONT; c.alignment = CENTER; c.border = BOX
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.row_dimensions[start_row].height = 30
    for i, row in enumerate(rows, 1):
        r = start_row + i
        for j, v in enumerate(row, 1):
            c = ws.cell(row=r, column=j, value=v); c.border = BOX
            c.alignment = CENTER if j in centre else WRAP
            if j in small: c.font = Font(size=10)
            if yellow == j: c.fill = YELLOW
            elif i % 2 == 0: c.fill = BAND
        ws.row_dimensions[r].height = max(15.5 * lines(v, widths[j - 1]) if j not in small else 13.5 * lines(v, widths[j - 1] * 1.15) for j, v in enumerate(row, 1)) + 6
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1)
    ws.auto_filter.ref = f'A{start_row}:{get_column_letter(len(headers))}{start_row + len(rows)}'


wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Daily send list'
ws['A1'] = 'F1 Follow-ups: daily send list'; ws['A1'].font = Font(bold=True, size=16, color='1F3864')
ws.merge_cells('A1:E1')
steps = ('How to use it each day:  1) Find the next day with no date.  2) Click its yellow cell and press Cmd+C.  '
         '3) Power Automate: My flows > F1 Follow Up > Run.  4) Emails: Cmd+V.  Test email or NO: type NO.  5) Run flow.  '
         '6) Type today\'s date in "Date sent".')
ws['A2'] = steps; ws['A2'].alignment = WRAP; ws['A2'].font = Font(size=11); ws.merge_cells('A2:E2'); ws.row_dimensions[2].height = 36
rows = []
for i, day in enumerate(days, 1):
    em = [p[2] for br in day for p in br[3]]
    rows.append([f'Day {i:02d}', '', len(em), ', '.join(br[2] for br in day), '; '.join(em)])
table(ws, 4, ['Day', 'Date sent', 'People', 'Companies in this day', 'Emails: copy this yellow cell'], [10, 13, 9, 50, 100], rows, centre=(1, 2, 3), yellow=5, small=(5,))
ws.sheet_view.zoomScale = 100

ws2 = wb.create_sheet('Who is in each day')
rows2 = [[f'Day {i:02d}', br[2], p[0], p[1], p[2]] for i, day in enumerate(days, 1) for br in day for p in br[3]]
table(ws2, 1, ['Day', 'Company', 'Name', 'Job title', 'Email'], [10, 30, 24, 42, 38], rows2, centre=(1,))

ws3 = wb.create_sheet('Removed companies')
table(ws3, 1, ['Company', 'People removed'], [44, 16], [[b[0], b[1]] for b in removed], centre=(2,))
out = 'F1 Follow-ups - Daily lines (60 a day).xlsx'
wb.save(out)
print('removed', len(removed), sum(r[1] for r in removed)); print('days', len(days), 'people', sum(len(b[3]) for d in days for b in d))
