"""Usage: tier_sort.py <in.xlsx> <out.xlsx>      (venv python, -I)
The user's instruction of 29 Nov 2026: sort the brands by F1 Investment Category, Tier 1 first, then Tier 2, 3, 4, 5, and add
a tab with a quick summary of how many brands are on each tab.
  - every data tab is sorted by tier (Tier 1 ... Tier 5, then rows with no tier: "Unverified"); inside a tier the rows keep
    the order they had (priority score, highest first). No cell changes: rows are moved whole, with their formatting.
  - a Summary tab is put first: one line per sector tab with its number of brands and the split by tier, a total, and the
    two other tabs (All New Brands holds the same brands as the sector tabs together; Verification Required is counted apart).
Run it on the lead workbook after every build, before to_xls.py and list_page.py. Running it twice changes nothing."""
import copy, re, sys
import openpyxl
from openpyxl.styles import Alignment, Font

TIERS = ['Tier 1', 'Tier 2', 'Tier 3', 'Tier 4', 'Tier 5', 'No tier yet (Unverified)']
def rank(v):
    m = re.match(r'\s*Tier\s*([1-5])', str(v or '')); return int(m.group(1)) - 1 if m else 5

def main(src, dst):
    wb = openpyxl.load_workbook(src)
    if 'Summary' in wb.sheetnames: del wb['Summary']
    counts = []; head_style = None; moved = 0
    for ws in wb.worksheets:
        head = [c.value for c in ws[1]]; ti = head.index('F1 Investment Category'); ncol = ws.max_column
        if head_style is None: head_style = copy.copy(ws['A1']._style)
        rows = [[(c.value, copy.copy(c._style)) for c in r] for r in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=ncol)]
        rows = [r for r in rows if r[0][0] not in (None, '')]
        order = sorted(range(len(rows)), key=lambda i: (rank(rows[i][ti][0]), i))          # stable: the score order stays inside a tier
        if order != list(range(len(rows))):
            moved += 1
            for i, k in enumerate(order, start=2):
                for j, (v, st) in enumerate(rows[k], start=1):
                    c = ws.cell(i, j); c.value = v; c._style = st
        t = [0] * 6
        for r in rows: t[rank(r[ti][0])] += 1
        counts.append((ws.title, len(rows), t))
    sm = wb.create_sheet('Summary', 0)
    sm.append(['Tab', 'Number of brands'] + TIERS)
    sect = [c for c in counts if c[0][:2].isdigit()]
    for name, n, t in sect: sm.append([name, n] + t)
    tot = [sum(c[2][i] for c in sect) for i in range(6)]
    sm.append(['TOTAL of the sector tabs', sum(c[1] for c in sect)] + tot); total_row = sm.max_row
    sm.append([])
    for name, n, t in counts:
        if name == 'All New Brands': sm.append(['All New Brands (the same brands as the sector tabs, in one list)', n] + t)
    for name, n, t in counts:
        if name == 'Verification Required': sm.append(['Verification Required (finances not yet confirmed; not counted above)', n] + t)
    for j in range(1, 9):
        c = sm.cell(1, j); c._style = copy.copy(head_style); c.alignment = Alignment(wrap_text=True, vertical='center')
        sm.cell(total_row, j).font = Font(bold=True)
    sm.column_dimensions['A'].width = 66; sm.column_dimensions['B'].width = 14
    for col in 'CDEFGH': sm.column_dimensions[col].width = 12
    sm.row_dimensions[1].height = 44; sm.freeze_panes = 'A2'
    wb.active = 0
    for i, ws in enumerate(wb.worksheets): ws.sheet_view.tabSelected = (i == 0)       # one selected tab only, or Excel opens the tabs grouped
    wb.save(dst)
    print('tabs re-ordered:', moved, 'of', len(counts), '| sector tabs', len(sect), '| brands on them', sum(c[1] for c in sect), '| by tier', dict(zip(TIERS, tot)), '|', dst)

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
