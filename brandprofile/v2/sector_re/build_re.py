"""build_re.py <out.xlsx>      (venv python, -I)
Luxury real estate developers as Formula 1 prospects (user request of 1 Dec 2026): reads the research records in this folder
(re*.jsonl, one file per market group), scores them with the same rules as every other list (score.py, 35/30/25/10), and writes one
workbook in the 22-column format with five columns added at the right. Every tab is sorted Tier 1 to Tier 5, then no tier, the
priority score deciding inside a tier; a Summary tab comes first. No colour except the header.
Tabs: Summary, All Developers, one tab per market, Verification Required, Current F1 Partners, Looked At - Left Out."""
import collections, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(HERE); sys.path.insert(0, H); sys.path.insert(0, HERE)
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
import build as B, score as S, check as C, public_format as PF
from register import norm, loose, aliases
TODAY = '1 Dec 2026'
EXTRA = ['Segment (Residential / Commercial / Mixed-Use)', 'Public or Private', 'Luxury Credentials (flagship projects, brand partners, evidence)', 'Sponsorships and Motorsport or Car-Brand Links', 'Already on Your Sheets?']
COLS = PF.COLS + EXTRA; WIDTH = PF.WIDTH + [18, 16, 60, 55, 34]
HEAD = PatternFill('solid', fgColor='1F3864'); WRAP = Alignment(wrap_text=True, vertical='top'); TOP = Alignment(vertical='top')
LONG = PF.LONG | {25, 26, 27}
MARKET = collections.OrderedDict([
    ('UAE', ['re01_dubai']), ('Gulf (Qatar, Kuwait, Bahrain, Oman)', ['re02_abudhabi_gulf']), ('Saudi Arabia', ['re03_saudi']),
    ('Egypt and Africa', ['re04_egypt_africa']), ('India and South Asia', ['re05_india']), ('China, Hong Kong, Taiwan', ['re06_china_hk_taiwan']),
    ('Japan and South Korea', ['re07_japan_korea']), ('South-East Asia', ['re08a_singapore_malaysia', 're08b_thailand_indonesia', 're08c_philippines_vietnam']),
    ('Australia and New Zealand', ['re09_australia_nz']), ('UK and Ireland', ['re10_uk_ireland']),
    ('Europe and Turkey', ['re11a_monaco_france_swiss_italy', 're11b_iberia_greece_cyprus', 're11c_dach_benelux_cee_turkey']),
    ('United States', ['re12_usa_east', 're13_usa_west_central']), ('Canada', ['re14_canada']), ('Latin America and Caribbean', ['re15a_mexico_caribbean', 're15b_brazil_south_america'])])
KEY2M = {k: m for m, ks in MARKET.items() for k in ks}
import prep_deep
KEY2M.update({k: v[0] for k, v in prep_deep.T.items()})          # round 2 (deep) task -> market
UAE = re.compile(r'(?i)^(uae|united arab emirates)$')
NOTHING = re.compile(r'(?i)^\s*(none|no\b|n/a|nil|nothing|not found|not confirmed|unknown|not applicable|not assessed|-+)\s*([,;:.(].*|found.*|confirmed.*|identified.*|on (the )?pages.*|known.*|recorded.*)?$')
def relabel(v, lst):
    """wording for a developer: sales and portfolio value are what the pages state, and a listed company's valuation is its market value"""
    if not isinstance(v, str): return v
    v = v.replace('Acquisition or transaction value', 'Property sales or transaction value').replace('acquisition or transaction value', 'property sales or transaction value')
    v = v.replace('Assets under management', 'Assets owned or under management').replace('assets under management', 'assets owned or under management')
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
def onsheets(d):
    """what the duplicate check says about the name today (the master, earlier deliveries, the public workbooks), in plain words"""
    nm = B.clean(d['name']); site = B.clean(d.get('website')); st, disp, src, hits = C.lookup(nm + (' | ' + site if site else ''))
    if st == 'f1': return 'f1', f'Current F1 partner per the roster ({(src or disp)[:90]})'
    out = []
    if st == 'dup': out.append('Delivered to you in the new-brands research (27 to 30 Nov)' if src.startswith('delivered') else 'On your master (' + src.replace('master: ', '')[:50] + ')')
    if d.get('_pub'): out.append('On the public-company workbook (' + d['_pub'] + ')')
    return st, '; '.join(out) or 'No (not on your master, the public workbooks or an earlier delivery)'
