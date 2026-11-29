"""Usage: remove_rows.py <in.xlsx> <out.xlsx> <names.json or -> [--drop-older] [--plain]      (venv python, -I)
Takes rows off a delivered workbook and changes nothing else in the rows that stay: same cells, same order, same scores.
  names.json    user_removed_applied.json (entries start with the company name as it stands in column A) or a plain list
                of names; "-" for none
  --drop-older  also takes off the rows that came from the user's older sheet ("Where It Came From" starts "Your older
                sheet"), leaving only what the research found
  --plain       removes every colour from the data rows and from the tabs (the header keeps its fill)
Used on 29 Nov 2026: first to remove the brands on two of the user's sheets, then, when the user said they wanted only the
brands the research had generated and read the colours as markings, with --drop-older --plain. A fresh consolidated.py build
gives the same rows but re-words two text cells and can move the score of a record that shares a news entry with another."""
import copy, json, sys
import openpyxl
from openpyxl.utils import get_column_letter

def main(src, dst, names, drop_older=False, plain=False):
    gone = set() if names == '-' else {(x[0] if isinstance(x, list) else x) for x in json.load(open(names, encoding='utf-8'))}
    wb = openpyxl.load_workbook(src); total = 0
    for ws in wb.worksheets:
        last = ws.max_row; ncol = ws.max_column; head = [c.value for c in ws[1]]
        src_col = head.index('Where It Came From') if 'Where It Came From' in head else None
        rows = [[(c.value, copy.copy(c._style)) for c in r] for r in ws.iter_rows(min_row=2, max_row=last, max_col=ncol)]
        older = lambda r: drop_older and src_col is not None and str(r[src_col][0] or '').startswith('Your older sheet')
        kept = [r for r in rows if r[0][0] not in gone and not older(r)]; cut = len(rows) - len(kept)
        if not kept: raise SystemExit(f'tab "{ws.title}" would be left empty; rebuild with consolidated.py instead')
        if cut or plain:
            for i, r in enumerate(kept, start=2):
                for j, (v, st) in enumerate(r, start=1):
                    if plain: st.fillId = 0
                    c = ws.cell(i, j); c.value = v; c._style = st
        if cut:
            total += cut; ws.delete_rows(len(kept) + 2, cut)
            for i in range(len(kept) + 2, last + 1): ws.row_dimensions.pop(i, None)
            if ws.auto_filter.ref: ws.auto_filter.ref = f'A1:{get_column_letter(ncol)}{len(kept) + 1}'
            print(f'  {ws.title}: {len(rows)} -> {len(kept)}')
        if plain or (ws.sheet_properties.tabColor is not None and not any(str(r[-1][0] or '').startswith('Yes') for r in kept)): ws.sheet_properties.tabColor = None
    wb.save(dst); print('rows taken off across all tabs:', total, '|', dst)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    main(a[0], a[1], a[2], '--drop-older' in sys.argv, '--plain' in sys.argv)
