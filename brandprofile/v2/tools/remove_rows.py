"""Usage: remove_rows.py <in.xlsx> <out.xlsx> <names.json>      (venv python, -I)
Takes rows off a delivered workbook and changes nothing else: every tab, every remaining cell and its formatting stay as they
were. names.json is user_removed_applied.json (a list whose entries start with the company name as it stands in column A) or a
plain list of names. Used on 29 Nov 2026 when the user asked for the brands on two of their sheets to be removed "just" from the
list: a fresh consolidated.py build gives the same rows in the same order but re-words two text cells on other rows."""
import copy, json, sys
import openpyxl
from openpyxl.utils import get_column_letter

def main(src, dst, names):
    gone = {(x[0] if isinstance(x, list) else x) for x in json.load(open(names, encoding='utf-8'))}
    wb = openpyxl.load_workbook(src); total = 0
    for ws in wb.worksheets:
        last = ws.max_row; ncol = ws.max_column
        rows = [[(c.value, copy.copy(c._style)) for c in r] for r in ws.iter_rows(min_row=2, max_row=last, max_col=ncol)]
        kept = [r for r in rows if r[0][0] not in gone]; cut = len(rows) - len(kept)
        if not cut: continue
        total += cut
        if not kept: raise SystemExit(f'tab "{ws.title}" would be left empty; rebuild with consolidated.py instead')
        for i, r in enumerate(kept, start=2):
            for j, (v, st) in enumerate(r, start=1):
                c = ws.cell(i, j); c.value = v; c._style = st
        ws.delete_rows(len(kept) + 2, cut)
        for i in range(len(kept) + 2, last + 1): ws.row_dimensions.pop(i, None)
        if ws.auto_filter.ref: ws.auto_filter.ref = f'A1:{get_column_letter(ncol)}{len(kept) + 1}'
        if ws.sheet_properties.tabColor is not None and not any(str(r[-1][0] or '').startswith('Yes') for r in kept): ws.sheet_properties.tabColor = None
        print(f'  {ws.title}: {len(rows)} -> {len(kept)}')
    wb.save(dst); print('rows taken off across all tabs:', total, '|', dst)

if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3])
