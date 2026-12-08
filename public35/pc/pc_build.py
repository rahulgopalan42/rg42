"""pc_build.py <out.xlsx>      (venv python, -I)
Public check of 8 Dec 2026: the listed companies the private research set aside that are outside the user's public pool,
researched by p01-p12 (brief_pc.md, out_pNN.jsonl), scored with the rules of the 19 Nov 2026 public list (np_build.py):
entry test, capacity estimate, F1 Investment Category, 30/25/25/20 priority score, High 52+ / Medium 42+.
No colour except the header (the user's preference since 29 Nov). Rows: category order (Large first), then score.
Tabs: Summary, New Public Companies (meet the parameters), one tab per sector, Below Threshold (pass the entry test, estimate
under USD 3.5M and no stated reason), Checked - Not Added (every other line, with the reason)."""
import glob, json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import np_common as nc
from np_common import SECTORS, fm
import inpool
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
PC = os.path.dirname(os.path.abspath(__file__))
REL = {1: 10, 2: 35, 3: 60, 4: 80, 5: 100}; REACH = {'Global': 100, 'International': 80, 'Regional': 50, 'Domestic': 25}
HIGH, MED = 52.0, 42.0; CATS = ['Large', 'Mid-Level', 'Challenger', 'Emerging', 'Strategic Exception']
clean = lambda x: re.sub(r'\s+', ' ', str(x or '')).strip()
COLS = ['Company Name', 'Headquarters', 'F1 Investment Category', 'Outreach Priority', 'Short Company Description', 'Annual Revenue (USD)', 'Market Capitalization (USD)',
        'Cash / Profitability', 'Estimated Sponsorship Capacity', 'Financial Capacity Confidence', 'Geographic Reach', 'Existing Sports / F1 Partnerships',
        'Strategic Rationale for F1', 'Buying Signals', 'Sources / Verification Status',
        'Sector', 'Stock Ticker / Exchange', 'Main Customer Markets', 'Priority Score (0-100)', 'Capacity Estimate (USD a year)', 'On Your Brand Sheet?', 'How It Was Found']
WIDTH = [30, 24, 15, 11, 46, 14, 14, 40, 40, 13, 13, 52, 50, 52, 70, 28, 22, 44, 10, 14, 30, 40]
GROUP = re.compile(r"(?i)\bparent\b|parent's|sister|subsidiary|owned by|majority|shareholder|same group|part of|brand of|owner of|stake")
EXPAND = re.compile(r'(?i)expan|entering|\benter(s|ed)?\b|launch|roll-?out|new markets?|opening (stores|offices|in)')
def num(x):
    try: return float(str(x).replace(',', '')) if x not in (None, '') else None
    except Exception: return None
def usd_fin(fn):
    """company currency -> USD with the rate the researcher read (units of currency per USD)"""
    rate = num(fn.get('usd_rate')); cur = clean(fn.get('currency')).upper()
    if cur in ('USD', 'US$', '$'): rate = 1.0
    conv = (lambda v: None if num(v) is None or not rate else num(v) / rate)
    f = {k: conv(fn.get(k)) for k in ('revenue', 'revenue_prior', 'pretax', 'ebitda', 'cash', 'debt', 'marketing', 'mcap')}
    g = (f['revenue'] / f['revenue_prior'] - 1) if f['revenue'] and f['revenue_prior'] and f['revenue_prior'] > 0 else None
    return {'rev': f['revenue'], 'pretax': f['pretax'], 'cash': f['cash'], 'mkt': f['marketing'], 'mcap': f['mcap'], 'growth': g,
            'ebitda': f['ebitda'], 'debt': f['debt'], 'mkt_kind': clean(fn.get('marketing_kind')) or 'marketing expense', 'rate': rate, 'cur': cur}
def strat_score(code, rel): return 0.4 * SECTORS[code]['fit'] * 10 + 0.6 * REL.get(rel, 60)
def fin_score(k):
    cap = k['cap']
    s = 25 if k['nodata'] else 45 + 55 * min(1, math.log(cap / 3.5e6) / math.log(50e6 / 3.5e6)) if cap >= 3.5e6 else max(10, 45 * cap / 3.5e6)
    return max(0, min(100, s - (15 if k['stressed'] else 0)))
