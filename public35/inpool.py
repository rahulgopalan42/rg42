"""inpool.py "<ticker>" "<country>" "<company name>"      (python3 -I; prints one line)
Is a listed company already on the user's public lists or in the 24,554-company pool they were drawn from?
  ON YOUR PUBLIC MASTER        on F1-PUBLIC-COMPANIES-MASTER-2026-11-15 (Master Companies tab)
  ON THE 19 NOV LIST           on F1-PUBLIC-COMPANIES-NEW-PARAMETERS-NEW-BRANDS-2026-11-19
  IN THE POOL                  in the universe the public lists were screened from, on neither list
  NOT FOUND                    none of these: a new public company
Matching: the ticker code (the part before any dot, letters and digits only) or the exact name after dropping legal
suffixes, within the same country when one is given (8 Dec: a name-only match had put STS Holding of Poland on a German STS). Written 8 Dec 2026 for the public check (prompts p01-p12)."""
import gzip, json, os, re, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(H, 'data', 'inpool_cache.json')
def code(t): return re.sub(r'[^A-Z0-9]', '', str(t).split('.')[0].split(':')[-1].upper())
STOP = set('inc incorporated corp corporation co company ltd limited llc plc sa ag se nv bv gmbh spa srl ab as oy oyj abp pte pty holding holdings group the tbk bhd berhad jsc pjsc asa publ kk sab cv de dd nyrt'.split())
def nm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower().replace('&', ' and ')
    s = re.sub(r'\(.*?\)', ' ', s); return ''.join(t for t in re.sub(r'[^a-z0-9 ]', ' ', s).split() if t not in STOP)
def build_cache():
    import openpyxl
    U = {}
    for n in ('universe.json.gz', 'universe2.json.gz', 'universe3.json.gz'):
        for c in json.load(gzip.open(os.path.join(H, 'data', n), 'rt')): U.setdefault(c['sym'], (c.get('name'), c.get('country')))
    R = os.path.dirname(H); lists = {}
    for label, p, tab, ti in (('ON YOUR PUBLIC MASTER', 'reports/F1-PUBLIC-COMPANIES-MASTER-2026-11-15.xlsx', 'Master Companies', 6),
                              ('ON THE 19 NOV LIST', 'reports/F1-PUBLIC-COMPANIES-NEW-PARAMETERS-NEW-BRANDS-2026-11-19.xlsx', 'All New Brands', 16)):
        wb = openpyxl.load_workbook(os.path.join(R, p), read_only=True)
        for r in wb[tab].iter_rows(min_row=2, values_only=True):
            if r and r[0]: lists.setdefault(label, []).append((str(r[0]), str(r[1] or ''), str(r[ti] or '')))
    json.dump({'U': U, 'L': lists}, open(CACHE, 'w'))
if not os.path.exists(CACHE): build_cache()
D = json.load(open(CACHE)); U = D['U']; L = D['L']
def look(ticker, country, name):
    c = code(ticker); n = nm(name); hits = []
    for label, rows in L.items():
        for rn, hq, tk in rows:
            tc = code(tk.split('/')[0]) if tk else ''
            same = not country or country.lower() in hq.lower()
            if same and ((c and tc == c) or (n and nm(rn) == n)): hits.append(f'{label}: {rn} ({tk})')
    if hits: return hits[0]
    for sym, (un, uc) in U.items():
        if (not country or (uc or '').lower() == country.lower()) and ((c and code(sym) == c) or (n and nm(un) == n)): return f'IN THE POOL: {un} ({sym}, {uc}), on neither public list'
    return 'NOT FOUND: a new public company'
if __name__ == '__main__': print(look(*(sys.argv[1:4] + [''] * (3 - len(sys.argv[1:4])))))