REVIEW = json.load(open(os.path.join(HERE, 'review.json'), encoding='utf-8')); UNREVIEWED = []
NEG = re.compile(r'(?i)^\s*(state-owned|none|no\b|not\b|nothing|n/a)[^;]*$|\bno (sanction|default|distress|compliance|current|case|issue)[^;]*|none found[^;]*|not found[^;]*')
FINWARN = []
S.top_sponsor = lambda d: any(S.TOP_SPONSOR.search(' '.join(str(v) for v in s.values())) for s in (d.get('sponsorships') or []) if isinstance(s, dict) and not s.get('_minor'))
# the scorer reads a sponsorship as top-tier from one word (title, Olympic, World Cup ...). review.json `spons_minor` names the deals where the word
# misleads (an athlete "towards the Olympics", a schools event's "title partner"): they still count as a paid sponsorship, not as a top-tier one. This build only.
OLD3 = 'The qualifying figure is older than three financial years.'
def assess(d):
    """S.assess, with one wording corrected (1 Dec): a recent figure taken from the user's November public-company workbook has no web address, and the scorer then calls it old"""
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
    if v2: UNREVIEWED.append((field, nm, v2[:160]))
    return v2
PATCH = collections.defaultdict(list)          # corrections from the independent check of the top rows (patch_re.jsonl, written after reading z_re_top_*.jsonl)
if os.path.exists(os.path.join(HERE, 'patch_re.jsonl')):
    for _x in jl(os.path.join(HERE, 'patch_re.jsonl')): PATCH[norm(B.clean(_x['name']))].append(_x)
def apply_patch(d):
    for x in PATCH.get(norm(B.clean(d['name'])), []):
        for k, v in (x.get('set') or {}).items(): d[k] = v
        for q in x.get('fin_drop') or []:
            d['fin'] = [f for f in d['fin'] if not (isinstance(f, dict) and str(f.get('metric')).lower() == q.get('metric') and (not q.get('period') or q['period'] in str(f.get('period'))))]
        d['fin'] += list(x.get('fin_add') or [])
        if x.get('sponsorships_drop'): d['sponsorships'] = [t for t in d['sponsorships'] if not (isinstance(t, dict) and any(w.lower() in B.clean(t.get('rights_holder')).lower() for w in x['sponsorships_drop']))]
        d['sponsorships'] += list(x.get('sponsorships_add') or [])
        if x.get('note'): d['_checked'] = '; '.join(v for v in (d.get('_checked'), x['note']) if v)
