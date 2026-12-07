"""Usage: consolidated.py <out.xlsx> [--record] [--research-only] [--plain]
Every new brand in one workbook, in the format of the public-company master (22 columns, one tab per sector, rows by score):
the research of every batch under the revised methodology, plus the qualifying brands of the user's older 48-tab sheet that are not
on the master, re-scored under the same rubric (older.py). Tabs: All New Brands (the cross-sector ranking), one numbered tab per
sector (ranked), Verification Required (no financial route shown yet). Four columns are added at the right: Qualification Status
(so unresolved finances or ownership stand apart from fully qualified prospects), Where It Came From, Your Marking on the Older
Sheet and Template Already Built. A row whose brand already has a template on the user's trackers is filled green.
--record writes v2/delivered/older.json (the older-sheet brands delivered here count as delivered from then on).
Brands on the sheets the user named on 29 Nov 2026 are taken off last (user_removed.py); user_removed_applied.json lists them.
--research-only leaves the older-sheet brands out (only what the research found); --plain writes no colour on rows or tabs.
The lead deliverable since 29 Nov 2026: consolidated.py <xlsx> --research-only --plain."""
import glob, json, os, re, sys
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from openpyxl import Workbook
from openpyxl.styles import PatternFill
import build as B, score as S, older as O, public_format as P, templates as TP, user_removed as UR
from register import norm, loose
GREEN = PatternFill('solid', start_color='FF92D050', end_color='FF92D050'); TABGREEN = 'FF00B050'
STATUS_FILL = {'Qualified, but its parent or a shareholder holds a current F1 deal': PatternFill('solid', fgColor='F4B084'), 'Fully qualified': PatternFill('solid', fgColor='C6EFCE'), 'Qualified: figure indicative': PatternFill('solid', fgColor='FFF2CC'),
               'Qualified: ownership to verify': PatternFill('solid', fgColor='FCE4D6'), 'Qualified: figure indicative and ownership to verify': PatternFill('solid', fgColor='FCE4D6'),
               'Not yet qualified: financial verification required': PatternFill('solid', fgColor='F8CBAD')}
EXTRA = ['Qualification Status', 'Where It Came From', 'Your Marking on the Older Sheet', 'Template Already Built? (Your Trackers)']
GONE = re.compile(r'(?i)\blisted\b|shares trade|closed|liquidat|absorbed|merged|defunct|bankrupt|insolven|ceased|not a separate company|f1 partner|current f1')
def status(d, watch=False):
    if watch: return 'Not yet qualified: financial verification required'
    if d.get('_parent_f1'): return 'Qualified, but its parent or a shareholder holds a current F1 deal'
    ind = d['A']['conf'] != 'Confirmed capacity'; own = 'verification' in B.clean(d.get('ownership_type')).lower() or not B.clean(d.get('ownership_type'))
    return 'Qualified: figure indicative and ownership to verify' if ind and own else 'Qualified: ownership to verify' if own else 'Qualified: figure indicative' if ind else 'Fully qualified'
def research_cells(d, watch=False):
    c = P.cells(d, watch=watch); st = status(d, watch)
    if 'ownership to verify' in st: c[6] = 'Not listed on the pages read; owner to verify'
    names = [B.clean(d['name'])] + [B.clean(x) for x in (d.get('aliases') or []) if isinstance(x, str)]
    return c + [st, f"New research, batch {d['_batch'][1:].lstrip('0') or '1'} (found through: {d.get('_via') or 'Independent web research'})", O.marking(names, none='Not on your older sheet'), TP.note(B.clean(d['name']))]
def older_cells(d):
    a = d['A']; c = list(d['_cells']); f = d['_funding_usd_m']
    c[2] = a['tier_txt']; c[3] = a['priority']; c[19] = a['conf']; c[21] = a['total']
    note = (f"From your older sheet; re-scored under the new method on 28 Nov 2026. Qualifies on Crunchbase total funding of USD {f:,.0f}M" + (' (lower end of a Crunchbase range)' if d['_funding_range'] else '') +
            ', which can include debt and was not re-checked on a company page. F1 fit carried over from the 23 Nov assessment. ' + '; '.join(a['flags']))
    c[20] = note.strip() + ((' | ' + B.clean(c[20])) if B.clean(c[20]) else '')
    names = [d['_brand'], d['name']]; mk = 'x: template wanted' if d['_x'] else O.marking(names, d['_tab'])
    return c + ['Qualified: figure indicative', 'Your older sheet (tab: ' + O.sheet_tabs(names, d['_tab']) + '), re-scored', mk, TP.note(d['name']) or TP.note(d['_brand'])]
