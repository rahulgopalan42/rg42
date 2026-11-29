"""queue files (in_hNN.jsonl) for the names the completeness audits found nowhere: auditq.py <first number> <rows per file>"""
import json, glob, re, sys
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
from register import norm
start, per = int(sys.argv[1]), int(sys.argv[2]); queued = set()
for p in glob.glob('in_[qfgeh]*.jsonl'):
    for l in open(p):
        try: queued.add(norm(json.loads(l)['name']))
        except Exception: pass
rows = []
for p in sorted(glob.glob('disc_x0*.jsonl')):
    for l in open(p):
        try: d = json.loads(l)
        except Exception: continue
        if not d.get('name') or norm(d['name']) in queued: continue
        if str(d.get('check')) != 'NEW' or not str(d.get('stage', '')).startswith('not researched') or re.match(r'(?i)\s*(KNOWN|below)', str(d.get('why', ''))): continue   # true misses only
        queued.add(norm(d['name']))
        rows.append({'name': d['name'], 'website': d.get('website', ''), 'hq_country': d.get('hq_country', ''), 'sector': d.get('sector', ''), 'subsector': d.get('subsector', ''), 'figure': d.get('figure', ''), 'metric': d.get('metric', ''), 'usd_m': d.get('usd_m'), 'source': d.get('source', ''), 'via': 'Independent web research', 'audit': p[5:-6]})
T = open('prompts/h01_queue.txt').read(); new = []; n = start
for i in range(0, len(rows), per):
    part = rows[i:i + per]
    if len(part) < 15 and new:                      # a short remainder joins the previous file
        with open(f'in_h{n - 1:02d}.jsonl', 'a') as f:
            for r in part: f.write(json.dumps(r, ensure_ascii=False) + '\n')
        break
    with open(f'in_h{n:02d}.jsonl', 'w') as f:
        for r in part: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    k = f'h{n:02d}_queue'; t = T.replace('h01_queue', k).replace('in_h01.jsonl', f'in_h{n:02d}.jsonl').replace('scratch_h01', f'scratch_h{n:02d}')
    t = t.replace('these are companies on the Hurun Global Unicorn Index 2026 or the Wikipedia unicorn list that no research stream had found, each with a stated valuation of USD 1bn or more; check that each is still unlisted, find its latest funding round and valuation on a page, and read its news page', 'these are companies that a completeness audit found on an independent ranking and that no research stream had found, each with the figure the ranking gives; check that each is unlisted and read its news page')
    open(f'prompts/{k}.txt', 'w').write(t); new.append(k); print(k, len(part), part[0]['name'], '|', part[0]['audit']); n += 1
P = open('pending.txt').read().split(); open('pending.txt', 'w').write('\n'.join(new + P) + '\n'); print('added', new, '| rows', len(rows))
