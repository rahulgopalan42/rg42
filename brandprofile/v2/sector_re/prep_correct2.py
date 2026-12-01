"""prep_correct2.py <per file>   (system python): after the second independent check (z_re_top_5 and later), writes
cin_re_u_<x>.jsonl (the newest record of each checked developer with the checker's lines) and prompts/c_re_u_<x>.txt (the corrector
prompt of the first round). The corrector writes u_re_<x>.jsonl, which build_re.py reads last."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); per = int(sys.argv[1])
recs = {}
for pat in ('re*.jsonl', 'd_*.jsonl', 'c_re_top_*.jsonl', 't_d_*.jsonl'):
    for p in sorted(glob.glob(os.path.join(HERE, pat))):
        for l in open(p, encoding='utf-8'):
            if l.strip().startswith('{'):
                try: d = json.loads(l)
                except Exception: continue
                if d.get('name'): recs[d['name']] = d
checks = {}
for p in sorted(glob.glob(os.path.join(HERE, 'z_re_top_*.jsonl'))):
    n = int(re.search(r'z_re_top_(\d+)\.jsonl$', p).group(1))
    if n < 5: continue
    for l in open(p, encoding='utf-8'):
        if l.strip().startswith('{'):
            try: x = json.loads(l)
            except Exception: continue
            if x.get('name'): checks.setdefault(x['name'], []).append(x)
rows = []; miss = []
for nm, ch in checks.items():
    d = recs.get(nm) or next((v for k, v in recs.items() if k.lower() == nm.lower()), None)
    if not d: miss.append(nm); continue
    rows.append({'record': d, 'checks': ch})
print('checked developers', len(rows), '| with no flagged claim', sum(1 for r in rows if all(c.get('field') == 'done' for c in r['checks'])), '| no record matched', miss)
tpl = open(os.path.join(HERE, 'prompts', 'c_re_top_a.txt'), encoding='utf-8').read()
for i in range(0, len(rows), per):
    part = rows[i:i + per]; x = 'cdefgh'[i // per]
    with open(os.path.join(HERE, f'cin_re_u_{x}.jsonl'), 'w', encoding='utf-8') as f:
        for r in part: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    t = tpl.replace('KEY: c_re_top_a', f'KEY: c_re_u_{x}').replace('cin_re_top_a.jsonl', f'cin_re_u_{x}.jsonl').replace('c_re_top_a.jsonl', f'u_re_{x}.jsonl')
    t, n = re.subn(r'has \d+ lines', f'has {len(part)} lines', t); assert n == 1
    open(os.path.join(HERE, 'prompts', f'c_re_u_{x}.txt'), 'w', encoding='utf-8').write(t)
    print(f'c_re_u_{x}', len(part), [r['record']['name'] for r in part])