DROP_HOSTS = ('digitimes.com',)        # a pay wall: what a researcher read there (even a headline) is not used (access rule)
def strip_items(txt):
    """drops the items of a signals or sports text whose source is a site that refused"""
    items = [x for x in re.split(r';\s+(?=[A-Z0-9])', clean(txt)) if x.strip()]
    return '; '.join(x for x in items if not any(h in x for h in DROP_HOSTS))
def signal_score(f, e):
    pts = 0; data = []; g = f.get('growth')
    if g is not None:
        if g >= 0.2: pts += 35; data.append(f'Revenue up {g * 100:.0f}% year on year (latest reported year)')
        elif g >= 0.08: pts += 20; data.append(f'Revenue up {g * 100:.0f}% year on year (latest reported year)')
        elif g <= -0.1: pts -= 10; data.append(f'Caution: revenue down {-g * 100:.0f}% year on year (latest reported year)')
    if (f['mkt'] or 0) >= 2e7: pts += 15; data.append(f"Disclosed {f['mkt_kind'].lower()} {fm(f['mkt'])}")
    sports = strip_items(e.get('sports')); sig = strip_items(e.get('signals')); markets = clean(e.get('markets')); found = []
    if sports: pts += 25; found.append('existing sports sponsorship (see Existing Sports / F1 Partnerships)')
    if sig: n = len([p for p in re.split(r';|\.\s+(?=[A-Z])', sig) if p.strip()]); pts += 20 if n <= 1 else 30; found.append(sig.rstrip('.'))
    if EXPAND.search(markets) and not re.search(r'(?i)no verified expansion', markets): pts += 10; found.append('international expansion noted in the company profile')
    parts = ['; '.join(data)] if data else []
    if found: parts.append('Read on the pages cited, 8 Dec 2026: ' + '; '.join(found))
    return max(0, min(100, pts)), '. '.join(p.rstrip('.') for p in parts) or 'None identified in the sources used'
def team_score(e, reach, kind):
    b = e.get('b2b') if e.get('b2b') in (1, 2, 3, 4, 5) else 3; a = e.get('act') if e.get('act') in (1, 2, 3, 4, 5) else 3
    hi, lo = max(a, b), min(a, b); conflict = {'partner': 30, 'group': 60}.get(kind, 100)
    return 0.45 * (hi - 1) * 25 + 0.15 * (lo - 1) * 25 + 0.25 * REACH.get(reach, 50) + 0.15 * conflict
def cash_profit(f, fy):
    parts = []
    if f['pretax'] is not None: parts.append(('Profit ' if f['pretax'] >= 0 else 'Loss ') + fm(abs(f['pretax'])) + (f' (year to {fy})' if fy else ''))
    if f['ebitda'] is not None: parts.append('EBITDA ' + fm(f['ebitda']))
    if f['cash']: parts.append('cash ' + fm(f['cash']))
    if f['debt']: parts.append('total debt ' + fm(f['debt']))
    return '; '.join(parts) or 'Not available in the sources used'
def confidence(k, f, cat):
    if k['nodata']: return 'Low'
    if not cat or k['stressed']: return 'Low'
    if k['basis'].startswith('cash reserves') or k['loss'] or f['pretax'] is None: return 'Medium'
    return 'High'
def load():
    L = []
    for p in sorted(glob.glob(os.path.join(PC, 'out_p*.jsonl'))):
        for l in open(p, encoding='utf-8'):
            try: d = json.loads(l)
            except Exception: continue
            if isinstance(d, dict) and d.get('input_name'): d['_file'] = os.path.basename(p); L.append(d)
    return L
