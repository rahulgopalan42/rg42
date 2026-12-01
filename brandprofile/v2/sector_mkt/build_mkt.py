"""build_mkt.py <out.xlsx>      (venv python, -I)
Marketing and cloud-communications technology companies as Formula 1 prospects (user request of 1 Dec 2026, 15:10 UTC: "TOP 100
MARKETING RELATED COMPANIES (CLOUD COMM, CPASS, ETC) DONT INCLUDE NAMES FROM THE LAST LIST SHARED"). No company named on the
computer networking workbook sent at 13:51 is on any tab (exclude_names.json). Reads the research records in this folder (n??_*.jsonl, one file per assignment of tasks.py, then
c_mkt_*.jsonl, the records corrected after the independent check), scores them with the same rules as every other list (score.py,
35/30/25/10) and writes one workbook in the 22-column format with five columns added at the right. Every tab is sorted Tier 1 to
Tier 5, then no tier, the priority score deciding inside a tier; a Summary tab comes first. No colour except the header.
Tabs: Summary, Top 100 Prospects, All Companies, one tab per type of company, Verification Required, Current F1 Partners,
Looked At - Left Out, Named - Not Yet Researched. review.json holds MY reading of notes (distress, compliance), units, holds and
listing corrections; the build prints UNREVIEWED and LISTING? lines that have to be read before a file is sent."""
import collections, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(HERE); sys.path.insert(0, H); sys.path.insert(0, HERE)
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
import build as B, score as S, check as C, public_format as PF
from register import norm, loose, aliases
import tasks as TK
TODAY = '1 Dec 2026'; NTOP = 100
EXTRA = ['Type of Company (Segment)', 'Ownership', 'Marketing and Communications Products (main lines, share of business, customers)', 'Sponsorships and Motorsport Links', 'Already on Your Sheets?']
COLS = PF.COLS + EXTRA; WIDTH = PF.WIDTH + [26, 26, 60, 55, 34]
HEAD = PatternFill('solid', fgColor='1F3864'); WRAP = Alignment(wrap_text=True, vertical='top'); TOP = Alignment(vertical='top')
LONG = PF.LONG | {25, 26, 27}
SEGS = TK.SEGMENTS
TAB = dict(zip(SEGS, ['CPaaS and Messaging', 'Cloud Phone and Contact Centre', 'Customer Engagement', 'CRM, Data and Analytics', 'Advertising Technology', 'Social, Content and Experience',
                      'Conversational AI and Service', 'Ad Measurement and Insights', 'Loyalty, Reviews and Partners', 'Sales, Events and Video']))
EXCL = set()
for _n in json.load(open(os.path.join(HERE, 'exclude_names.json'), encoding='utf-8')): EXCL |= {norm(a) for a in aliases(B.clean(_n)) if len(norm(a)) >= 3}
KEY2S = {k: SEGS[v[0]] for k, v in TK.T.items()}
NOTHING = re.compile(r'(?i)^\s*(none|no\b|n/a|nil|nothing|not found|not confirmed|unknown|not applicable|not assessed|-+)\s*([,;:.(].*|found.*|confirmed.*|identified.*|on (the )?pages.*|known.*|recorded.*)?$')
NEG = re.compile(r'(?i)^\s*(state-owned|none|no\b|not\b|nothing|n/a)[^;]*$|\bno (sanction|default|distress|compliance|current|case|issue)[^;]*|none found[^;]*|not found[^;]*')
def relabel(v, lst):
    if not isinstance(v, str): return v
    if lst: v = v.replace('Valuation:', 'Market value:').replace('Reported valuation', 'Market value').replace('valuation of USD', 'market value of USD')
    return v
def ckeys(n): return {norm(a) for a in aliases(B.clean(n)) if len(norm(a)) >= 3} or {B.clean(n).lower()}
def jl(p):
    out = []
    for i, l in enumerate(open(p, encoding='utf-8', errors='replace')):
        l = l.strip()
        if not l.startswith('{'): continue
        try: d = json.loads(l)
        except Exception: print('  unreadable line', os.path.basename(p), i + 1); continue
        if isinstance(d, dict) and str(d.get('name') or '').strip(): out.append(d)
    return out