def prep(d, key):
    d['sector'] = 'Real Estate'; d['_batch'] = 're'; d['_cluster'] = key; d['_via'] = 'Independent web research'
    for k in ('fin', 'signals', 'sponsorships', 'alt_indicators', 'sources', 're_luxury'):
        if not isinstance(d.get(k), list): d[k] = []
    if not isinstance(d.get('fit'), dict): d['fit'] = {}
    if not isinstance(d.get('access'), dict): d['access'] = {}
    for k in ('distress', 'parent_backing', 'pe_swf_owner', 'exception_note', 'customer_overlap', 'branded_partners', 'motorsport_links', 'expansion_markets'):
        if NOTHING.match(B.clean(d.get(k))): d[k] = ''                 # "none found on the pages read" is not a strain, a backer or a partner
    d['distress'] = reviewed(d, 'distress'); d['compliance'] = reviewed(d, 'compliance')
    if B.clean(d.get('profitability')).lower() not in ('profitable', 'loss-making'): d['profitability'] = 'profitable' if B.clean(d.get('profitability')).lower().startswith('profit') else 'loss-making' if B.clean(d.get('profitability')).lower().startswith('loss') else 'unknown'
    apply_patch(d)
    if B.clean(d['name']) in (REVIEW.get('signals_unread') or []): d['signals_checked'] = 'no'      # the page the researcher opened held no news (see review.json): buying intent is not researched, not zero
    keep = []; snip = []
    for sp0 in d['sponsorships']:                                   # a sponsorship seen only in a search summary is not read on a page: it does not count
        if isinstance(sp0, dict) and B.clean(sp0.get('rights_holder')) and not B.clean(sp0.get('source')).lower().startswith('http'): snip.append(B.clean(sp0.get('rights_holder')))
        else: keep.append(sp0)
    if snip: d['sponsorships'] = keep; d['outstanding'] = '; '.join(v for v in (B.clean(d.get('outstanding')), 'Sponsorships seen only in a search summary, not counted: ' + ', '.join(snip)) if v)
    for tok, note in ((REVIEW.get('spons_past') or {}).get(B.clean(d['name'])) or {}).items():      # a deal a page shows but that is reported ended, or whose current status no page confirms
        mv = [sp0 for sp0 in d['sponsorships'] if isinstance(sp0, dict) and tok.lower() in B.clean(sp0.get('rights_holder')).lower()]
        if mv:
            d['sponsorships'] = [sp0 for sp0 in d['sponsorships'] if sp0 not in mv]
            d['past_sponsorships'] = '; '.join(v for v in (B.clean(d.get('past_sponsorships')) if not NOTHING.match(B.clean(d.get('past_sponsorships'))) else '', '; '.join(B.clean(x.get('rights_holder')) + ' (' + note + ')' for x in mv)) if v)
    for tok in (REVIEW.get('spons_minor') or {}).get(B.clean(d['name']), []):
        for sp0 in d['sponsorships']:
            if isinstance(sp0, dict) and tok.lower() in B.clean(sp0.get('rights_holder')).lower(): sp0['_minor'] = 1
    for fs in (REVIEW.get('fin_src') or {}).get(B.clean(d['name']), []):       # a figure from an official register that the corrector re-marked as a search summary only because the register refused the checker
        for f in d['fin']:
            if isinstance(f, dict) and str(f.get('metric')).lower() == fs['metric'] and fs['has'].lower() in (str(f.get('value_orig')) + ' ' + str(f.get('period'))).lower(): f['kind'] = fs['kind']; f['source'] = fs['source']
    for fu in (REVIEW.get('fin_usd') or {}).get(B.clean(d['name']), []):       # a page-stated figure the researcher left without a USD value, or converted from a search summary: converted at the project's fixed rate
        for f in d['fin']:
            if isinstance(f, dict) and str(f.get('metric')).lower() == fu['metric'] and fu['has'].lower() in (str(f.get('value_orig')) + ' ' + str(f.get('period'))).lower(): f['usd_m'] = fu['usd_m']
    for fc in (REVIEW.get('fin_cut') or {}).get(B.clean(d['name']), []):       # one figure that is not a year's result or not the developer's own size (a part-year figure, a planned investment, a purchase): found with tools/scan_fin.py on 1 Dec
        n0 = len(d['fin']); d['fin'] = [f for f in d['fin'] if not (isinstance(f, dict) and str(f.get('metric')).lower() == fc['metric'] and fc['has'].lower() in (str(f.get('value_orig')) + ' ' + str(f.get('period'))).lower())]
        if len(d['fin']) == n0: FINWARN.append(('FIN_CUT?', B.clean(d['name']), 'nothing matched ' + fc['metric'] + ' / ' + fc['has']))
        else: d['outstanding'] = '; '.join(v for v in (B.clean(d.get('outstanding')), 'Not counted: ' + fc['why']) if v)
    L = d.get('listing') if isinstance(d.get('listing'), dict) else {}; d['listing'] = L
    fx = (REVIEW.get('listing_fix') or {}).get(B.clean(d['name']))          # a researcher wrote 'subsidiary of listed group' for a company that is listed itself, or 'state-owned' for a pension fund's company
    if fx:
        L.update({k: v for k, v in fx.items() if k in ('status', 'ticker', 'exchange')}); d['_pp'] = fx.get('pp', '')
        if fx.get('ownership_type'): d['ownership_type'] = fx['ownership_type']
        elif fx.get('status') == 'listed': d['ownership_type'] = 'listed company'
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
    conflict = B.clean(d.get('category_conflict')) or 'not assessed'
    c[I['F1 Sponsorship Verification Source']] = f'Not on the 2025-26 F1 partner roster (checked {TODAY}). Category check: {conflict}'
    M = a['M']; per = sorted({v[1] for k, v in M.items() if v[1] and not (k == 'valuation' and listed(d))}, key=lambda q: (S.year(q) or 0, str(q)))
    if per: c[I['Latest Financial Reporting Period']] = per[-1]
    c = [relabel(v, listed(d)) for v in c]
    seg = B.clean(d.get('re_segment')).lower(); seg = 'Residential' if seg.startswith('res') else 'Commercial' if seg.startswith('com') else 'Mixed-use' if seg.startswith('mix') else 'Not recorded'
    own = B.clean(d.get('ownership_type')).lower(); st = B.clean(L.get('status')).lower()
    pp = d.get('_pp') or 'Public (listed)' if d.get('_pp') or listed(d) else 'Sovereign fund-owned' if 'sovereign' in own else 'State-owned' if 'state' in own or st.startswith('state') else 'Private: subsidiary of a listed group' if 'subsidiary of listed' in own or 'subsidiary of listed' in st else 'Private'
    lux = '; '.join(x for x in (('Flagship: ' + B.clean(d.get('flagship_projects'))) if B.clean(d.get('flagship_projects')) else '', ('Brand partners: ' + B.clean(d.get('branded_partners'))) if B.clean(d.get('branded_partners')) else '',
                                '; '.join(B.clean(e.get('evidence')) for e in d['re_luxury'] if isinstance(e, dict) and B.clean(e.get('evidence')))[:420]) if x) or 'Not recorded'
    past = B.clean(d.get('past_sponsorships'))
    sp = '; '.join(B.clean(s.get('rights_holder')) + ' (' + ', '.join(B.clean(s.get(k)) for k in ('sport', 'designation', 'announced') if B.clean(s.get(k))) + ')' for s in d['sponsorships'] if isinstance(s, dict) and B.clean(s.get('rights_holder')))
    ms = '; '.join(x for x in (('Sponsorships: ' + sp) if sp else '', ('Past sponsorships (ended): ' + past) if past and not NOTHING.match(past) else '', ('Motorsport or car-brand links: ' + B.clean(d.get('motorsport_links'))) if B.clean(d.get('motorsport_links')) else '') if x) or 'None found'
    return c + [seg, pp, lux, ms, onsheet]