def assess(d):
    e = d; fn = d.get('fin') or {}; f = usd_fin(fn); code = clean(d.get('sector'))[:2]
    if code not in SECTORS: code = '50'
    pool = inpool.look(clean(d.get('ticker')), clean(d.get('country')), clean(d.get('listed_name')) or clean(d.get('input_name')))   # my own re-run of the pool check
    if not pool.startswith('NOT FOUND'): return None, 'already covered: ' + pool
    if not nc.entry(f): return None, 'below the entry test (revenue USD 100M+, market value USD 500M+, cash USD 150M+ or marketing spend USD 20M+) on the figures read' + ('' if f['rev'] or f['mcap'] else ': no revenue or market value read on a page')
    k = nc.estimate(f, code); cat = nc.category(k['cap']); why = [] if cat else nc.exception_reasons(f, k, code)
    f1 = clean(d.get('f1')); kind = ('group' if GROUP.search(f1) else 'partner') if f1 else ''
    reach = clean(d.get('reach')) if clean(d.get('reach')) in REACH else 'Regional'
    sig, sigtxt = signal_score(f, e)
    rel = d.get('rel') if d.get('rel') in REL else 3
    score = round(0.30 * strat_score(code, rel) + 0.25 * fin_score(k) + 0.25 * sig + 0.20 * team_score(e, reach, kind), 1)
    pr = 'High' if score >= HIGH else 'Medium' if score >= MED else 'Lower'
    if kind == 'partner': pr = 'Lower'
    r = dict(d=d, f=f, k=k, code=code, cat=cat or ('Strategic Exception' if why else ''), why=why, kind=kind, f1=f1, reach=reach, sigtxt=sigtxt, score=score, priority=pr, pool=pool)
    return r, ''
def cells(r):
    d, f, k = r['d'], r['f'], r['k']
    cap = 'Not estimated: no revenue or profit figures in the sources used' if k['nodata'] else f"{fm(k['cap'])} a year: {k['basis']}" + (' (Strategic Exception: ' + '; '.join(r['why']) + ')' if r['why'] and r['cat'] == 'Strategic Exception' else '')
    f1 = ({'partner': 'CURRENT F1 PARTNER: ', 'group': 'F1 LINK IN THE GROUP, check for conflict: '}[r['kind']] + r['f1'] + (f" ({clean(d.get('f1_source'))})" if clean(d.get('f1_source')) else '')) if r['kind'] else \
         'No current F1 partnership found (roster of 2025-26 partners and the team and Grand Prix partner pages read for the private research)'
    sports = strip_items(d.get('sports'))
    sp = f1.rstrip('.') + '. ' + ('Other sports (read on the pages cited): ' + sports.rstrip('.') if sports else 'No other sports sponsorship found') + '.'
    fn = d.get('fin') or {}; src = '; '.join(clean(u) for u in (fn.get('sources') or []) if clean(u))
    note = clean(fn.get('note')); flags = clean(d.get('flags')); unit = clean(d.get('unit_note'))
    status = (f"Figures in {f['cur']} for the year to {clean(fn.get('fy_end')) or 'the latest year'}, converted at {f['rate']:g} per USD" if f['rate'] and f['cur'] not in ('USD', '') else 'Figures as reported')
    status += f"; market value as of {clean(fn.get('mcap_date'))}" if f['mcap'] and clean(fn.get('mcap_date')) else ''
    status += '. Researched on public pages on 8 Dec 2026.' + (f' Note: {note}.' if note else '') + (f' Flags: {flags}.' if flags else '') + (f' {unit}.' if unit else '')
    found = 'Found by the private-company research (late Nov to 7 Dec 2026), which set it aside as listed; it is in neither public list nor in the pool they were drawn from' + (f": {clean(d.get('input_name'))} as named there" if clean(d.get('input_name')) != clean(d.get('listed_name')) else '')
    return [clean(d.get('listed_name')) or clean(d.get('input_name')), clean(d.get('hq')) or clean(d.get('country')), r['cat'], r['priority'], clean(d.get('desc')),
            round(f['rev']) if f['rev'] else 'Not available', round(f['mcap']) if f['mcap'] else 'Not available', cash_profit(f, clean(fn.get('fy_end'))), cap,
            confidence(k, f, r['cat'] and r['cat'] != 'Strategic Exception'), r['reach'], sp, clean(d.get('rationale')), r['sigtxt'],
            'Sources: ' + (src or 'none recorded') + (f"; listing: {clean(d.get('listing_source'))}" if clean(d.get('listing_source')) else '') + '. ' + status,
            SECTORS[r['code']]['name'], f"{clean(d.get('ticker'))} / {clean(d.get('exchange'))}", clean(d.get('markets')), r['score'], round(k['cap']) if not k['nodata'] else 'Not estimated', on_sheets(d), found]
