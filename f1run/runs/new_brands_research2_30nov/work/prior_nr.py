# Match the sheet's brands to templates and contacts from earlier packs. Writes nr/prior.json
import json, glob, re, os, collections
R = '/home/user/rg42/f1run'
key = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', (s or '').lower()).replace('&', 'and'))
STOP = re.compile(r'\b(inc|corp|corporation|company|co|ltd|limited|plc|group|holdings|holding|s\.?a\.?|n\.?v\.?|ag|se|ab|publ|asa|oyj|spa|s\.p\.a\.|the)\b\.?', re.I)
k2 = lambda s: key(STOP.sub(' ', re.sub(r'\(.*?\)', '', s or '')))
items = json.load(open('nr/items_all.json'))
rows = {}; cont = {}
def walk(o, f):
    if isinstance(o, dict):
        if isinstance(o.get('brand'), str) and ('designation' in o or 'target_audience' in o):
            for nm in {o.get('brand'), o.get('user_name'), o.get('email_name')}:
                if nm: rows.setdefault(k2(nm), []).append((os.path.getmtime(f), f, o['brand']))
        if isinstance(o.get('people'), list) and (o.get('brand') or o.get('user_name')):
            ppl = [p for p in o['people'] if isinstance(p, dict) and p.get('email')]
            if ppl:
                for nm in {o.get('brand'), o.get('user_name')}:
                    if nm: cont.setdefault(k2(nm), []).append((os.path.getmtime(f), f, ppl))
        for v in o.values():
            if isinstance(v, (dict, list)): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)
for f in sorted(glob.glob(R + '/runs/**/*.json', recursive=True)) + sorted(glob.glob(R + '/out/*.json')):
    try: walk(json.load(open(f)), f)
    except Exception: pass
# contacts dicts keyed by brand name (e.g. {"Brand": {"people": [...]}})
for f in sorted(glob.glob(R + '/runs/**/*.json', recursive=True)):
    try: d = json.load(open(f))
    except Exception: continue
    if isinstance(d, dict):
        for b, v in d.items():
            if isinstance(v, dict) and isinstance(v.get('people'), list):
                ppl = [p for p in v['people'] if isinstance(p, dict) and p.get('email')]
                if ppl: cont.setdefault(k2(b), []).append((os.path.getmtime(f), f, ppl))
out = {}; nt = nc = 0; np_ = 0
for it in items:
    k = k2(it['user_name']); pr = sorted(rows.get(k, []), reverse=True); pc = sorted(cont.get(k, []), key=lambda x: x[0], reverse=True)
    ppl = {}
    for _, f, pp in pc:
        for p in pp: ppl.setdefault(p['email'].lower(), {'name': p.get('name'), 'title': p.get('title'), 'email': p['email'], 'src': os.path.relpath(f, R)})
    out[it['tab'] + '|' + str(it['row'])] = {'user_name': it['user_name'], 'prior': [os.path.relpath(f, R) + ' :: ' + b for _, f, b in pr[:2]], 'saved': list(ppl.values())}
    nt += bool(pr); nc += bool(ppl); np_ += len(ppl)
json.dump(out, open('nr/prior.json', 'w'), indent=1)
print('brands', len(items), 'with earlier template', nt, 'with saved contacts', nc, 'saved people', np_)
print(collections.Counter(min(len(v['saved']), 5) for v in out.values()))
print('need (to 5):', sum(max(0, 5 - len(v['saved'])) for v in out.values()), '| need (to 3):', sum(max(0, 3 - len(v['saved'])) for v in out.values()), '| need (to 2):', sum(max(0, 2 - len(v['saved'])) for v in out.values()))
print([ (v['user_name'], v['prior'][0][:60]) for v in out.values() if v['prior']][:25])