def listed(d):
    L = d.get('listing') if isinstance(d.get('listing'), dict) else {}
    return str(L.get('status') or '').lower().strip().startswith('listed') or B.clean(d.get('ownership_type')).lower() == 'listed company'
def segment(d):
    if B.clean(d['name']) in (REVIEW.get('segment') or {}): return REVIEW['segment'][B.clean(d['name'])]
    v = B.clean(d.get('mkt_segment')).lower()
    for s in SEGS:
        if v and (v == s.lower() or s.lower().startswith(v[:14]) or v.startswith(s.lower()[:14])): return s
    return KEY2S.get(d['_cluster'], SEGS[0])
def ownership(d):
    """the ownership label, from what the record says; a listed company is 'Public (listed)' whoever holds the majority"""
    if d.get('_pp'): return d['_pp']
    own = B.clean(d.get('ownership_type')).lower(); st = B.clean(d['listing'].get('status')).lower()
    if listed(d): return 'Public (listed)'
    if 'sovereign' in own: return 'Sovereign fund-backed'
    if 'state' in own or st.startswith('state'): return 'State-owned'
    if 'subsidiary of listed' in own or 'subsidiary of listed' in st: return 'Subsidiary of a listed group'
    if 'subsidiary' in own or 'subsidiary' in st: return 'Subsidiary of a private group'
    if 'private equity' in own or own.startswith('pe'): return 'Private: private equity-owned'
    if 'venture' in own: return 'Private: venture-backed'
    if 'employee' in own: return 'Private: employee-owned'
    if 'foundation' in own: return 'Private: foundation-owned'
    if 'founder' in own or 'family' in own: return 'Private: founder or family-owned'
    return 'Private'
def onsheets(d):
    """what the duplicate check says about the name today (the master, earlier deliveries, the public workbooks), in plain words"""
    nm = B.clean(d['name']); site = B.clean(d.get('website')); st, disp, src, hits = C.lookup(nm + (' | ' + site if site else ''))
    if st == 'f1': return 'f1', f'Current F1 partner per the roster ({(src or disp)[:90]})'
    out = []
    if st == 'dup': out.append('Delivered to you in the new-brands research (27 to 30 Nov)' if src.startswith('delivered') else 'On your master (' + src.replace('master: ', '')[:50] + ')')
    if d.get('_pub'): out.append('On the public-company workbook (' + d['_pub'] + ')')
    return st, '; '.join(out) or 'No (not on your master, the public workbooks or an earlier delivery)'
REVIEW = json.load(open(os.path.join(HERE, 'review.json'), encoding='utf-8')); UNREVIEWED = []; WARN = []; SKIPPED = set()
_UF = S.unverified_figure
S.unverified_figure = lambda f: False if f.get('_ok') else _UF(f)             # see fin_ok in prep(): this build only, score.py is not changed
OLD3 = 'The qualifying figure is older than three financial years.'
def assess(d):
    """S.assess, with one wording corrected: a recent figure taken from the user's November public-company workbook has no web address, and the scorer then calls it old"""
    a = S.assess(d)
    if a['conf_why'] == OLD3:
        hit = S.std_hits(d, a['M'])
        if hit and (S.year(a['M'][hit[0]][1]) or S.year(a['M'][hit[0]][5]) or 0) >= 2023:
            a['conf_why'] = 'The qualifying figure comes from the November 2026 public-company workbook (market data), not from a results page opened in this research.'
    return a
def reviewed(d, field):
    """the distress or compliance text as I read it: review.json decides; a note that only says nothing was found is dropped; anything else is kept and listed for review"""
    nm = B.clean(d['name']); v = B.clean(d.get(field))
    if nm in REVIEW[field]: return REVIEW[field][nm]
    v2 = '; '.join(x.strip() for x in v.split(';') if x.strip() and not NEG.search(x.strip()))
    if v2: UNREVIEWED.append((field, nm, v2[:200]))
    return v2
