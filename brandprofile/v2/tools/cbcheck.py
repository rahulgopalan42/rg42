"""Usage: cbcheck.py <crunchbase rows .jsonl> [--write]      (venv python, -I)
Cross-check of a Crunchbase search against everything the research already holds (1 Dec 2026). Crunchbase is a validation source
only (the user's fourth instruction): this measures how many of its companies no stream had found. Each row gets `where`:
  master / delivered / f1 / listed        the duplicate and eligibility check (check.lookup, name and site)
  researched                              a batch 1-3 research record (ranked, verification or excluded by the build)
  left out                                a researcher's dups_ line (repeat, listed, below the bands ...)
  watch                                   a watchlist line
  queued                                  in a research queue file, not yet researched
  register                                on the discovery register (a sweep or Clay found it), not yet queued
  set aside                               seen only on a quarantined or held lead (access or feed rule)
  older sheet                             only on the user's older sheet
  possible                                close to a master name (to be read), otherwise unknown
  MISS                                    no stream had it
Matching is by name (norm / loose, with the aliases in brackets) and by site. --write stores `where` in the file."""
import collections, glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import check as C
from register import norm, loose, dom, aliases
GENERIC = {'linkedin.com', 'facebook.com', 'twitter.com', 'x.com', 'crunchbase.com', 'instagram.com', 'youtube.com', 'google.com', 'wikipedia.org', 'en.wikipedia.org', 'github.com', 'medium.com',
           'apple.com', 'apps.apple.com', 'play.google.com', 'sites.google.com', 'bit.ly', 'linktr.ee', 't.me', 'weibo.com', 'mp.weixin.qq.com', 'baidu.com', 'baike.baidu.com', 'tianyancha.com', 'qcc.com'}
ORDER = ['researched', 'left out', 'watch', 'queued', 'register', 'set aside', 'older sheet']

def index(skip):
    N = {}; D = {}
    def add(name, site, where, src):
        r = ORDER.index(where)
        for a in aliases(str(name)):
            for k in {norm(a), loose(a)}:
                if len(k) >= 3 and (k not in N or ORDER.index(N[k][0]) > r): N[k] = (where, src)
        d = dom(site)
        if d and d not in GENERIC and (d not in D or ORDER.index(D[d][0]) > r): D[d] = (where, src)
    def rows(p):
        for line in open(p, encoding='utf-8', errors='replace'):
            if not line.startswith('{'): continue
            try: d = json.loads(line)
            except Exception: continue
            if isinstance(d, dict) and d.get('name'): yield d
    for p in sorted(glob.glob(os.path.join(H, 'batches', 'b0*', '*.jsonl'))):
        b = os.path.basename(p)[:-6]
        if b.startswith(('sig_', 'ver_', 'dec')): continue
        where = 'left out' if b.startswith('dups_') else 'register' if b.startswith('disc_') else 'watch' if b.startswith('watch_') else 'queued' if b.startswith('in_') else 'researched'
        for d in rows(p):
            add(d['name'], d.get('website') or d.get('domain'), where, b)
            for a in d.get('aliases') or []: add(a, '', where, b)
    for p in sorted(glob.glob(os.path.join(H, 'discovery', '*', '*.jsonl'))):
        if os.path.abspath(p) in skip or os.sep + 'crunchbase' + os.sep in p: continue
        for d in rows(p): add(d['name'], d.get('domain') or d.get('website'), 'register', os.path.basename(p)[:-6])
    for p in glob.glob(os.path.join(H, 'batches', 'b03', 'scratch_*', '*.jsonl')):
        if os.path.basename(p).startswith(('QUARANTINED', 'HELD')):
            for d in rows(p): add(d['name'], d.get('website') or d.get('domain'), 'set aside', os.path.basename(p)[:-6])
    try:
        import older as O
        for d in O.SHEET:
            if d.get('brand'): add(d['brand'], '', 'older sheet', "user's older sheet")
    except Exception: pass
    return N, D

def where(d, N, D):
    name = str(d['name']).strip(); site = str(d.get('website') or '').strip()
    st, disp, src, hits = C.lookup(name + (' | ' + site if dom(site) else ''))
    if st == 'dup': return ('delivered' if src.startswith('delivered') else 'master'), (disp or '')[:80]
    if st in ('f1', 'listed'): return st, (disp or '')[:80]
    best = None
    for a in aliases(name):
        for k in (norm(a), loose(a)):
            h = N.get(k)
            if h and (best is None or ORDER.index(h[0]) < ORDER.index(best[0])): best = h
    h = D.get(dom(site)) if dom(site) not in GENERIC else None
    if h and (best is None or ORDER.index(h[0]) < ORDER.index(best[0])): best = (h[0], h[1] + ' (by site)')
    if best: return best
    return ('possible', disp[:80]) if st == 'possible' else ('MISS', '')

def band(v):
    return 'no figure' if v is None else '1,000+' if v >= 1000 else '500-1,000' if v >= 500 else '250-500' if v >= 150 and v >= 250 else '150-250' if v >= 150 else '100-150'

def main(p, write):
    N, D = index({os.path.abspath(p)})
    R = [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
    tot = collections.Counter(); byband = collections.defaultdict(collections.Counter); bystat = collections.defaultdict(collections.Counter)
    for d in R:
        w, note = where(d, N, D); d['where'] = w; d['where_note'] = note
        tot[w] += 1; byband[band(d.get('equity_funding_usd_m'))][w] += 1; bystat[d.get('status') or '?'][w] += 1
    n = len(R); known = n - tot['MISS'] - tot['possible']
    print('rows', n, '| known to the research', known, f'({known / n:.1%})', '| close to a master name, unread', tot['possible'], '| MISS', tot['MISS'], f"({tot['MISS'] / n:.1%})")
    print('where:', dict(tot.most_common()))
    for title, T in (('by cumulative equity funding (USD M)', byband), ('by Crunchbase status', bystat)):
        print(title)
        for k in sorted(T, key=lambda x: -sum(T[x].values())) if T is bystat else ['1,000+', '500-1,000', '250-500', '150-250', '100-150', 'no figure']:
            c = T.get(k)
            if not c: continue
            s = sum(c.values()); m = c['MISS'] + c['possible']
            print(f'   {k:12} rows {s:5} | not found {m:5} ({m / s:.1%}) | researched {c["researched"]:5} | master/delivered/F1/listed {c["master"] + c["delivered"] + c["f1"] + c["listed"]:5} | left out {c["left out"]:4} | queued or on the register {c["queued"] + c["register"]:5}')
    if any(d.get('country') for d in R):
        byc = collections.defaultdict(collections.Counter)
        for d in R: byc[d.get('country') or '(no country)'][d['where']] += 1
        print('by country (largest 25)')
        for k in sorted(byc, key=lambda x: -sum(byc[x].values()))[:25]:
            c = byc[k]; s = sum(c.values()); m = c['MISS'] + c['possible']
            print(f'   {k[:24]:24} rows {s:5} | not found {m:5} ({m / s:.1%}) | researched {c["researched"]:5} | master/delivered/F1/listed {c["master"] + c["delivered"] + c["f1"] + c["listed"]:5} | queued or on the register {c["queued"] + c["register"]:5}')
    if write:
        with open(p, 'w', encoding='utf-8') as f:
            for d in R: f.write(json.dumps(d, ensure_ascii=False) + '\n')
        print('written', p)

if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
