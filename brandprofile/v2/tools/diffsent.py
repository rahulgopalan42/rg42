"""Usage: diffsent.py <new.xlsx> [<last sent .xlsx, default reports/F1-New-Brands-Research-Only.xlsx>] [--json out.json]   (venv python, -I)
Compares a new lead workbook with the last one sent: every row that left a ranked tab or the verification tab gets a reason
(removed by a decision, held for a fact check, held because a name overlap is not yet reviewed, now listed under another name,
read off a ranking only). Written 30 Nov 2026 after two builds dropped rows through merges nobody had looked at: run it before
EVERY send and tell the user what it shows. A '?' line is a row whose disappearance has no known reason: find it before sending."""
import collections, glob, json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import openpyxl
import consolidated as C, build as B
from register import norm, dom
BD = os.path.join(H, 'batches', 'b03')

def load(p):
    wb = openpyxl.load_workbook(p, read_only=True); R = {}; V = {}
    for nm, store in (('All New Brands', R), ('Verification Required', V)):
        rows = wb[nm].iter_rows(values_only=True); next(rows)
        for r in rows:
            if r and r[0]: store[str(r[0]).strip()] = r
    return R, V

def main(new, old, out=None):
    oR, oV = load(old); nR, nV = load(new)
    print('last sent: ranked', len(oR), 'verification', len(oV), '| new: ranked', len(nR), 'verification', len(nV))
    HOLD = C.held()
    md = {(norm(m[0]) or '=' + B.clean(m[0]).lower()): m for m in json.load(open(os.path.join(BD, 'manual_dups.json'), encoding='utf-8'))}
    he = {C.nkey(l.split(' | ')[0]) for l in open(os.path.join(H, 'hold_extra.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')}
    L = B.load(None); recs = L['recs']; byname = {}
    for d in recs:
        for n in [d.get('name')] + list(d.get('aliases') or []):
            if n: byname.setdefault(norm(B.clean(n)) or '=' + B.clean(n).lower(), []).append(d)
    site = {}                                   # the site of every research record, by name: finds the row a renamed record was merged into
    for fp in glob.glob(os.path.join(H, 'batches', 'b0*', '*.jsonl')):
        b = os.path.basename(fp)
        if b.startswith(('disc_', 'in_', 'dups_', 'dec', 'ver_')): continue
        for l in open(fp, encoding='utf-8'):
            if l.startswith('{'):
                try: d = json.loads(l)
                except Exception: continue
                if isinstance(d, dict) and d.get('name') and dom(d.get('website')): site[norm(B.clean(d['name']))] = dom(d.get('website'))
    sitewin = {}
    for d in recs:
        if dom(d.get('website')): sitewin.setdefault(dom(d.get('website')), B.clean(d['name']))
    newn = {norm(n): (n, 'ranked') for n in nR}
    for n in nV: newn.setdefault(norm(n), (n, 'verification'))
    def where(nm):
        k = norm(nm)
        if k in newn: return 'now listed as: ' + newn[k][0] + ' (' + newn[k][1] + ')'
        if k in he: return 'merged into ' + nm + ', held: fact check'
        if k in HOLD: return 'merged into ' + nm + ', held: name overlap not yet reviewed'
        return None
    def why(n):
        k = norm(n) or '=' + n.lower()
        if k in md: return 'removed: ' + md[k][1][:110]
        if k in he: return 'held: fact check'
        if k in HOLD: return 'held: name overlap not yet reviewed'
        for d in byname.get(k, []):
            nm = B.clean(d.get('name'))
            if norm(nm) != k and where(nm): return where(nm)
        s = site.get(k)
        if s and s in sitewin and norm(sitewin[s]) != k: return where(sitewin[s]) or '? merged into ' + sitewin[s] + ', which is not on the list'
        ds = byname.get(k, [])
        if ds and all(d.get('_discovery_only') for d in ds): return 'ranking-only lead'
        return '? ' + str([(B.clean(d.get('name')), d.get('_cluster')) for d in ds])[:100]
    res = {}
    for key, names in (('ranked to verification', sorted(n for n in oR if n not in nR and n in nV)),
                       ('ranked to gone', sorted(n for n in oR if n not in nR and n not in nV)),
                       ('verification to gone', sorted(n for n in oV if n not in nV and n not in nR))):
        rows = [(n, why(n) if key != 'ranked to verification' else 'on Verification Required') for n in names]; res[key] = rows
        c = collections.Counter(w.split(':')[0].split(',')[0][:32] for n, w in rows)
        print(key + ':', len(rows), dict(c))
        if key != 'verification to gone':
            for n, w in rows:
                if not w.startswith('ranking-only'): print('   ', n, '|', w[:150])
            ro = [n for n, w in rows if w.startswith('ranking-only')]
            if ro: print('    ranking-only leads:', ro)
        else:
            for n, w in rows:
                if w.startswith('?'): print('   ', n, '|', w[:150])
    v2r = sorted(n for n in oV if n in nR); res['verification to ranked'] = v2r
    print('verification to ranked:', len(v2r), v2r[:40])
    print('new ranked:', len([n for n in nR if n not in oR and n not in oV]), '| new on verification:', len([n for n in nV if n not in oR and n not in oV]))
    if out: json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    out = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    a = [x for x in a if x != out]
    main(a[0], a[1] if len(a) > 1 else os.path.join(os.path.dirname(os.path.dirname(H)), 'reports', 'F1-New-Brands-Research-Only.xlsx'), out)
