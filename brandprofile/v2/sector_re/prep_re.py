"""prep_re.py (venv python, -I): for every seed, what the project already holds. Writes in_<KEY>.jsonl (one line per seed: the check.py
result, whether a research record or a public-master row exists, and a summary of it) and have_<KEY>.jsonl (the full research records)."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(HERE); sys.path.insert(0, H); sys.path.insert(0, HERE)
import build as B, check as C, openpyxl
from register import norm, loose, aliases
import seeds
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
idx = {}
for lab, L in (('ranked', Q), ('verification', W), ('insufficient', I)):
    for d in L:
        for n in [d['name']] + list(d.get('aliases') or []):
            for a in aliases(str(n)):
                for k in {norm(a), loose(a)}:
                    if len(k) >= 3: idx.setdefault(k, (lab, d))
pub = {}
for f, lab in (('F1-PUBLIC-COMPANIES-MASTER-2026-11-15.xlsx', 'public master of 15 Nov'), ('F1-PUBLIC-COMPANIES-NEW-PARAMETERS-NEW-BRANDS-2026-11-19.xlsx', 'public new-parameters list of 19 Nov')):
    wb = openpyxl.load_workbook(os.path.join(os.path.dirname(os.path.dirname(H)), 'reports', f), read_only=True)
    for t in wb.sheetnames:
        rows = wb[t].iter_rows(values_only=True)
        try: h = [str(x) for x in next(rows)]
        except StopIteration: continue
        if 'Company Name' not in h: continue
        for r in rows:
            if r and r[0]:
                row = {h[i]: r[i] for i in range(min(len(h), len(r))) if r[i] not in (None, '')}; row['_sheet'] = lab + ', tab ' + t
                for a in aliases(str(r[0])):
                    for k in {norm(a), loose(a)}:
                        if len(k) >= 3: pub.setdefault(k, row)
print('research index', len(idx), '| public index', len(pub))
tot = collections.Counter()
for key, (scope, rows) in seeds.parse().items():
    out = []; have = []
    for s in rows:
        nm = s['name']; st, disp, src, hits = C.lookup(nm)
        s['check'] = {'dup': 'ALREADY DELIVERED' if src.startswith('delivered') else 'IN MASTER', 'f1': 'F1 PARTNER', 'listed': 'LISTED', 'possible': 'POSSIBLE', 'new': 'NEW'}[st] + ((' (' + (disp or '')[:70] + ('; ' + src[:60] if src else '') + ')') if st != 'new' else '')
        r = p = None
        for a in aliases(nm):
            for k in (norm(a), loose(a)):
                r = r or idx.get(k); p = p or pub.get(k)
        if r:
            lab, d = r; a = d['A']
            s['have_research'] = f"{lab}; {a['tier_txt']}; {a['priority']}; score {a['total']}; name in file: {B.clean(d['name'])}"
            have.append({k: v for k, v in d.items() if not k.startswith('_') and k != 'A'})
        if p:
            s['have_public'] = {k: (str(v)[:300] if isinstance(v, str) else v) for k, v in p.items() if k in ('Company Name', 'Headquarters – City and country', 'Stock Ticker / Exchange', 'Annual Revenue (USD)', 'Market Capitalization (USD)', 'Revenue Growth (YoY)', 'EBITDA / Operating Profit', 'Latest Financial Reporting Period', 'Financial & Corporate Sources', 'F1 Sponsorship Verification Source', '_sheet')}
        tot['seeds'] += 1; tot['research'] += bool(r); tot['public'] += bool(p); tot[s['check'].split(' (')[0]] += 1
        out.append(s)
    with open(os.path.join(HERE, f'in_{key}.jsonl'), 'w', encoding='utf-8') as f:
        for s in out: f.write(json.dumps(s, ensure_ascii=False, default=str) + '\n')
    with open(os.path.join(HERE, f'have_{key}.jsonl'), 'w', encoding='utf-8') as f:
        for d in have: f.write(json.dumps(d, ensure_ascii=False, default=str) + '\n')
    print(key, len(out), '| research records', len(have), '| public rows', sum(1 for s in out if s.get('have_public')), '|', dict(collections.Counter(s['check'].split(' (')[0] for s in out)))
print(dict(tot))
