# Removes one grid name from the name lists in row fields. Usage: python3.13 -I drop_grid_name.py "Skip (Alpine)" file1.json [file2.json ...]
import json, sys, re
name = sys.argv[1]
def fix(t):
    if name not in t: return t
    t2 = t.replace(name + ', ', '')                      # A, X, B and C  ->  A, B and C
    if name in t2:                                       # ... B and X.   or  ... B, and X.
        m = re.search(r',? and ' + re.escape(name), t2)
        if m:
            head = t2[:m.start()]; tail = t2[m.end():]
            i = head.rfind(', ')
            j = max(head.rfind(': '), head.rfind('. '))
            if i > j: head = head[:i] + ' and ' + head[i + 2:]   # last comma of the list becomes "and"
            t2 = head + tail
    return t2
for f in sys.argv[2:]:
    rows = json.load(open(f)); n = 0
    for r in rows:
        for k in ('target_audience', 'market_overlap', 'market_reference', 'shared_values', 'f1_audience'):
            v = r.get(k) or ''; nv = fix(v)
            if nv != v:
                r[k] = nv; n += 1; r.setdefault('flags', []).append(f"Corrected 29 Nov 2026: {name} removed from the email (roster error: Skip at Alpine is Unilever's laundry brand, a regional partner, not a food delivery brand).")
                print(f, r['brand'], '->', nv[nv.find(':', 20) - 60: nv.find(':', 20) + 150])
    if n: json.dump(rows, open(f, 'w'), indent=1, ensure_ascii=False)