def prep(d, key):
    d['_batch'] = 'net'; d['_cluster'] = key; d['_via'] = 'Independent web research'
    if not B.clean(d.get('sector')): d['sector'] = 'Semiconductors & Electronics'
    for k in ('fin', 'signals', 'sponsorships', 'alt_indicators', 'sources', 'mkt_products'):
        if not isinstance(d.get(k), list): d[k] = []
    if not isinstance(d.get('fit'), dict): d['fit'] = {}
    if not isinstance(d.get('access'), dict): d['access'] = {}
    for k in ('distress', 'compliance', 'parent_backing', 'pe_swf_owner', 'exception_note', 'customer_overlap', 'motorsport_links', 'expansion_markets', 'mkt_share', 'key_customers'):
        if NOTHING.match(B.clean(d.get(k))): d[k] = ''                 # "none found on the pages read" is not a strain, a backer or a link
    d['distress'] = reviewed(d, 'distress'); d['compliance'] = reviewed(d, 'compliance')
    d['mkt_products'] = [e for e in d['mkt_products'] if isinstance(e, dict)] + list((REVIEW.get('products_add') or {}).get(B.clean(d['name']), []))      # product evidence I added from another public page when the company's own site refused
    fd = (REVIEW.get('fin_drop') or {}).get(B.clean(d['name']))                 # a parent's figure is not the company's own: it does not set the tier
    if fd: d['fin'] = [f for f in d['fin'] if not (isinstance(f, dict) and str(f.get('metric')).lower() in fd['metrics'])]; d['outstanding'] = '; '.join(v for v in ('Own figures not on a page: ' + fd['why'], B.clean(d.get('outstanding'))) if v)
    for fc in (REVIEW.get('fin_cut') or {}).get(B.clean(d['name']), []):       # one figure that is not a year's result or not the company's own size (a quarter, nine months, guidance, the price of a company it bought)
        n0 = len(d['fin']); d['fin'] = [f for f in d['fin'] if not (isinstance(f, dict) and str(f.get('metric')).lower() == fc['metric'] and fc['has'].lower() in (str(f.get('value_orig')) + ' ' + str(f.get('period'))).lower())]
        if len(d['fin']) == n0: WARN.append(('FIN_CUT?', B.clean(d['name']), 'nothing matched ' + fc['metric'] + ' / ' + fc['has']))
        else: d['outstanding'] = '; '.join(v for v in (B.clean(d.get('outstanding')), 'Not counted: ' + fc['why']) if v)
    for tok, note in ((REVIEW.get('spons_note') or {}).get(B.clean(d['name'])) or {}).items():   # a sponsorship that has ended since the page was written: say so in the cell
        for sp0 in d['sponsorships']:
            if isinstance(sp0, dict) and tok.lower() in B.clean(sp0.get('rights_holder')).lower(): sp0['designation'] = B.clean(sp0.get('designation')) + ' (' + note + ')'
    for m0, src in ((REVIEW.get('fin_ok') or {}).get(B.clean(d['name'])) or {}).items():      # a figure the scorer rejects only because the company's own name is the name of a database (ZoomInfo)
        for f in d['fin']:
            if isinstance(f, dict) and str(f.get('metric')).lower() == m0: f['source'] = src; f['_ok'] = True
    if B.clean(d.get('profitability')).lower() not in ('profitable', 'loss-making'): d['profitability'] = 'profitable' if B.clean(d.get('profitability')).lower().startswith('profit') else 'loss-making' if B.clean(d.get('profitability')).lower().startswith('loss') else 'unknown'
    un = REVIEW.get('us_lists_note') or {}                      # China-based companies checked against the official US lists on 1 Dec 2026: what could and could not be read
    if un and any(t in B.clean(d['name']).lower() for t in un.get('tokens', [])) and B.clean(d['name']) not in (REVIEW.get('hold') or {}):
        d['outstanding'] = '; '.join(v for v in (un['text'], B.clean(d.get('outstanding'))) if v)
    L = d.get('listing') if isinstance(d.get('listing'), dict) else {}; d['listing'] = L
    fx = (REVIEW.get('listing_fix') or {}).get(B.clean(d['name']))          # my correction of a wrong listing or ownership label, with the reason in review.json
    if fx:
        L.update({k: v for k, v in fx.items() if k in ('status', 'ticker', 'exchange')}); d['_pp'] = fx.get('pp', '')
        if fx.get('ownership_type'): d['ownership_type'] = fx['ownership_type']
        elif fx.get('status') == 'listed': d['ownership_type'] = 'listed company'
    elif not listed(d) and B.clean(L.get('ticker')) and not re.search(r'(?i)parent|none|n/a|not listed', B.clean(L.get('ticker'))):
        WARN.append(('LISTING?', B.clean(d['name']), f"status {L.get('status')!r}, ownership {d.get('ownership_type')!r}, but ticker {L.get('ticker')!r} {L.get('exchange')!r}"))
    if listed(d):
        t = B.clean(L.get('ticker')); x = B.clean(L.get('exchange'))
        d['_listing_txt'] = ' / '.join(v for v in (t, x) if v) or 'Listed (ticker not recorded)'
        mc = S.num(L.get('market_cap_usd_m'))
        if mc and not any(isinstance(f, dict) and str(f.get('metric')).lower() == 'valuation' for f in d['fin']):
            d['fin'].append({'metric': 'valuation', 'value_orig': 'market value', 'usd_m': mc, 'period': B.clean(L.get('market_cap_date')) or '2026', 'published': '', 'kind': 'reported',
                             'source': B.clean(L.get('source')) or 'stock exchange quotation'})
    return d
