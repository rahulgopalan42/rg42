"""sumrounds.py <first h number> <last h number>      (venv python, -I)
Rule 3 of brief_b04.md (the user's rule): cumulative equity counts, from a total a page states or from the rounds added up.
From h522 to h535 (7 Dec 2026) my launch text wrongly told researchers not to add rounds, so their records list rounds one by one
and the scorer, which takes the latest figure per metric, sees only the last round. This writes batches/b03/ver_s01.jsonl: for each
MAIN or WATCH record of those files with two or more equity rounds, all read on a page, none of them a stated total, a patch that
adds the sum as one more equity_funding entry (value_orig lists the rounds and says the sum is mine). Nothing else is changed.
Skipped: records where an entry looks like a total ("total", "to date", "cumulative", "in all", "altogether", "raised so far"),
where two entries repeat one round, or where a source is not a web address (a database row or a search summary)."""
import json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import score as S
bd = os.path.join(H, 'batches', 'b03'); a, b = int(sys.argv[1]), int(sys.argv[2])
TOTAL = re.compile(r'(?i)\btotal|to date|cumulative|in all\b|altogether|so far|overall|since (its )?(founding|inception)|lifetime|bringing|across|combined|aggregate|including|\bsum\b|rounds\b|\+')
out = []; skipped = []
for n in range(a, b + 1):
    for pfx in ('', 'watch_'):
        p = os.path.join(bd, f'{pfx}h{n}_queue.jsonl')
        if not os.path.exists(p): continue
        for l in open(p, encoding='utf-8'):
            l = l.strip()
            if not l.startswith('{'): continue
            try: d = json.loads(l)
            except Exception: continue
            E = [f for f in (d.get('fin') or []) if isinstance(f, dict) and str(f.get('metric')).lower() == 'equity_funding' and S.num(f.get('usd_m')) and not S.unverified_figure(f)]      # database rows and search summaries are left aside
            if len(E) < 2: continue
            if any(TOTAL.search(str(f.get('value_orig')) + ' ' + str(f.get('period'))) for f in E): skipped.append((d['name'], 'a page-stated total among them: the largest figure stands')); continue
            keys = {(round(S.num(f['usd_m']), 1), str(f.get('period'))) for f in E}
            if len(keys) < len(E): skipped.append((d['name'], 'two entries repeat one round')); continue
            E.sort(key=lambda f: (S.year(f.get('period')) or S.year(f.get('published')) or 0))
            tot = round(sum(S.num(f['usd_m']) for f in E), 1); last = E[-1]
            if tot <= max(S.num(f['usd_m']) for f in E): continue
            out.append({'name': d['name'], 'fin': [{'metric': 'equity_funding', 'usd_m': tot, 'period': str(last.get('period') or ''), 'published': str(last.get('published') or ''),
                        'kind': 'reported' if all(str(f.get('kind')).lower() == 'reported' for f in E) else 'estimated', 'source': str(last.get('source')),
                        'value_orig': 'USD %sM: the sum of the equity rounds listed, each read on a page, added up under the cumulative-funding rule (' % f'{tot:,.1f}' + '; '.join(f"{str(f.get('period') or '?')}: {str(f.get('value_orig'))[:80]}" for f in E) + ')'}],
                        'sources': [str(f.get('source')) for f in E], '_file': f'{pfx}h{n}_queue', '_rounds': len(E), '_largest': max(S.num(f['usd_m']) for f in E)})
with open(os.path.join(bd, 'ver_s01.jsonl'), 'w', encoding='utf-8') as f:
    for x in out: f.write(json.dumps({k: v for k, v in x.items() if not k.startswith('_')}, ensure_ascii=False) + '\n')
print('records with a summed entry:', len(out), '| skipped:', len(skipped))
for x in out: print('  ', x['_file'], '|', x['name'][:30].ljust(30), '| rounds', x['_rounds'], '| largest', x['_largest'], '-> sum', x['fin'][0]['usd_m'], '| crosses USD 100M' if x['_largest'] < 100 <= x['fin'][0]['usd_m'] else '')
for s in skipped[:30]: print('   skipped', s)
