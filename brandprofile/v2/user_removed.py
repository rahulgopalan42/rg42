"""Brands the user asked to have taken off the new-brands list because they are already on sheets of their own (29 Nov 2026:
"update the latest F1 new brand list by just removing the brands that are there in the sheet across these two links").

  user_removed.py extract <label>=<xlsx> [<label>=<xlsx> ...]   reads every tab of each sheet and writes user_sheets.json:
                                                                [[company name, sheet label, tab], ...]
  user_removed.py report                                        lists, against the list as it builds now, the names removed
                                                                by an exact match, and the near matches that need a decision

consolidated.py takes a row off when its own name (for an older-sheet brand: either of its two names) equals a sheet name after
norm(), or when the row's name is in user_removed_extra.json: [[name on the list, name on the sheet, why], ...] (near matches a
person confirmed). A near match that is not confirmed stays on the list. Aliases never take a row off by themselves: on 29 Nov
six of seven alias matches were other companies (Sony Music's "SME" against the engineering firm S&ME) or the parent of the
sheet brand (Helaba against Frankfurter Sparkasse). Nothing else about a build changes: scores are worked out before the rows
are taken off, so every other row keeps its score."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from register import norm, loose
SHEETS = os.path.join(H, 'user_sheets.json'); EXTRA = os.path.join(H, 'user_removed_extra.json')

def load():
    """(sheet name by norm key, reviewed extra names by norm key)"""
    S = {}; X = {}
    if os.path.exists(SHEETS):
        for name, label, tab in json.load(open(SHEETS, encoding='utf-8')): S.setdefault(norm(name), (name, label, tab))
    if os.path.exists(EXTRA):
        for row in json.load(open(EXTRA, encoding='utf-8')): X[norm(row[0])] = row
    S.pop('', None)
    return S, X

def hit(names, S, X):
    """the sheet entry that takes this row off, or None; names = the row's own names (never aliases), display name first"""
    for n in names:
        k = norm(n)
        if k and k in S: return S[k]
    k = norm(names[0])
    if k in X: return (X[k][1], 'reviewed near match', X[k][2])
    return None

def extract(args):
    import openpyxl
    out = []
    for a in args:
        label, path = a.split('=', 1); wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            rows = list(ws.iter_rows(values_only=True)); col = None; start = 0
            for i, r in enumerate(rows[:10]):
                for j, c in enumerate(r):
                    if c is not None and str(c).strip() in ('Company', 'Company Name'): col, start = j, i + 1; break
                if col is not None: break
            if col is None: col = 1; print(f'  note: tab "{ws.title}" of {label} has no header row; names read from its second column')
            names = [str(r[col]).strip() for r in rows[start:] if len(r) > col and r[col] not in (None, '') and str(r[col]).strip()]
            out += [[n, label, ws.title] for n in names]; print(f'  {label} | {ws.title}: {len(names)} names')
    json.dump(out, open(SHEETS, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('written', SHEETS, '|', len(out), 'names |', len({norm(x[0]) for x in out}), 'distinct')

def toks(s):
    s = re.sub(r'[^a-z0-9 ]', ' ', str(s).lower().replace('&', ' and '))
    return [t for t in s.split() if t not in ('the', 'and', 'of', 'inc', 'llc', 'ltd', 'limited', 'group', 'holding', 'holdings', 'corp', 'corporation', 'company', 'co', 'sa', 'ag', 'gmbh', 'plc', 'spa', 'bv', 'nv', 'ab', 'as', 'srl', 'international', 'global')]

def report():
    import build as B, consolidated as C
    S, X = load()
    rows, W, made = C.main(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'user_removed_report.xlsx'), keep_user=True)
    al = lambda d: [B.clean(x) for x in (d.get('aliases') or []) if isinstance(x, str)]
    L = [(str(t[2][0]), [B.clean(t[3]['name'])] + ([t[3]['_brand']] if t[3].get('_brand') else []), 'ranked', al(t[3])) for t in rows]
    L += [(B.clean(d['name']), [B.clean(d['name'])], 'verification', al(d)) for d in W]
    exact = [(n, hit(names, S, X), kind) for n, names, kind, aliases in L]; exact = [e for e in exact if e[1]]
    gone = {norm(e[0]) for e in exact}
    print('\nrows on the list now:', len(L), '| taken off by a sheet name:', len(exact), '| of which reviewed near matches:', sum(1 for e in exact if e[1][1] == 'reviewed near match'))
    by = {}
    for n, h, kind in exact: by[(h[1], kind)] = by.get((h[1], kind), 0) + 1
    for k, v in sorted(by.items()): print('  ', k, v)
    matched = {norm(h[0]) for n, h, kind in exact}
    print('sheet names that match no row:', sum(1 for k in S if k not in matched), 'of', len(S))
    # near matches: same name once company suffixes are dropped, or one name's words all inside the other's
    SL = {}; ST = []
    for k, (name, label, tab) in S.items():
        SL.setdefault(loose(name), (name, label, tab)); ST.append((set(toks(name)), name, label, tab))
    first = {}
    for ts, name, label, tab in ST:
        for t in ts: first.setdefault(t, []).append((ts, name, label, tab))
    print('\nNEAR MATCHES NOT TAKEN OFF (decide each; to take one off add [list name, sheet name, why] to user_removed_extra.json):')
    n = 0
    for name, names, kind, aliases in L:
        if norm(name) in gone: continue
        cand = None
        for x in aliases:
            if norm(x) and norm(x) in S: cand = (S[norm(x)], f'its alias "{x}" is a sheet name'); break
        for x in ([] if cand else names + aliases):
            lx = loose(x)
            if lx and lx in SL: cand = (SL[lx], 'same once suffixes are dropped'); break
        if not cand:
            tx = set(toks(name))
            if tx:
                for t in tx:
                    for ts, sname, label, tab in first.get(t, []):
                        if ts and (ts <= tx or tx <= ts) and min(len(''.join(ts)), len(''.join(tx))) >= 5: cand = ((sname, label, tab), 'one name inside the other'); break
                    if cand: break
        if cand: n += 1; print(f'  {name}  ~  {cand[0][0]}  [{cand[0][1]} | {cand[0][2]}]  ({cand[1]}; {kind})')
    print('near matches:', n)

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'extract': extract(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == 'report': report()
    else: print(__doc__)