def cells(d, onsheet):
    c = PF.cells(d); a = d['A']; L = d['listing']; I = {n: i for i, n in enumerate(PF.COLS)}
    mc = S.num(L.get('market_cap_usd_m'))
    if listed(d): c[I['Market Capitalization (USD)']] = round(mc * 1e6) if mc else 'Not recorded'
    c[I['F1 Investment Category']] = a['tier_txt']
    c[I['Sector / Industry']] = 'Marketing and Cloud Communications: ' + (B.clean(d.get('subsector')) or segment(d).lower())
    conflict = B.clean(d.get('category_conflict')) or 'not assessed'
    c[I['F1 Sponsorship Verification Source']] = f'Not on the 2025-26 F1 partner roster (checked {TODAY}). Category check: {conflict}'
    M = a['M']; per = sorted({v[1] for k, v in M.items() if v[1] and not (k == 'valuation' and listed(d))}, key=lambda q: (S.year(q) or 0, str(q)))
    if per: c[I['Latest Financial Reporting Period']] = per[-1]
    c = [relabel(v, listed(d)) for v in c]
    prod = '; '.join(x for x in (('Main lines: ' + B.clean(d.get('flagship_products'))) if B.clean(d.get('flagship_products')) else '',
                                 ('Share of the business: ' + B.clean(d.get('mkt_share'))) if B.clean(d.get('mkt_share')) else '',
                                 ('Customers: ' + B.clean(d.get('key_customers'))) if B.clean(d.get('key_customers')) else '',
                                 '; '.join(B.clean(e.get('evidence')) for e in d['mkt_products'] if isinstance(e, dict) and B.clean(e.get('evidence')))[:380]) if x) or 'Not recorded'
    past = B.clean(d.get('past_sponsorships'))
    sp = '; '.join(B.clean(s.get('rights_holder')) + ' (' + ', '.join(B.clean(s.get(k)) for k in ('sport', 'designation', 'announced') if B.clean(s.get(k))) + ')' for s in d['sponsorships'] if isinstance(s, dict) and B.clean(s.get('rights_holder')))
    ms = '; '.join(x for x in (('Sponsorships: ' + sp) if sp else '', ('Past sponsorships (ended): ' + past) if past and not NOTHING.match(past) else '', ('Motorsport links: ' + B.clean(d.get('motorsport_links'))) if B.clean(d.get('motorsport_links')) else '') if x) or 'None found'
    return c + [segment(d), ownership(d), prod, ms, onsheet]
