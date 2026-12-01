"""scan_fin.py <sector folder> <glob> [<glob> ...]      (venv python, -I)
For a sector list (sector_re, sector_net, sector_mkt): lists, for the ranked companies of ranked_last.json, the counted figures that
need my decision before a build is sent, because score.metrics takes the LATEST figure per metric:
  PART-YEAR?  a quarter, half-year or nine-month figure that would be read as a year's revenue (many hits are only "FY" labels: read them)
  DEAL        a transaction value: is it the company's own price, or the price of something it bought, sold or plans to build?
  OLD         a figure older than FY2024 (revenue, ARR) or 2022 (valuation, funding)
  REJECTED    a figure the scorer does not count (database row, search snippet, own estimate)
Decide each in the folder's review.json (fin_cut, fin_drop, fin_ok). Later files win, so give the globs in build order, for example:
  scan_fin.py sector_mkt 'm[0-9][0-9]_*.jsonl' 'c_mkt_*.jsonl'
  scan_fin.py sector_net 'n[0-9][0-9]_*.jsonl' 'c_net_*.jsonl'
  scan_fin.py sector_re 're*.jsonl' 'd_*.jsonl' 'c_re_top_*.jsonl'"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import score as S
folder = os.path.join(H, sys.argv[1]); D = {}
for pat in sys.argv[2:]:
    for f in sorted(glob.glob(os.path.join(folder, pat))):
        for l in open(f, encoding='utf-8'):
            l = l.strip()
            if not l: continue
            try: d = json.loads(l)
            except Exception: continue
            if isinstance(d, dict) and d.get('name'): D[d['name']] = d
R = {r['name'] for r in json.load(open(os.path.join(folder, 'ranked_last.json'), encoding='utf-8'))}
PART = re.compile(r'(?i)\bQ[1-4]\b|quarter|\bH[12]\b|half|months|\b9M\b|\b6M\b|run.?rate|annuali|guidance')
for n, d in sorted(D.items()):
    if n not in R or not isinstance(d.get('fin'), list): continue
    M = S.metrics(d)
    for k, v in M.items():
        y = S.year(v[1]) or S.year(v[5]) or 0; flag = []
        if k in ('revenue', 'ebitda', 'net_income') and PART.search(v[1] + ' ' + v[4]): flag.append('PART-YEAR?')
        if k == 'transaction_value': flag.append('DEAL')
        if k in ('revenue', 'arr') and y and y < 2024: flag.append('OLD')
        if k in ('valuation', 'equity_funding') and y and y < 2022: flag.append('OLD')
        if flag: print(n[:30].ljust(30), k[:12].ljust(12), str(v[0]).rjust(8), '|', v[1][:22].ljust(22), '|', ' '.join(flag), '|', v[4][:110])
    for f in d['fin']:
        if isinstance(f, dict) and S.num(f.get('usd_m')) is not None and S.unverified_figure(f):
            print(n[:30].ljust(30), str(f.get('metric'))[:12].ljust(12), str(f.get('usd_m')).rjust(8), '| REJECTED |', str(f.get('kind')), '|', str(f.get('source'))[:100])