def nkey(s):
    """norm(), except that a name with no Latin letters (norm gives '') keeps a key of its own: until 30 Nov 2026 every such name
    shared the empty key, so a hold or a removal of one of them hit all of them"""
    return norm(s) or '=' + B.clean(s).lower()
def held():
    """names in a name-overlap pair that the duplicate review (dedupe_apply.py) has not decided yet: an interim build leaves them
    out, so nothing that might repeat a master name or another row is sent before it is checked"""
    sd = os.path.join(H, 'batches', 'b03', 'scratch_dedupe'); out = set(); dec = set()
    hx = os.path.join(H, 'hold_extra.txt')                # names a researcher flagged for a fact check (listing, owner, F1 link): 'name | what to check', one a line
    for l in (open(hx, encoding='utf-8') if os.path.exists(hx) else []):
        if l.strip() and not l.startswith('#'): out.add(nkey(l.split('|')[0].strip()))
    if not os.path.isdir(sd): return out
    for fp in glob.glob(os.path.join(sd, 'dec_*.jsonl')):
        for x in B.read_jsonl(fp):
            if isinstance(x, dict): dec.add((norm(B.clean(x.get('a'))), norm(B.clean(x.get('b')))))
    pp = os.path.join(sd, 'pairs.txt')
    for l in (open(pp, encoding='utf-8') if os.path.exists(pp) else []):
        p = [x.strip() for x in l.split(' | ')]
        if len(p) >= 6 and (norm(p[0]), norm(p[1])) not in dec: out.add(nkey(p[0]))
    order = lambda w: 9 if w == 'older sheet' else int(w[1:3])
    for fp in glob.glob(os.path.join(sd, 'within_[0-9][0-9]')):
        for l in open(fp, encoding='utf-8'):
            p = [x.strip() for x in l.split(' | ')]
            if len(p) > 7: p = p[:4] + [' | '.join(p[4:-2])] + p[-2:]   # a second name that itself contains the separator
            if len(p) >= 7 and (norm(p[1]), norm(p[4])) not in dec: out.add(nkey(p[4]) if order(p[6]) >= order(p[3]) else nkey(p[1]))
    return out