def sheet(wb, title, rows, cols=None, widths=None, wrap=None):
    cols = cols or COLS; widths = widths or WIDTH; wrap = LONG if wrap is None else wrap
    ws = wb.create_sheet(); ws.title = title[:31]; ws.append(cols)
    for r in rows: ws.append(r)
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
        h = ws.cell(1, j); h.font = Font(bold=True, color='FFFFFF'); h.fill = HEAD; h.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[1].height = 44; ws.freeze_panes = 'B2'; ws.auto_filter.ref = f'A1:{get_column_letter(len(cols))}{max(len(rows) + 1, 2)}'
    for i in range(2, len(rows) + 2):
        ws.row_dimensions[i].height = 62
        for j in range(1, len(cols) + 1): ws.cell(i, j).alignment = WRAP if j in wrap else TOP
        if cols is COLS:
            for j in (8, 9):
                if isinstance(ws.cell(i, j).value, (int, float)): ws.cell(i, j).number_format = PF.MONEY
            ws.cell(i, 22).number_format = '0.0'
    return ws
def main(path):
    PF.PLAIN = True
    B.load(None)                                                     # sets the neutral buying-intent value from the whole research, as every other list uses
    pubidx = {}; named = {}
    for l in glob.glob(os.path.join(HERE, 'din_m*.jsonl')):
        key = os.path.basename(l)[4:-6]
        for s in jl(l):
            named[sorted(ckeys(s['name']))[0]] = [B.clean(s['name']), B.clean(s.get('hint')), 'Named for research; no record yet', '', KEY2S.get(key, '')]
            if isinstance(s.get('have_public'), dict):
                for k in ckeys(s['have_public'].get('Company Name') or s['name']) | ckeys(s['name']): pubidx[k] = B.clean(s['have_public'].get('_sheet')).split(',')[0]
    extra = os.path.join(HERE, 'later.jsonl')
    if os.path.exists(extra):
        for s in jl(extra): named.setdefault(sorted(ckeys(s['name']))[0], [B.clean(s['name']), B.clean(s.get('hint')), 'Named, not yet researched', '', B.clean(s.get('segment'))])
    recs = {}; alias = {}; f1 = {}; left = {}; nfile = collections.Counter(); orig = {}
    files = sorted(glob.glob(os.path.join(HERE, 'm[0-9][0-9]_*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 'c_mkt_*.jsonl')))
    for p in files:
        key = os.path.basename(p)[:-6]; deep = 2 if key.startswith('c_') else 1
        for d in jl(p):
            if deep == 2: key = orig.get(sorted(ckeys(d['name']))[0], key)          # a checked record keeps the assignment of the record it corrects
            else: orig[sorted(ckeys(d['name']))[0]] = key
            if ckeys(d['name']) & EXCL: SKIPPED.add(B.clean(d['name'])); continue          # on the networking workbook the user already has: left out as asked
            prep(d, key); nfile[('', 'researched', 'checked')[deep]] += 1; d['_deep'] = deep
            if deep == 2 and B.clean(d.get('check_summary')): d['_checked'] = '; '.join(v for v in (d.get('_checked'), 'independent check on 1 Dec 2026: ' + B.clean(d['check_summary'])) if v)
            d['_pub'] = next((pubidx[k] for k in ckeys(d['name']) if k in pubidx), '')
            d['A'] = assess(d); ks = ckeys(d['name']); k0 = next((alias[k] for k in ks if k in alias), None) or sorted(ks)[0]
            cur = recs.get(k0)
            if cur is None or deep > cur['_deep'] or (deep == cur['_deep'] and d['A']['total'] > cur['A']['total']): recs[k0] = d
            for k in ks: alias[k] = k0
    out = set()
    for p in sorted(glob.glob(os.path.join(HERE, 'mf1_*.jsonl'))):
        key = os.path.basename(p)[4:-6]
        for d in jl(p):
            f1[sorted(ckeys(d['name']))[0]] = [B.clean(d['name']), B.clean(d.get('country')), B.clean(d.get('deal')), B.clean(d.get('since')), B.clean(d.get('source')), KEY2S.get(key, '')]; out |= ckeys(d['name'])
    for p in sorted(glob.glob(os.path.join(HERE, 'mleft_*.jsonl'))):
        key = os.path.basename(p)[6:-6]
        for d in jl(p):
            left[sorted(ckeys(d['name']))[0]] = [B.clean(d['name']), B.clean(d.get('country')), B.clean(d.get('reason')), B.clean(d.get('source')), KEY2S.get(key, '')]
    alive = set().union(*[ckeys(d['name']) for d in recs.values()]) if recs else set()
    for k0 in [k for k, d in recs.items() if ckeys(d['name']) & out]: del recs[k0]                    # a current F1 deal found by a researcher takes the record off
    left = [r for k, r in left.items() if not (ckeys(r[0]) & alive) and not (ckeys(r[0]) & out)]
    f1 = [r for r in f1.values() if not (ckeys(r[0]) & EXCL)]; left = [r for r in left if not (ckeys(r[0]) & EXCL)]
    for r in f1:
        nt = next((v for k, v in (REVIEW.get('f1_note') or {}).items() if ckeys(k) & ckeys(r[0])), '')
        if nt: r[2] = r[2] + ' | Checked 1 Dec 2026: ' + nt
    ranked = []; verify = []
    for k0 in [k for k, d in recs.items() if B.clean(d['name']) in REVIEW['unit_of']]:
        d = recs.pop(k0); left.append([B.clean(d['name']), B.clean(d.get('hq_country')), 'A unit of ' + REVIEW['unit_of'][B.clean(d['name'])], '', segment(d)])
    for k0 in [k for k, d in recs.items() if B.clean(d['name']) in (REVIEW.get('drop') or {})]:
        d = recs.pop(k0); left.append([B.clean(d['name']), B.clean(d.get('hq_country')), REVIEW['drop'][B.clean(d['name'])], '', segment(d)])
    for k0 in [k for k, d in recs.items() if B.clean(d['name']) in (REVIEW.get('f1_add') or {})]:      # a current F1 deal I confirmed, where the researcher wrote a prospect record
        d = recs.pop(k0); x = REVIEW['f1_add'][B.clean(d['name'])]; f1.append([B.clean(d['name']), B.clean(d.get('hq_country')), x.get('deal', ''), x.get('since', ''), x.get('source', ''), segment(d)])
    for d in recs.values():
        st, on = onsheets(d)
        if st == 'f1' and B.clean(d['name']) in (REVIEW.get('not_f1') or {}): on = 'On the November Formula 1 partner roster, but ' + REVIEW['not_f1'][B.clean(d['name'])]
        if st == 'f1' and B.clean(d['name']) not in (REVIEW.get('not_f1') or {}):
            if not any(ckeys(d['name']) & ckeys(x[0]) for x in f1): f1.append([B.clean(d['name']), B.clean(d.get('hq_country')), on, '', '', segment(d)])
            continue
        prod = any(isinstance(e, dict) and B.clean(e.get('evidence')) and B.clean(e.get('source')).startswith('http') for e in d['mkt_products'])
        strain = bool(B.clean(d.get('distress'))) and B.clean(d.get('profitability')).lower().startswith('loss') and d['A']['tier'] in (0, 5)
        hold = (REVIEW.get('hold') or {}).get(B.clean(d['name']), '')
        row = cells(d, on); d['_hold'] = hold; d['_prod'] = prod
        (ranked if d['A']['route'] != 'none' and prod and not strain and not hold else verify).append((segment(d), d, row))
    done = alive | out | set().union(*[ckeys(r[0]) for r in left]) if left else alive | out
    later = [r for k, r in named.items() if not (ckeys(r[0]) & done) and not any(ckeys(r[0]) & ckeys(x[0]) for x in f1) and r[0] not in (REVIEW.get('researched_as') or {})]
    order = lambda t: (t[1]['A']['tier'] or 9, -t[1]['A']['total'], B.clean(t[1]['name']).lower())
    ranked.sort(key=order); verify.sort(key=order)
    for sg, d, row in verify:
        row[3] = 'To Verify'
        why = d['_hold'] if d.get('_hold') else 'no financial route met on a page yet' if d['A']['route'] == 'none' else 'its marketing or communications products are not shown on a page' if not d['_prod'] else 'loss-making and under strain'
        row[20] = 'On this tab because: ' + why + '. ' + str(row[20])
    wb = Workbook(); tiers = ['Tier 1', 'Tier 2', 'Tier 3', 'Tier 4', 'Tier 5', 'Unverified']
    def tsplit(rows): c = collections.Counter(str(r[2]).split(':')[0] for r in rows); return [c.get(t, 0) for t in tiers]
    def own(rows, f): return sum(1 for r in rows if f(str(r[23])))
    S1 = [['Formula 1 prospects: marketing and cloud-communications technology companies (built ' + TODAY + ')'], [],
          ['Tab', 'Companies', 'Tier 1 (USD 20M+)', 'Tier 2 (USD 8M to 20M)', 'Tier 3 (USD 3M to 8M)', 'Tier 4 (USD 1M to 3M)', 'Tier 5 (below USD 1M)', 'No tier yet', 'Public (listed)', 'Private (founder, family, private equity, venture, employee)', 'State-owned or sovereign fund-backed', 'Subsidiary with its own brand', 'Not on any of your sheets']]
    def line(name, rows):
        return [name, len(rows)] + tsplit(rows) + [own(rows, lambda v: v.startswith('Public')), own(rows, lambda v: v.startswith('Private')), own(rows, lambda v: v.startswith(('State', 'Sovereign'))), own(rows, lambda v: v.startswith('Subsidiary')), sum(1 for r in rows if str(r[26]).startswith('No'))]
    NT = REVIEW.get('not_top') or {}
    for sg, d, row in ranked:
        if B.clean(d['name']) in NT: row[20] = f'Not on the Top {NTOP} tab: ' + NT[B.clean(d['name'])] + '. ' + str(row[20])
    top = sorted([t for t in ranked if B.clean(t[1]['name']) not in NT], key=lambda t: (-t[1]['A']['total'], B.clean(t[1]['name']).lower()))[:NTOP]
    top.sort(key=order); toprows = [r for sg, d, r in top]
    allrows = [r for sg, d, r in ranked]; bys = collections.OrderedDict((s, [r for sg, d, r in ranked if sg == s]) for s in SEGS)
    S1.append(line(f'Top {NTOP} Prospects (the {NTOP} highest priority scores)', toprows))
    S1.append(line('All Companies', allrows))
    for s, rows in bys.items():
        if rows: S1.append(line(s, rows))
    S1 += [[], line('Verification Required (not counted above)', [r for sg, d, r in verify]), ['Current F1 Partners (not prospects)', len(f1)], ['Looked At - Left Out', len(left)], ['Named - Not Yet Researched', len(later)], [],
           ['How to read it'],
           [f'Top {NTOP} Prospects: the {NTOP} companies with the highest priority scores. All Companies and the tabs by type of company hold every company that qualifies.'],
           ['Every tab is sorted Tier 1 to Tier 5, then the rows with no tier; inside a tier the priority score (0 to 100) decides. The tiers and the score use the same rules as your other lists: financial capacity 35, Formula 1 fit 30, buying intent 25, accessibility 10.'],
           ['A company is on the ranked tabs only when a page shows its marketing or communications products AND a financial route is met on a page. Everything else researched is on Verification Required with the reason.'],
           ['The last five columns are specific to this list: type of company, ownership, marketing and communications products, sponsorships and motorsport links, and whether the company is already on one of your sheets.'],
           ['Companies that hold a current Formula 1 deal are on their own tab: they are not prospects, but they show which teams already have a marketing, communications or customer-software partner.'],
           ['As you asked, no company named on the computer networking products workbook sent earlier today is on this list.']]
    ws = wb.active; ws.title = 'Summary'
    for r in S1: ws.append(r)
    ws.column_dimensions['A'].width = 52
    for j in range(2, 14): ws.column_dimensions[get_column_letter(j)].width = 15
    ws['A1'].font = Font(bold=True, size=12)
    for j in range(1, 14):
        h = ws.cell(3, j); h.font = Font(bold=True, color='FFFFFF'); h.fill = HEAD; h.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[3].height = 62
    sheet(wb, f'Top {NTOP} Prospects', toprows)
    sheet(wb, 'All Companies', allrows)
    for s, rows in bys.items():
        if rows: sheet(wb, TAB[s], rows)
    sheet(wb, 'Verification Required', [r for sg, d, r in verify])
    sheet(wb, 'Current F1 Partners', sorted(f1), cols=['Company', 'Country', 'Formula 1 Deal', 'Since', 'Source', 'Type of Company'], widths=[34, 22, 70, 12, 70, 34], wrap={3, 5})
    sheet(wb, 'Looked At - Left Out', sorted(left, key=lambda r: (r[4], r[0].lower())), cols=['Company', 'Country', 'Why It Is Not on the List', 'Source', 'Type of Company'], widths=[36, 22, 70, 70, 34], wrap={3, 4})
    sheet(wb, 'Named - Not Yet Researched', sorted(later, key=lambda r: (r[4], r[0].lower())), cols=['Company', 'What Is Known (a lead, not confirmed)', 'Status', 'Source', 'Type of Company'], widths=[36, 44, 40, 20, 34], wrap={2, 3})
    wb.save(path)
    pr = collections.Counter(d['A']['priority'] for sg, d, r in ranked)
    print(path, '| records read', sum(nfile.values()), dict(nfile), '| checked among the ranked', sum(1 for sg, d, r in ranked if d['_deep'] == 2), '| not yet researched', len(later))
    for u in UNREVIEWED: print('  UNREVIEWED', u)
    if SKIPPED: print('  left out because they are on the networking workbook:', sorted(SKIPPED))
    for u in WARN: print('  ', u)
    print('ranked', len(ranked), dict(zip(tiers, tsplit(allrows))), '| priority', dict(pr), '| verification', len(verify), '| F1 partners', len(f1), '| left out', len(left))
    print(f'top {NTOP}: n', len(top), '| lowest score', min(t[1]['A']['total'] for t in top) if top else None, '| ownership', dict(collections.Counter(str(r[23]).split(':')[0] for r in toprows)), '| not on any sheet', sum(1 for r in toprows if str(r[26]).startswith('No')),
          '| by type', dict(collections.Counter(sg for sg, d, r in top)))
    print('all: ownership', dict(collections.Counter(str(r[23]) for r in allrows)), '| not on any sheet', sum(1 for r in allrows if str(r[26]).startswith('No')), '| by type', {TAB[s]: len(v) for s, v in bys.items() if v})
    json.dump([{'name': B.clean(d['name']), 'segment': sg, 'tier': d['A']['tier'], 'score': d['A']['total'], 'priority': d['A']['priority'], 'route': d['A']['route'], 'key': d['_cluster'], 'deep': d['_deep'], 'conf': B.clean(d.get('conf')), 'ownership': r[23]} for sg, d, r in ranked],
              open(os.path.join(HERE, 'ranked_last.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump([{'name': B.clean(d['name']), 'why': str(r[20])[:160], 'key': d['_cluster']} for sg, d, r in verify], open(os.path.join(HERE, 'verify_last.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    main(sys.argv[1])
