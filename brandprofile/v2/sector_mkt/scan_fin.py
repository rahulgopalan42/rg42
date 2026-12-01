import glob, json, re, sys, os
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import score as S
D = {}
for f in sorted(glob.glob('m[0-9][0-9]_*.jsonl')) + sorted(glob.glob('c_mkt_*.jsonl')):
    for l in open(f, encoding='utf-8'):
        l = l.strip()
        if not l: continue
        try: d = json.loads(l)
        except Exception: continue
        if d.get('name'): D[d['name']] = d
R = {r['name'] for r in json.load(open('ranked_last.json'))}
PART = re.compile(r'(?i)\bQ[1-4]\b|quarter|\bH[12]\b|half|months|\b9M\b|\b6M\b|TTM|LTM|run.?rate|annuali')
for n, d in sorted(D.items()):
    if not isinstance(d.get('fin'), list): continue
    M = S.metrics(d)
    for k, v in M.items():
        y = S.year(v[1]) or S.year(v[5]) or 0
        flag = []
        if k in ('revenue', 'ebitda', 'net_income') and PART.search(v[1] + ' ' + v[4]): flag.append('PART-YEAR?')
        if k == 'transaction_value': flag.append('DEAL')
        if k in ('revenue', 'arr') and y and y < 2024: flag.append('OLD')
        if k in ('valuation', 'equity_funding') and y and y < 2022: flag.append('OLD')
        if flag: print(('R ' if n in R else '  ') + n[:30].ljust(30), k[:12].ljust(12), str(v[0]).rjust(8), '|', v[1][:22].ljust(22), '|', ' '.join(flag), '|', v[4][:110])
    n_all = [f for f in d['fin'] if isinstance(f, dict) and S.num(f.get('usd_m')) is not None]
    rej = [f for f in n_all if S.unverified_figure(f)]
    for f in rej: print(('R ' if n in R else '  ') + n[:30].ljust(30), str(f.get('metric'))[:12].ljust(12), str(f.get('usd_m')).rjust(8), '| REJECTED', '|', str(f.get('kind')), '|', str(f.get('source'))[:100])