def main(path, record=False, hold=False, keep_user=False, research_only=False, plain=False):
    D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
    keys = set()
    for d in Q + W + I: keys |= {norm(B.clean(d['name'])), loose(B.clean(d['name']))}
    gone = {norm(n) for n, why, cl, b in D['dups'] if GONE.search(why or '')} | {norm(e[0]) for e in D['excluded'] if GONE.search(e[1] or '')}
    PT = B.patches(); old = []; skip = Counter()
    odp = os.path.join(H, 'older_dups.json'); OD = {norm(x[0]) for x in json.load(open(odp, encoding='utf-8'))} if os.path.exists(odp) else set()
    for v in O.gap():
        d = O.record(v); k = norm(d['name'])
        if k in OD or norm(d['_brand']) in OD: skip['left out: the same company as another entry on the list (duplicate review)'] += 1; continue
        if k in keys or loose(d['name']) in keys: skip['also in the new research (kept there)'] += 1; continue
        if k in gone: skip['left out: the new research found it listed, closed, absorbed or an F1 partner'] += 1; continue
        for x in PT.get(B.pkey(d['name']), []): B.apply_patch(d, x)
        if B.clean(d.get('f1_deal')): skip['left out: holds a current F1 deal'] += 1; continue
        if d.get('_own_listing'): skip['left out: its shares now trade on an exchange'] += 1; continue
        old.append(d)
    B.neutral_intent(D['recs'], old)
    for d in Q + W + I: d['A'] = S.assess(d)
    for d in old: d['A'] = S.assess(d)
    Q, W, I, tab = B.classify(D['recs'])                     # ranks again with the final scores
    if hold:
        HOLD = held(); n0 = len(Q) + len(W) + len(old)
        Q = [d for d in Q if nkey(B.clean(d['name'])) not in HOLD]; W = [d for d in W if nkey(B.clean(d['name'])) not in HOLD]
        old = [d for d in old if norm(d['name']) not in HOLD and norm(d['_brand']) not in HOLD]
        print('held back until the duplicate review decides:', n0 - len(Q) - len(W) - len(old))
    old_all = list(old); took = []
    US, UX = UR.load()
    if not keep_user and (US or UX):                         # after scoring, so every other row keeps its score
        al = lambda d: [B.clean(d['name'])]                  # the row's own name only: an alias match is reviewed by hand (user_removed.py report)
        def off(names, kind):
            h = UR.hit(names, US, UX)
            if h: took.append([names[0], h[0], h[1], h[2], kind])
            return h
        Q = [d for d in Q if not off(al(d), 'ranked')]; W = [d for d in W if not off(al(d), 'verification')]
        old = [d for d in old if not off([d['name'], d['_brand']], 'ranked, older sheet')]
        json.dump(took, open(os.path.join(H, 'user_removed_applied.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    out_old = [] if research_only else old                  # --research-only: the older-sheet brands still set the scores, but are not written
    rows = [(d['A']['total'], d['sector'], research_cells(d), d) for d in Q] + [(d['A']['total'], d['sector'], older_cells(d), d) for d in out_old]
    rows.sort(key=lambda t: (-t[0], -t[3]['A']['fin'], -t[3]['A']['fit'], str(t[2][0]).lower()))
    wl = [research_cells(d, watch=True) for d in W]             # before the extra columns are added to the writer's header
    P.COLS = P.COLS + EXTRA; P.WIDTH = P.WIDTH + [26, 34, 30, 46]; n22 = len(P.COLS) - len(EXTRA)
    P.PLAIN = plain
    def paint(ws, L):
        g = 0
        if plain:                                              # no colour at all on the rows or the tabs: the user read the colours as markings (29 Nov)
            for i, c in enumerate(L, 2):
                if c[n22 + 3]: ws.cell(i, n22 + 4).alignment = P.WRAP
            return 0
        for i, c in enumerate(L, 2):
            ws.cell(i, n22 + 1).fill = STATUS_FILL.get(c[n22], STATUS_FILL['Fully qualified'])
            if str(c[n22 + 3]).startswith('Yes'):
                g += 1
                for j in range(1, len(P.COLS) + 1): ws.cell(i, j).fill = GREEN
            if c[n22 + 3]: ws.cell(i, n22 + 4).alignment = P.WRAP
        if g: ws.sheet_properties.tabColor = TABGREEN
        return g
    wb = Workbook(); allr = [t[2] for t in rows]; paint(P.sheet(wb, 'All New Brands', allr, first=True), allr)
    n = 0; made = []
    for s in B.SECTORS:
        L = [t[2] for t in rows if t[1] == s]
        if not L: continue
        n += 1; t = f'{n:02d} {P.SHORT.get(s, s)}'; paint(P.sheet(wb, t, L), L); made.append((t[:31], len(L)))
    paint(P.sheet(wb, 'Verification Required', wl), wl)
    wb.save(path)
    if record: json.dump([[d['name'], ''] for d in old_all], open(os.path.join(H, 'delivered', 'older.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    pr = Counter(t[2][3] for t in rows); st = Counter(t[2][n22] for t in rows); src = Counter(('older sheet' if '_cells' in t[3] else 'batch ' + t[3]['_batch']) for t in rows)
    print(path, round(os.path.getsize(path) / 1e6, 2), 'MB |', len(rows), 'qualified brands |', len(made), 'sector tabs |', len(W), 'to verify')
    print('priority', dict(pr)); print('status', dict(st)); print('source', dict(src)); print('older sheet skipped', dict(skip)); print('neutral intent', S.NEUTRAL_INTENT)
    print('taken off because the brand is on one of the user\'s sheets:', len(took), dict(Counter(t[2] + ' / ' + t[4] for t in took)))
    print('templates built (green):', sum(1 for t in rows if str(t[2][n22 + 3]).startswith('Yes')), '| insufficient', len(I))
    return rows, W, made
if __name__ == '__main__':
    rows, W, made = main(sys.argv[1], '--record' in sys.argv, '--hold' in sys.argv, research_only='--research-only' in sys.argv, plain='--plain' in sys.argv)
    for t, k in made: print(f'  {t}: {k}')
