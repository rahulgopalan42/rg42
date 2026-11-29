"""Compare an .xls against the .xlsx it was converted from: tab names, sizes, every cell value, fills and frozen panes."""
import sys, xlrd, openpyxl
from collections import Counter
xlsx, xls = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(xlsx, read_only=True)
bk = xlrd.open_workbook(xls, formatting_info=True)
print('tabs xlsx', len(wb.sheetnames), '| tabs xls', bk.nsheets, '| names equal', wb.sheetnames == bk.sheet_names())
diff = 0; cells = 0; rows_total = 0; longest = 0; trunc = 0; examples = []
def n(v):
    if v is None: return ''
    if isinstance(v, bool): return v
    if isinstance(v, (int, float)): return round(float(v), 6)
    return str(v).replace('\r\n', '\n')
for name in wb.sheetnames:
    ws = wb[name]; sh = bk.sheet_by_name(name); r = 0
    for r, row in enumerate(ws.iter_rows(values_only=True)):
        for c, v in enumerate(row):
            a = n(v); b = n(sh.cell_value(r, c)) if r < sh.nrows and c < sh.ncols else ''
            cells += 1
            if isinstance(a, str): longest = max(longest, len(a))
            if a != b:
                diff += 1
                if isinstance(a, str) and isinstance(b, str) and a.startswith(b[:200]) and len(b) < len(a): trunc += 1
                if len(examples) < 6: examples.append((name, r + 1, c + 1, repr(a)[:90], repr(b)[:90]))
    rows_total += r + 1
    if sh.nrows != r + 1: print('ROW COUNT DIFFERS', name, r + 1, sh.nrows)
print('rows', rows_total, '| cells compared', cells, '| cells that differ', diff, '| of which cut short', trunc, '| longest text', longest)
for e in examples: print('DIFF', e)
# formatting: fills on the first tab and frozen panes
sh = bk.sheet_by_index(0); fills = Counter()
for r in range(sh.nrows):
    xf = bk.xf_list[sh.cell_xf_index(r, 0)]; fills[bk.colour_map.get(xf.background.pattern_colour_index)] += 1
print('first-column fill colours on tab 1 (xls):', fills.most_common(6))
import struct
from xlrd import compdoc
st = compdoc.CompDoc(open(xls, 'rb').read()).get_named_stream('Workbook'); pos = 0; w2 = []; panes = []
while pos + 4 <= len(st):
    rid, ln = struct.unpack_from('<HH', st, pos); body = st[pos + 4:pos + 4 + ln]; pos += 4 + ln
    if rid == 0x023E and ln >= 2: w2.append(struct.unpack_from('<H', body)[0])
    elif rid == 0x0041 and ln >= 8: panes.append(struct.unpack_from('<HHHH', body)[:2])
print('tabs with a frozen header (read from the file records):', sum(1 for o in w2 if o & 0x08), 'of', len(w2), '| frozen columns and rows:', sorted(set(panes)))
print('filter ranges:', sum(1 for n in bk.name_obj_list if 'FilterDatabase' in n.name), '| col widths tab 1:', [sh.colinfo_map[i].width // 256 for i in sorted(sh.colinfo_map)[:8]])