def sheet(wb, title, rows, first=False, cols=None, widths=None, wrap=None):
    cols = cols or COLS; widths = widths or WIDTH; wrap = LONG if wrap is None else wrap
    ws = wb.active if first else wb.create_sheet(); ws.title = title[:31]; ws.append(cols)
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
    pubidx = {}
    for l in glob.glob(os.path.join(HERE, 'in_re*.jsonl')):
        for s in jl(l):
            if isinstance(s.get('have_public'), dict): pubidx[norm(B.clean(s['have_public'].get('Company Name') or s['name']))] = B.clean(s['have_public'].get('_sheet')).split(',')[0]
    recs = {}; alias = {}; f1 = {}; left = {}; later = {}; nfile = collections.Counter(); out_deep = set()
    files = sorted(glob.glob(os.path.join(HERE, 're*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 'd_*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 'c_re_top_*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 't_d_*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 'u_re_*.jsonl')))      # t_: the search top-up of 1 Dec 17:35 UTC; u_: records corrected after the second independent check
    # first pass, then the deep round, then the records corrected after the independent check: each replaces the one before
    orig = {}
    for p in files:
        key = os.path.basename(p)[:-6]; deep = 4 if key.startswith('u_') else 3 if key.startswith('t_') else 2 if key.startswith('c_') else 1 if key.startswith('d_') else 0
        for d in jl(p):
            if deep >= 2: key = orig.get(sorted(ckeys(d['name']))[0], key[2:] if deep == 3 else key)          # a checked or topped-up record keeps the market of the record it replaces
            else: orig[sorted(ckeys(d['name']))[0]] = key
            prep(d, key); nfile[('first pass', 'deep', 'checked', 'topped up', 'checked in the second round')[deep]] += 1; d['_deep'] = deep
            if deep >= 3 and B.clean(d.get('topup_summary')): d['_checked'] = '; '.join(v for v in (d.get('_checked'), 'second pass with web searches on 1 Dec 2026: ' + B.clean(d['topup_summary'])) if v)
            if deep >= 2 and B.clean(d.get('check_summary')): d['_checked'] = '; '.join(v for v in (d.get('_checked'), 'independent check on 1 Dec 2026: ' + B.clean(d['check_summary'])) if v)
            d['_pub'] = next((pubidx[k] for a in aliases(B.clean(d['name'])) for k in (norm(a),) if k in pubidx), '')
            d['A'] = assess(d); ks = ckeys(d['name']); k0 = next((alias[k] for k in ks if k in alias), None) or sorted(ks)[0]
            cur = recs.get(k0)
            if cur is None or deep > cur['_deep'] or (deep == cur['_deep'] and d['A']['total'] > cur['A']['total']): recs[k0] = d
            for k in ks: alias[k] = k0
    def known(n): return any(k in alias for k in ckeys(n))
    for pat, cut in (('f1_re*.jsonl', 3), ('df1_*.jsonl', 4)):
        for p in sorted(glob.glob(os.path.join(HERE, pat))):
            key = os.path.basename(p)[cut:-6]; key = key if key in KEY2M else 'd_' + key
            for d in jl(p):
                f1[sorted(ckeys(d['name']))[0]] = [B.clean(d['name']), B.clean(d.get('country')), B.clean(d.get('deal')), B.clean(d.get('since')), B.clean(d.get('source')), KEY2M.get(key, '')]
                if pat.startswith('df1'): out_deep |= ckeys(d['name'])
    for pat, cut in (('left_re*.jsonl', 5), ('dleft_*.jsonl', 6)):
        for p in sorted(glob.glob(os.path.join(HERE, pat))):
            key = os.path.basename(p)[cut:-6]; key = key if key in KEY2M else 'd_' + key
            for d in jl(p):
                rs = B.clean(d.get('reason')); row = [B.clean(d['name']), B.clean(d.get('country')), rs, B.clean(d.get('source')), KEY2M.get(key, '')]
                k = sorted(ckeys(d['name']))[0]
                if pat.startswith('dleft'): out_deep |= ckeys(d['name']); left[k] = row; later.pop(k, None)
                elif re.search(r'(?i)not researched|lower priority|later look|not confirmed', rs): later.setdefault(k, row)
                else: left.setdefault(k, row)
    for k0 in [k for k, d in recs.items() if not d['_deep'] and ckeys(d['name']) & out_deep]: del recs[k0]      # the deep round took it off (left out, or a current F1 deal)
    alive = set().union(*[ckeys(d['name']) for d in recs.values()]) if recs else set()
    left = [r for k, r in left.items() if not (ckeys(r[0]) & alive)]; later = [r for k, r in later.items() if not (ckeys(r[0]) & alive) and not (ckeys(r[0]) & out_deep)]
    f1 = list(f1.values())
    for r in f1:
        nt = next((v for k, v in (REVIEW.get('f1_note') or {}).items() if ckeys(k) & ckeys(r[0])), '')
        if nt: r[2] = r[2] + ' | Checked 1 Dec 2026: ' + nt
    ranked = []; verify = []
    for k0 in [k for k, d in recs.items() if B.clean(d['name']) in REVIEW['unit_of']]:
        d = recs.pop(k0); left.append([B.clean(d['name']), B.clean(d.get('hq_country')), 'A unit of ' + REVIEW['unit_of'][B.clean(d['name'])] + ', which is on the list under the same brand', '', KEY2M.get(d['_cluster'], '')])
    for k0 in [k for k, d in recs.items() if B.clean(d['name']) in (REVIEW.get('drop') or {})]:
        d = recs.pop(k0); left.append([B.clean(d['name']), B.clean(d.get('hq_country')), REVIEW['drop'][B.clean(d['name'])], '', KEY2M.get(d['_cluster'], '')])
    for d in recs.values():
        st, on = onsheets(d)
        if st == 'f1':
            if not any(ckeys(d['name']) & ckeys(x[0]) for x in f1): f1.append([B.clean(d['name']), B.clean(d.get('hq_country')), on, '', '', KEY2M.get(d['_cluster'], '')])
            continue
        lux = any(isinstance(e, dict) and B.clean(e.get('evidence')) and B.clean(e.get('source')).startswith('http') for e in d['re_luxury'])
        strain = bool(B.clean(d.get('distress'))) and B.clean(d.get('profitability')).lower().startswith('loss') and d['A']['tier'] in (0, 5)      # a large developer with a loss year stays ranked, with the strain in its notes and score
        hold = (REVIEW.get('hold') or {}).get(B.clean(d['name']), '')
        row = cells(d, on); mk = KEY2M.get(d['_cluster'], 'Other')
        if not d['_deep']: row[20] = 'First-pass research: its figures and news page have not been read in depth yet. ' + str(row[20])
        if UAE.match(B.clean(d.get('hq_country'))): mk = 'UAE'
        if mk.startswith('Catch-up'): mk = {'japan': 'Japan and South Korea', 'thailand': 'South-East Asia', 'united states': 'United States', 'usa': 'United States'}.get(B.clean(d.get('hq_country')).lower(), mk)
        d['_hold'] = hold
        (ranked if d['A']['route'] != 'none' and lux and not strain and not hold else verify).append((mk, d, row))
    order = lambda t: (t[1]['A']['tier'] or 9, -t[1]['A']['total'], B.clean(t[1]['name']).lower())
    ranked.sort(key=order); verify.sort(key=order)
    for mk, d, row in verify:
        row[3] = 'To Verify'
        why = d['_hold'] if d.get('_hold') else 'no financial route met on a page yet' if d['A']['route'] == 'none' else 'luxury positioning not shown on a page' if not any(isinstance(e, dict) and B.clean(e.get('source')).startswith('http') for e in d['re_luxury']) else 'loss-making and under strain'
        row[20] = 'On this tab because: ' + why + '. ' + str(row[20])
    wb = Workbook(); tiers = ['Tier 1', 'Tier 2', 'Tier 3', 'Tier 4', 'Tier 5', 'Unverified']
    def tsplit(rows): c = collections.Counter(str(r[2]).split(':')[0] for r in rows); return [c.get(t, 0) for t in tiers]
    seg = lambda rows, v: sum(1 for r in rows if r[22] == v)
    S1 = [['Formula 1 prospects: luxury real estate developers, residential and commercial, public and private (built ' + TODAY + ')'], [],
          ['Tab', 'Developers', 'Tier 1 (USD 20M+)', 'Tier 2 (USD 8M to 20M)', 'Tier 3 (USD 3M to 8M)', 'Tier 4 (USD 1M to 3M)', 'Tier 5 (below USD 1M)', 'No tier yet', 'Public (listed)', 'Private or state-owned', 'Residential', 'Commercial', 'Mixed-use', 'Not on any of your sheets']]
    def line(name, rows):
        return [name, len(rows)] + tsplit(rows) + [sum(1 for r in rows if r[23] == 'Public (listed)'), sum(1 for r in rows if r[23] != 'Public (listed)'), seg(rows, 'Residential'), seg(rows, 'Commercial'), seg(rows, 'Mixed-use'), sum(1 for r in rows if str(r[26]).startswith('No'))]
    NT = REVIEW.get('not_top') or {}
    top = sorted([t for t in ranked if t[1]['_deep'] and B.clean(t[1]['name']) not in NT], key=lambda t: (-t[1]['A']['total'], B.clean(t[1]['name']).lower()))[:75]
    top.sort(key=order); toprows = [r for mk, d, r in top]
    allrows = [r for mk, d, r in ranked]; bym = collections.OrderedDict((m, [r for mk, d, r in ranked if mk == m]) for m in MARKET)
    S1.append(line('Top 75 Prospects (the 75 highest priority scores)', toprows))
    S1.append(line('All Developers', allrows))
    for m, rows in bym.items():
        if rows: S1.append(line(m, rows))
    S1 += [[], line('Verification Required (not counted above)', [r for mk, d, r in verify]), ['Current F1 Partners (not prospects)', len(f1)], ['Looked At - Left Out', len(left)], ['Named - Not Yet Researched', len(later)], [],
           ['How to read it'],
           ['Top 75 Prospects: the 75 developers with the highest priority scores among those researched in depth. All Developers and the market tabs hold every developer that qualifies.'],
           ['Every tab is sorted Tier 1 to Tier 5, then the rows with no tier; inside a tier the priority score (0 to 100) decides. The tiers and the score use the same rules as your other lists: financial capacity 35, Formula 1 fit 30, buying intent 25, accessibility 10.'],
           ['A developer is on the ranked tabs only when a page shows its luxury or prime positioning AND a financial route is met on a page. Everything else researched is on Verification Required with the reason.'],
           ['The last five columns are specific to this list: segment, public or private, luxury credentials, sponsorships and motorsport or car-brand links, and whether the company is already on one of your sheets.'],
           ['Developers that hold a current Formula 1 deal are on their own tab: they are not prospects, but they show which teams and races already have a real estate partner.']]
    ws = wb.active; ws.title = 'Summary'
    for r in S1: ws.append(r)
    ws.column_dimensions['A'].width = 48
    for j in range(2, 15): ws.column_dimensions[get_column_letter(j)].width = 14
    ws['A1'].font = Font(bold=True, size=12)
    for j in range(1, 15):
        h = ws.cell(3, j); h.font = Font(bold=True, color='FFFFFF'); h.fill = HEAD; h.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[3].height = 44
    sheet(wb, 'Top 75 Prospects', toprows)
    sheet(wb, 'All Developers', allrows)
    for m, rows in bym.items():
        if rows: sheet(wb, re.sub(r'[\\/*?:\[\]]', ' ', m.split(' (')[0]), rows)
    sheet(wb, 'Verification Required', [r for mk, d, r in verify])
    sheet(wb, 'Current F1 Partners', sorted(f1), cols=['Developer', 'Country', 'Formula 1 Deal', 'Since', 'Source', 'Market'], widths=[34, 22, 70, 12, 70, 28], wrap={3, 5})
    sheet(wb, 'Looked At - Left Out', sorted(left, key=lambda r: (r[4], r[0].lower())), cols=['Developer', 'Country', 'Why It Is Not on the List', 'Source', 'Market'], widths=[36, 22, 70, 70, 28], wrap={3, 4})
    sheet(wb, 'Named - Not Yet Researched', sorted(later, key=lambda r: (r[4], r[0].lower())), cols=['Developer', 'Country', 'Status', 'Source', 'Market'], widths=[36, 22, 70, 70, 28], wrap={3, 4})
    wb.save(path)
    pr = collections.Counter(d['A']['priority'] for mk, d, r in ranked)
    print(path, '| records read', sum(nfile.values()), dict(nfile))
    print('checked:', sum(1 for mk, d, r in ranked if d['_deep'] in (2, 4)), '| deep records among the ranked:', sum(1 for mk, d, r in ranked if d['_deep']), '| first pass only:', sum(1 for mk, d, r in ranked if not d['_deep']), '| not yet researched', len(later))
    for u in UNREVIEWED: print('  UNREVIEWED', u)
    for u in sorted(set(FINWARN)): print(' ', u)
    print('ranked', len(ranked), dict(zip(tiers, tsplit(allrows))), '| priority', dict(pr), '| verification', len(verify), '| F1 partners', len(f1), '| left out', len(left))
    print('top 75: lowest score', min(t[1]['A']['total'] for t in top) if top else None, '| public', sum(1 for r in toprows if r[23] == 'Public (listed)'), '| not on any sheet', sum(1 for r in toprows if str(r[26]).startswith('No')),
          '| by market', dict(collections.Counter(mk for mk, d, r in top)))
    print('public', sum(1 for r in allrows if r[23] == 'Public (listed)'), '| private or state', sum(1 for r in allrows if r[23] != 'Public (listed)'), '| not on any sheet', sum(1 for r in allrows if str(r[26]).startswith('No')),
          '| by market', {m: len(v) for m, v in bym.items() if v})
    json.dump([{'name': B.clean(d['name']), 'market': mk, 'tier': d['A']['tier'], 'score': d['A']['total'], 'priority': d['A']['priority'], 'route': d['A']['route'], 'key': d['_cluster'], 'deep': d['_deep'], 'conf': B.clean(d.get('conf'))} for mk, d, r in ranked],
              open(os.path.join(HERE, 'ranked_last.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    main(sys.argv[1])
