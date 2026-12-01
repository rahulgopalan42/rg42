# Merge the rewritten target_audience (ta_00X.json) into the research rows; keep the first version as target_audience_v1.
import json, glob, os, re
for k in ('000', '001', '002'):
    tf = f'lre/rows/ta_{k}.json'; rf = f'lre/rows/lre_{k}_rows.json'
    if not os.path.exists(tf): print('missing', tf); continue
    ta = {t['user_name']: t for t in json.load(open(tf))}
    rows = json.load(open(rf)); n = 0
    for r in rows:
        t = ta.get(r['user_name'])
        if not t or not t.get('target_audience'): print('  no TA for', r['user_name']); continue
        r.setdefault('target_audience_v1', r['target_audience'])
        r['target_audience'] = t['target_audience'].strip()
        r['flags'] = [f for f in r.get('flags', []) if not str(f).startswith(('Audience basis:', 'Audience note:'))]
        r['flags'].append('Audience basis: ' + str(t.get('audience_basis', '')).strip()[:600])
        if (t.get('note') or '').strip(): r['flags'].append('Audience note: ' + t['note'].strip()[:400])
        r['audience_grid_links'] = t.get('grid_links', []); n += 1
    json.dump(rows, open(rf, 'w'), indent=1, ensure_ascii=False); print(rf, 'updated', n)