_K = None
def on_sheets(d):
    """the user's 48-tab brand sheet (np_build.load_known) and their private master / earlier deliveries (check.py)"""
    global _K
    import gzip, unicodedata
    if _K is None:
        _K = {}; p = os.path.join(os.path.dirname(H), 'brandprofile', 'data', 'brands.json.gz')
        if os.path.exists(p):
            for x in json.load(gzip.open(p, 'rt')):
                for n in (x.get('brand'), x.get('orig_brand')):
                    k = sheetkey(n or '')
                    if len(k) >= 3: _K.setdefault(k, x.get('tab') or 'on the sheet')
    names = [clean(d.get('listed_name')), clean(d.get('input_name'))]
    names += [re.sub(r'\(.*?\)', ' ', n) for n in names] + [m for n in names for m in re.findall(r'\(([^)]+)\)', n)]
    out = []
    for n in names:
        k = sheetkey(n)
        if len(k) >= 3 and k in _K: out.append('Yes: ' + _K[k] + ' tab of your brand sheet'); break
    pm = private_check(clean(d.get('input_name')))
    if pm.startswith('on your private master'): out.append(pm[0].upper() + pm[1:])
    return '; '.join(out) or 'No'
SUF = re.compile(r'\b(inc|incorporated|corp|corporation|co|company|ltd|limited|llc|plc|sa|ag|se|nv|bv|gmbh|spa|srl|ab|as|oy|pte|pty|holdings?|group|the)\b')
def sheetkey(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower().replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s); s = SUF.sub(' ', s)
    return re.sub(r'\s+', '', s)
