# Merge rewritten fields (fb10/out/o*.json) into copies of the fb rows (fb10/rows). Reports rows still missing.
import json, glob, os, re
NEW = {}
for f in sorted(glob.glob('fb10/out/o*.json')):
    try:
        for t in json.load(open(f)): NEW[t['user_name']] = t
    except Exception as e: print('bad', f, e)
miss = []
for f in sorted(glob.glob('fb/rows/fb_[0-9][0-9][0-9]_rows.json')):
    rows = json.load(open(f))
    for r in rows:
        if r.get('skip') or any(str(x).startswith('DECLINED') for x in r.get('flags', [])): continue
        t = NEW.get(r['user_name'])
        if not t or not t.get('target_audience') or not t.get('market_alignment') or not t.get('category'): miss.append(r['user_name']); continue
        r['target_audience_v9'] = r.get('target_audience'); r['market_overlap_v9'] = r.get('market_overlap')
        r['category'] = t['category'].strip(); r['target_audience'] = t['target_audience'].strip(); r['market_alignment'] = t['market_alignment'].strip()
    json.dump(rows, open('fb10/rows/' + os.path.basename(f), 'w'), indent=1, ensure_ascii=False)
print('merged', len(NEW), 'missing', len(miss)); print(miss[:20])
