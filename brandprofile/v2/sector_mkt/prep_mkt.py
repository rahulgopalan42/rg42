"""prep_mkt.py [task keys ...]      (venv python, -I)
For each research assignment of tasks.py writes din_<task>.jsonl (each named company with what the project already holds: the
duplicate check against the user's sheets and the Formula 1 roster, the row of the user's public-company workbooks, and the
November research record) and prompts/<task>.txt. Without arguments it prepares every task."""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(HERE); sys.path.insert(0, H); sys.path.insert(0, HERE)
import build as B, check as C, openpyxl
from register import norm, loose, aliases
import tasks as TK
SEARCHES = 6
def keys(n): return [k for a in aliases(str(n)) for k in (norm(a), loose(a)) if len(k) >= 3]
EXCL = set()
for _n in json.load(open(os.path.join(HERE, 'exclude_names.json'), encoding='utf-8')): EXCL |= {norm(x) for x in aliases(str(_n)) if len(norm(x)) >= 3}
def main(only):
    D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
    idx = {}
    for lab, L in (('ranked', Q), ('verification', W), ('insufficient', I)):
        for d in L:
            for n in [d['name']] + list(d.get('aliases') or []):
                for k in keys(n): idx.setdefault(k, (lab, d))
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
                    for k in keys(r[0]): pub.setdefault(k, row)
    tot = collections.Counter()
    for t in TK.T:
        if only and t not in only: continue
        rows = []
        for s in TK.parse(t):
            nm = s['name']
            if {norm(x) for x in aliases(nm) if len(norm(x)) >= 3} & EXCL: print('  REFUSED (on the networking workbook):', nm); continue
            st, disp, src, hits = C.lookup(nm)
            s['check'] = {'dup': 'ALREADY DELIVERED' if src.startswith('delivered') else 'IN MASTER', 'f1': 'F1 PARTNER', 'listed': 'LISTED', 'possible': 'POSSIBLE', 'new': 'NEW'}[st] + ((' (' + (disp or '')[:70] + ('; ' + src[:60] if src else '') + ')') if st != 'new' else '')
            r = next((idx[k] for k in keys(nm) if k in idx), None); p = next((pub[k] for k in keys(nm) if k in pub), None)
            if p:
                s['have_public'] = {k: (str(v)[:300] if isinstance(v, str) else v) for k, v in p.items() if k in ('Company Name', 'Headquarters – City and country', 'Stock Ticker / Exchange', 'Annual Revenue (USD)', 'Market Capitalization (USD)', 'Revenue Growth (YoY)', 'EBITDA / Operating Profit', 'Latest Financial Reporting Period', 'Financial & Corporate Sources', 'F1 Sponsorship Verification Source', '_sheet')}
            if r:
                lab, d = r
                s['existing_record'] = {k: v for k, v in d.items() if not k.startswith('_') and k != 'A'}
                s['existing_record_is'] = f"the November research record ({lab}; name in file: {B.clean(d['name'])}): check it is the same company, keep its sourced facts, refresh and extend"
            tot['names'] += 1; tot['research'] += bool(r); tot['public'] += bool(p); tot[s['check'].split(' (')[0]] += 1
            rows.append(s)
        with open(os.path.join(HERE, f'din_{t}.jsonl'), 'w', encoding='utf-8') as f:
            for s in rows: f.write(json.dumps(s, ensure_ascii=False, default=str) + '\n')
        open(os.path.join(HERE, 'prompts', t + '.txt'), 'w', encoding='utf-8').write(f"""KEY: {t}
WebSearch limit: {SEARCHES} in total (WebFetch is not limited).

Read /home/user/rg42/brandprofile/v2/sector_mkt/brief_mkt.md and do exactly what it says.
Your input is /home/user/rg42/brandprofile/v2/sector_mkt/din_{t}.jsonl: {len(rows)} named companies ({'; '.join(r['name'] for r in rows)}).
Write {t}.jsonl (one deep record per company), mleft_{t}.jsonl, mf1_{t}.jsonl and mnotes_{t}.txt in the same folder.
Today is 1 December 2026.
""")
        print(t, len(rows), '| research record', sum(1 for r in rows if r.get('existing_record')), '| public row', sum(1 for r in rows if r.get('have_public')), '|', dict(collections.Counter(r['check'].split(' (')[0] for r in rows)))
    print(dict(tot))
if __name__ == '__main__':
    main(set(sys.argv[1:]))