def sheet(wb, title, rows, cols=COLS, width=WIDTH, first=False):
    ws = wb.active if first else wb.create_sheet(); ws.title = re.sub(r'[\[\]:*?/\\]', '', title)[:31].strip(); ws.append(cols)
    for r in rows: ws.append(r)
    head = PatternFill('solid', fgColor='1F3864'); wrap = Alignment(wrap_text=True, vertical='top')
    for j, w in enumerate(width, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
        h = ws.cell(1, j); h.font = Font(bold=True, color='FFFFFF'); h.fill = head; h.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[1].height = 44; ws.freeze_panes = 'B2'; ws.auto_filter.ref = f'A1:{get_column_letter(len(cols))}{max(len(rows) + 1, 2)}'
    money = '[>=1000000000]$#,##0.00,,,"B";[>=1000000]$#,##0,,"M";$#,##0'
    for i in range(2, len(rows) + 2):
        for j in range(1, len(cols) + 1): ws.cell(i, j).alignment = wrap
        if cols is COLS:
            for j in (6, 7, 20):
                if isinstance(ws.cell(i, j).value, (int, float)): ws.cell(i, j).number_format = money
    return ws
def private_check(name):
    """status of a company that is no longer (or not yet) listed against the user's private master and earlier deliveries"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(H), 'brandprofile', 'v2')); import check as C
        st, disp, src = C.lookup(name)[:3]
        return {'dup': 'on your private master or delivered: ' + str(disp), 'f1': 'holds an F1 deal: ' + str(disp), 'possible': 'name close to ' + str(disp) + ' (check)', 'listed': 'name matches a listed company: ' + str(disp)}.get(st, 'not on your private master or any earlier delivery')
    except Exception as ex: return 'not checked (' + type(ex).__name__ + ')'
def main(out):
    L = load(); new = []; below = []; other = []; now_private = []; seen = set()
    for d in L:                                                     # one company entered twice (two input names): the first line stands
        if clean(d.get('status')).lower() == 'new':
            key = (re.sub(r'[^A-Z0-9]', '', clean(d.get('ticker')).upper()), clean(d.get('country')).lower())
            if key[0] and key in seen: d['status'] = 'duplicate'; d['notes'] = 'the same listed company as another line of this check'
            seen.add(key)
    for d in L:
        st = clean(d.get('status')).lower()
        if st in ('delisted', 'not_listed') and not re.search(r'(?i)merged (with|into)|absorbed into|now part of', clean(d.get('notes')) + ' ' + clean(d.get('unit_note'))):
            now_private.append([clean(d.get('input_name')), clean(d.get('listed_name')), clean(d.get('ticker')) + (' / ' + clean(d.get('exchange')) if clean(d.get('exchange')) else ''),
                                'taken off the exchange' if st == 'delisted' else 'not listed', clean(d.get('notes')) or clean(d.get('unit_note')) or clean(d.get('pool_check')),
                                private_check(clean(d.get('listed_name')) or clean(d.get('input_name')))]); continue
        if st != 'new':
            other.append([clean(d.get('input_name')), clean(d.get('listed_name')), clean(d.get('ticker')) + (' / ' + clean(d.get('exchange')) if clean(d.get('exchange')) else ''),
                          {'on_list': 'already on your public lists', 'in_pool': 'in the pool your public lists were drawn from', 'not_listed': 'not listed', 'delisted': 'delisted or taken private',
                           'russia': 'Russian or Belarusian', 'not_operating': 'not an operating company', 'otc': 'quoted over the counter only (your decision)', 'duplicate': 'entered twice'}.get(st, st),
                          clean(d.get('pool_check')) or clean(d.get('notes')) or clean(d.get('unit_note'))]); continue
        r, why = assess(d)
        if r is None: other.append([clean(d.get('input_name')), clean(d.get('listed_name')), clean(d.get('ticker')) + ' / ' + clean(d.get('exchange')), why.split(':')[0], why]); continue
        (new if r['cat'] else below).append(r)
    order = lambda r: (CATS.index(r['cat']) if r['cat'] in CATS else 9, -r['score'])
    new.sort(key=order); below.sort(key=lambda r: -r['score'])
    wb = Workbook(); sm = wb.active; sm.title = 'Summary'
    sm.append(['Public check, 8 Dec 2026: listed companies found by the private research outside your public lists']); sm.append([])
    sm.append(['Tab', 'Companies']); sm.append(['New Public Companies (meet the 19 Nov parameters)', len(new)])
    for c in CATS: sm.append(['   ' + c, sum(1 for r in new if r['cat'] == c)])
    for p in ('High', 'Medium', 'Lower'): sm.append(['   priority ' + p, sum(1 for r in new if r['priority'] == p)])
    sm.append(['Below Threshold (entry test met, estimate under USD 3.5M, no stated reason)', len(below)])
    sm.append(['Now Private - Check (taken off the exchange or never listed: candidates for your private list, not yet assessed)', len(now_private)])
    sm.append(['Checked - Not Added (already on your public lists or in their pool, merged away, over the counter, below the entry test ...)', len(other)])
    sm.column_dimensions['A'].width = 90; sm.column_dimensions['B'].width = 12; sm['A1'].font = Font(bold=True)
    sheet(wb, 'New Public Companies', [cells(r) for r in new])
    for code in sorted({r['code'] for r in new}):
        sheet(wb, f"{code} {SECTORS[code]['name']}".replace('/', '-').replace('&', 'and')[:31], [cells(r) for r in new if r['code'] == code])
    sheet(wb, 'Below Threshold', [cells(r) for r in below])
    sheet(wb, 'Now Private - Check', now_private, ['Name in the research', 'Company', 'Former ticker / exchange', 'Status', 'What the researcher found', 'Against your private master'], [34, 40, 24, 20, 90, 50])
    sheet(wb, 'Checked - Not Added', other, ['Name in the research', 'Listed company', 'Ticker / Exchange', 'Outcome', 'Detail'], [36, 36, 26, 34, 110])
    wb.save(out)
    print('lines', len(L), '| new', len(new), {c: sum(1 for r in new if r['cat'] == c) for c in CATS}, '| priority', {p: sum(1 for r in new if r['priority'] == p) for p in ('High', 'Medium', 'Lower')},
          '| below threshold', len(below), '| not added', len(other), '|', out)
    for r in new[:40]: print('  ', r['cat'], '|', r['priority'], r['score'], '|', clean(r['d'].get('listed_name')), '|', fm(r['f']['rev'] or 0), '|', fm(r['k']['cap']), '|', r['kind'], r['f1'][:60])
if __name__ == '__main__': main(sys.argv[1])
