"""Usage: coverage.py <out.xlsx>      (venv python, -I; about two minutes)
The supporting workbook the fourth instruction asks for (29 Nov 2026, deliverables 5 to 10). It does not change the prospect
workbook. Tabs:
  Read Me                  what each tab is and how far the research has got
  Coverage Matrix          sector x geographic market: ownership, route, discovery sources, coverage achieved, gap
  Subsectors               sector x subsector counts
  Coverage by Route        every financial route: its discovery tasks, what they found, what is researched, what is left
  Coverage by Ownership    every ownership structure, the same way
  Miss Rate Summary        the miss rate by kind of source: the measure of diminishing returns
  Sources and Miss Rates   every source a researcher opened, with how many of its companies were in no register (the miss rate)
  Tasks Run                every research task and its result, from batches/b03/launch_log.md
  Test Cases               the missing-company audits (x13, x14, x15): each test company and whether it was known
  Clay vs Web              what each discovery stream found and what became of it
  Subsidiaries and Parents every subsidiary on the list with its immediate and ultimate parent
  Blind Spots              the audit of earlier instructions (a01): what each one left out and its status
  Limitations              sources that would not open, open queues, open questions
  Register 1..n            the discovery and deduplication register: one row per company found by any stream
Numbers are counted from the files at the moment of the run; nothing is typed in by hand except the wording."""
import datetime, glob, json, os, re, sys
from collections import Counter, defaultdict
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
import build as B, score as S, batch2 as X2, consolidated as C
from register import norm
BD = os.path.join(H, 'batches', 'b03')
HEAD = PatternFill('solid', fgColor='1F3864'); WRAP = Alignment(wrap_text=True, vertical='top'); TOP = Alignment(vertical='top')

M_ = {'North America': 'united states|usa|us|canada|bermuda|puerto rico',
      'Latin America': 'mexico|brazil|argentina|chile|colombia|peru|uruguay|panama|ecuador|guatemala|costa rica|dominican republic|venezuela|paraguay|bolivia|el salvador|honduras|nicaragua|jamaica|trinidad and tobago|suriname|saint lucia|bahamas|barbados|cayman islands',
      'United Kingdom and Ireland': 'united kingdom|uk|england|scotland|wales|northern ireland|ireland|jersey|guernsey|isle of man',
      'Germany, Austria, Switzerland': 'germany|austria|switzerland|liechtenstein',
      'France and Benelux': 'france|belgium|netherlands|luxembourg|monaco',
      'Southern Europe': 'spain|italy|portugal|greece|malta|cyprus|andorra|san marino',
      'Nordics': 'sweden|norway|denmark|finland|iceland|greenland|faroe islands',
      'Central and Eastern Europe': 'poland|czech republic|czechia|hungary|romania|bulgaria|slovakia|slovenia|croatia|serbia|ukraine|estonia|latvia|lithuania|moldova|north macedonia|bosnia and herzegovina|montenegro|albania|kosovo|belarus',
      'Turkey': 'turkey|türkiye|turkiye',
      'Middle East': 'saudi arabia|united arab emirates|uae|qatar|kuwait|bahrain|oman|israel|jordan|lebanon|iraq|egypt|palestine|yemen|iran|syria',
      'Africa': 'south africa|nigeria|kenya|morocco|ghana|ethiopia|tanzania|mauritius|algeria|tunisia|angola|botswana|uganda|senegal|côte d\'ivoire|cote d\'ivoire|ivory coast|zambia|namibia|rwanda|cameroon|madagascar|mozambique|zimbabwe|dr congo|libya|mauritania|seychelles|mali|benin|togo|gabon|sudan|malawi',
      'India and South Asia': 'india|pakistan|bangladesh|sri lanka|nepal|maldives|bhutan',
      'China, Hong Kong, Taiwan': 'china|hong kong|taiwan|macau|macao|mongolia',
      'Japan': 'japan', 'South Korea': 'south korea|korea|republic of korea',
      'South-East Asia': 'singapore|indonesia|thailand|vietnam|malaysia|philippines|cambodia|myanmar|brunei|laos',
      'Australia and New Zealand': 'australia|new zealand|french polynesia|fiji|papua new guinea',
      'Central Asia and Caucasus': 'kazakhstan|uzbekistan|azerbaijan|georgia|armenia|kyrgyzstan|tajikistan|turkmenistan'}
MARKET = {c: m for m, cs in M_.items() for c in cs.split('|')}; MARKETS = list(M_) + ['Country not recorded']
def market(country):
    c = B.clean(country).lower(); c = re.sub(r'\s*\(.*?\)', '', c).split('/')[0].strip(); c = c.split(',')[-1].strip()
    return MARKET.get(c) or ('Country not recorded' if not c or 'verif' in c else next((m for k, m in MARKET.items() if len(k) > 4 and k in c), 'Country not recorded'))
OWN = [('Venture-backed', r'venture'), ('Private equity-backed', r'private equity'), ('Family- or founder-owned, bootstrapped', r'family|founder|bootstrap|privately held group|foundation'),
       ('State-owned or sovereign fund-backed', r'state|sovereign'), ('Subsidiary of a listed group', r'subsidiary of listed'), ('Subsidiary of a private group or joint venture', r'subsidiary|joint venture'),
       ('Co-operative, mutual or partnership', r'co-?operative|mutual|partnership')]
def own(v):
    v = B.clean(v).lower()
    return next((lab for lab, rx in OWN if re.search(rx, v)), 'Ownership to verify' if not v or 'verif' in v or v == 'other' else 'Other private')
OWNS = [o[0] for o in OWN] + ['Other private', 'Ownership to verify']
FAMILY = [(r'^clay', 'Clay company search'), (r'^v\d\d', 'Investor portfolios'), (r'^(y01|x09|x1[0-2])', 'Funding lists and funding audits'), (r'^y02', 'ARR and SaaS lists'), (r'^y03', 'Lender schedules and profit rankings'),
          (r'^y04', 'Growth rankings (exceptional bands)'), (r'^y05', 'Buyouts, take-privates and carve-outs'), (r'^y06', 'Asset-manager rosters (AUM)'), (r'^y07', 'Sponsor rosters'),
          (r'^y08', 'Operational-scale rankings'), (r'^y09', 'Hidden champions and bootstrapped lists'), (r'^y10', 'Family-business lists'), (r'^(y11|y12a|u\d)', 'Subsidiary and brand lists of groups'),
          (r'^(y12|y13)', 'Follow-up sweeps'), (r'^(k\d|kk\d|c\d|cc\d)', 'National rankings and registries'), (r'^(t\d|tt\d|d\d|e\d|f\d)', 'Sector research'), (r'^x\d', 'Missing-company audits'),
          (r'^(q|h|g|r)\d', 'Research queue (found while researching)')]
def family(cluster):
    c = B.clean(cluster).lower()
    return next((lab for rx, lab in FAMILY if re.search(rx, c)), 'Other web research')
THR = {'revenue': 150, 'equity_funding': 100, 'valuation': 1000, 'aum': 5000, 'ebitda': 20, 'arr': 50, 'transaction_value': 1000, 'acquisition_value': 1000}
BAND = {'revenue': 75, 'equity_funding': 75, 'valuation': 500}
ROUTE_OF = {'equity_funding': 'Equity funding (USD 100M+; exceptional 75-100M)', 'revenue': 'Revenue (USD 150M+; exceptional 75-150M)', 'arr': 'Annual recurring revenue (USD 50M+)', 'ebitda': 'EBITDA (USD 20M+)',
            'valuation': 'Valuation (USD 1B+; exceptional 500M-1B)', 'transaction_value': 'Acquisition or transaction value (USD 1B+)', 'acquisition_value': 'Acquisition or transaction value (USD 1B+)',
            'aum': 'Assets under management (USD 5B+)', 'sponsorship': 'Existing substantial sponsorship', 'parent_backing': 'Parent or state backing'}
ROUTE_TASKS = {'Equity funding (USD 100M+; exceptional 75-100M)': 'v01-v22 investor portfolios; y01a-c funding totals; x09-x12 funding audits; y13 Japan and Korea funding; clay_j01-j03, j06, j07, j09 (funding range on every row)',
               'Revenue (USD 150M+; exceptional 75-150M)': 'k and kk national rankings and registries; t sector research; y04 growth rankings; y09 hidden champions; y10 family business; Clay revenue brackets (leads only)',
               'Annual recurring revenue (USD 50M+)': 'y02 ARR and SaaS lists', 'EBITDA (USD 20M+)': 'y03 lender schedules and profit rankings; y03b sources that state EBITDA',
               'Valuation (USD 1B+; exceptional 500M-1B)': 'unicorn lists (h01-h04, x07); y01c; y04 Hurun gazelles and cheetahs; y13',
               'Acquisition or transaction value (USD 1B+)': 'y05 buyouts and take-privates; y05b delisting lists; v17-v20 buyout portfolios',
               'Assets under management (USD 5B+)': 'y06 asset-manager rosters; t04 investment sector research', 'Existing substantial sponsorship': 'y07a motorsport and US leagues; y07b football and global sport',
               'Parent or state backing': 'v21 state holdings; y11a, y11b subsidiaries; y12a labels and studios; clay_j08 subsidiaries; u subsidiary research',
               'Alternative indicators of scale (two or more)': 'y08a-e operational-scale rankings; clay_j04 growth; clay_j05 staff of 2,000+ without revenue'}

def sheet(wb, title, cols, rows, widths, wrap=(), first=False, freeze='A2'):
    ws = wb.active if first else wb.create_sheet(); ws.title = title[:31]; ws.append(cols)
    for r in rows: ws.append([('' if v is None else v.lstrip('=+ ') if isinstance(v, str) and v[:1] in '=+' else v) for v in r])       # a text that starts with = would be read as a formula
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
        h = ws.cell(1, j); h.font = Font(bold=True, color='FFFFFF'); h.fill = HEAD; h.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[1].height = 36; ws.freeze_panes = freeze
    if rows: ws.auto_filter.ref = f'A1:{get_column_letter(len(cols))}{len(rows) + 1}'
    if wrap and len(rows) <= 3000:
        for i in range(2, len(rows) + 2):
            for j in range(1, len(cols) + 1): ws.cell(i, j).alignment = WRAP if j in wrap else TOP
    return ws
def text(wb, title, lines, first=False):
    ws = wb.active if first else wb.create_sheet(); ws.title = title[:31]; ws.column_dimensions['A'].width = 150
    for l in lines:
        ws.append([l[0] if isinstance(l, tuple) else l]); c = ws.cell(ws.max_row, 1); c.alignment = WRAP
        if isinstance(l, tuple): c.font = Font(bold=True, size=12)
    return ws
def pct(a, b): return f'{round(100 * a / b)}%' if b else ''
def num(v):
    try: return float(v)
    except Exception: return None

def main(path):
    tmp = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'coverage_build.xlsx')
    rows, W, made = C.main(tmp, hold=True, research_only=True, plain=True); Q = [t[3] for t in rows]              # the prospect list exactly as the lead workbook has it
    D = B.load('b03'); Q3, W3, I3, tab3 = B.classify(D['recs']); X = B.classify.discovered
    R, raw = X2.register(D, Q3, W3, I3, X, 'b03'); leads = X2.clay_leads(R, 'b03')
    qn = {norm(B.clean(d['name'])) for d in Q}; wn = {norm(B.clean(d['name'])) for d in W}
    disc = {}; seen_in = defaultdict(set)
    for d in D['disc']:
        k = norm(B.clean(d['name'])); disc.setdefault(k, d); seen_in[k].add(d.get('_cluster'))
    def lead_metric(k, r):
        """(route label, has a figure at a standard threshold, in an exceptional band) for a register row nobody has researched"""
        d = disc.get(k) or disc.get(norm(r['name'])) or {}; c = r.get('clay') or {}
        m = B.clean(d.get('metric')).lower(); u = num(d.get('usd_m')); rh = B.clean(d.get('route_hint')).lower()
        lo = X2.REV.get(B.clean(c.get('annual_revenue'))); fr = {'$50M - $100M': 50, '$100M - $250M': 100, '$250M+': 250}.get(B.clean(c.get('funding_range')))
        lab = ROUTE_OF.get(m) or ('Alternative indicators of scale (two or more)' if rh.startswith('c ') or m in ('sites', 'employees', 'staff', 'fleet', 'stores') else '')
        std = bool(u and m in THR and u >= THR[m]) or (m in ('sponsorship', 'parent_backing') and bool(B.clean(d.get('figure'))))
        exc = bool(u and m in BAND and BAND[m] <= u < THR[m])
        if not lab and fr: lab = ROUTE_OF['equity_funding']; std = std or fr >= 100; exc = exc or fr == 50
        if not lab and lo: lab = ROUTE_OF['revenue']; std = std or lo >= 200; exc = exc or lo == 75
        cbr = r.get('crunchbase') or {}; cf = (num(cbr.get('funding_total_usd')) or 0) / 1e6          # Crunchbase cross-check row (1 Dec 2026): a lead like a Clay row
        if not lab and cf: lab = ROUTE_OF['equity_funding']; std = std or cf >= 100; exc = exc or 75 <= cf < 100
        if not lab and B.clean(cbr.get('revenue_estimate')): lab = ROUTE_OF['revenue']                # Crunchbase's revenue estimate is often a group's figure on a unit: never counted as a lead figure
        return lab or 'No figure yet', std, exc, B.clean(d.get('ownership_hint')), d
    # ------------------------------------------------------------------ matrix
    cell = defaultdict(lambda: {'q': 0, 'w': 0, 'new': 0, 'newfig': 0, 'out': 0, 'own': Counter(), 'route': Counter(), 'fam': Counter(), 'sub': Counter()})
    for d in Q:
        c = cell[(d['sector'], market(d.get('hq_country')))]; c['q'] += 1; c['own'][own(d.get('ownership_type'))] += 1; c['route'][d['A']['route']] += 1
        if B.clean(d.get('subsector')): c['sub'][B.clean(d['subsector']).lower()[:48]] += 1
    for d in W: cell[(d['sector'], market(d.get('hq_country')))]['w'] += 1
    byroute = defaultdict(Counter); byown = defaultdict(Counter); stages = Counter(); regrows = []
    for d in Q:
        M = d['A']['M']; a = d['A']
        if a['route'] == 'A': ks = S.std_hits(d, M); lab = ROUTE_OF.get(ks[0]) if ks else ('Parent or state backing' if S.backing(d) else 'Existing substantial sponsorship')
        elif a['route'] == 'B': ks = [k for k, (lo, hi) in S.EXC.items() if k in M and lo <= M[k][0] < hi]; lab = ROUTE_OF.get(ks[0]) if ks else 'Revenue (USD 150M+; exceptional 75-150M)'
        else: lab = 'Alternative indicators of scale (two or more)'
        byroute[lab]['q' + a['route']] += 1; byown[own(d.get('ownership_type'))]['q'] += 1
    for d in W: byown[own(d.get('ownership_type'))]['w'] += 1; byroute['No route met yet (Verification Required)']['w'] += 1
    for k, r in R.items():
        st = r['stage']; stages[st] += 1; sec = r['sector'] if r['sector'] in B.SECTORS else 'Sector not recorded'; mk = market(r['country'])
        fams = sorted({family(o) for o in r['origins']} | ({'Clay company search'} if 'Clay' in r['streams'] else set()) | ({'Crunchbase cross-check'} if 'Crunchbase' in r['streams'] else set()))
        c = cell[(sec, mk)]
        for f in fams: c['fam'][f] += 1
        lab = fig = ''
        if st == 'New: not yet researched':
            lab, std, exc, oh, d0 = lead_metric(k, r); c['new'] += 1; c['newfig'] += 1 if std else 0
            byroute[lab]['new'] += 1; byroute[lab]['newstd'] += 1 if std else 0; byroute[lab]['newexc'] += 1 if exc and not std else 0
            byown[own(oh)]['new'] += 1; byown[own(oh)]['newstd'] += 1 if std else 0
        elif st.startswith('Left out') or st.startswith('Not researched'): c['out'] += 1
        status = ('On the list: ranked' if norm(r['name']) in qn else 'On the list: Verification Required' if norm(r['name']) in wn else
                  'Researched; removed because it is on one of your own sheets' if st in ('Ranked', 'Verification watchlist') else st)
        regrows.append((0 if status.startswith('On the list: r') else 1 if status.startswith('On the list') else 2 if st.startswith('New') else 3, r['name'].lower(),
                        [r['name'], r['site'], r['country'], r['sector'], r.get('via') or '', '; '.join(fams), '; '.join(sorted(o for o in r['origins'] if o))[:120], r['figure'][:160], lab, status, B.clean(r['where'] or r['check'])[:160], '; '.join(r['sources'][:2])[:250]]))
    MX = []
    for s in B.SECTORS + ['Sector not recorded']:
        for m in MARKETS:
            c = cell.get((s, m))
            if not c or not (c['q'] + c['w'] + c['new'] + c['out']): continue
            found = c['q'] + c['w'] + c['new'] + c['out']; done = c['q'] + c['w'] + c['out']
            cov = f"{done:,} of {found:,} found companies assessed ({pct(done, found)}); {c['q']:,} qualified"
            gap = []
            if c['new']: gap.append(f"{c['new']:,} found and not yet researched" + (f", {c['newfig']:,} of them with a qualifying lead figure" if c['newfig'] else ''))
            if c['w']: gap.append(f"{c['w']:,} need a financial figure confirmed")
            if c['own'].get('Ownership to verify'): gap.append(f"owner to confirm for {c['own']['Ownership to verify']:,}")
            if found < 10 and s != 'Sector not recorded' and m != 'Country not recorded': gap.append('thin: fewer than ten companies found here by any source')
            MX.append([s, m, '; '.join(f'{k} ({v})' for k, v in c['sub'].most_common(5)), c['q']] + [c['own'].get(o, 0) for o in OWNS] + [c['route'].get('A', 0), c['route'].get('B', 0), c['route'].get('C', 0), c['w'], c['new'], c['newfig'], c['out'],
                      '; '.join(f'{k} ({v})' for k, v in c['fam'].most_common()), cov, '; '.join(gap) or 'none recorded'])
    wb = Workbook(); now = datetime.datetime.now(datetime.timezone.utc)
    # ------------------------------------------------------------------ sources and miss rates
    SRC = []; tot = Counter(); kind = defaultdict(Counter)
    for fp in sorted(glob.glob(os.path.join(BD, 'notes_*.txt')) + glob.glob(os.path.join(H, 'discovery', 'clay', 'notes_*.txt'))):
        key = os.path.basename(fp)[6:-4]
        for l in open(fp, encoding='utf-8', errors='replace'):
            if not l.startswith('SOURCE'): continue
            p = [x.strip() for x in l.split('|')]; g = lambda lab: next((int(re.search(r'\d[\d,]*', x.split(':', 1)[-1]).group(0).replace(',', '')) for x in p if x.lower().startswith(lab) and ':' in x and re.search(r'\d', x.split(':', 1)[-1])), None)
            on, kn, ex, nf, fg = g('companies on it'), g('already known'), g('listed, f1'), g('not found anywhere'), g('of those with')
            ok = bool(on) and nf is not None and nf <= on
            SRC.append([key, family(key), p[1] if len(p) > 1 else '', on, kn, ex, nf, fg, pct(nf, on) if ok else ''])
            tot['n'] += 1
            if ok:
                for k_, v in (('on', on), ('nf', nf), ('fg', fg)): tot[k_] += v or 0; kind[family(key)][k_] += v or 0
                kind[family(key)]['n'] += 1
    # ------------------------------------------------------------------ tasks run
    TASKS = []
    lp = os.path.join(BD, 'launch_log.md')
    for l in (open(lp, encoding='utf-8') if os.path.exists(lp) else []):
        m = re.search(r'finished: ([A-Za-z0-9_]+)[^:]*: (.*)$', l.strip())
        if m: TASKS.append([m.group(1), family(m.group(1)), m.group(2)[:1500]])
    # ------------------------------------------------------------------ test cases
    TC = []; tcs = Counter()
    for fp in sorted(glob.glob(os.path.join(BD, 'disc_x1[3-9]_testcases*.jsonl'))):
        key = os.path.basename(fp)[5:-6]
        for d in B.read_jsonl(fp):
            if not isinstance(d, dict) or not B.clean(d.get('name')): continue
            chk = B.clean(d.get('check')).upper(); k = norm(B.clean(d['name']))
            now_ = 'On the list' if k in qn or k in wn else 'On your master' if 'MASTER' in chk else 'Delivered earlier' if 'DELIVER' in chk else R[k]['stage'] if k in R else chk.title() or 'Unknown'
            known = 'No: in no register when tested' if chk in ('NEW', 'NOT FOUND', '') or 'NOT FOUND' in chk else 'Yes'
            TC.append([key, B.clean(d.get('test_set')), d['name'], B.clean(d.get('hq_country')), B.clean(d.get('ownership_hint')), B.clean(d.get('figure'))[:200], known, re.split(r'\s*[\(\[]', chk)[0].capitalize(), now_, B.clean(d.get('source'))])
            tcs[(key, known[:2])] += 1
    # ------------------------------------------------------------------ subsidiaries and parents
    SUB = []
    for d, lst in [(d, 'Ranked') for d in Q] + [(d, 'Verification Required') for d in W]:
        o = B.clean(d.get('ownership_type')).lower(); pi = B.clean(d.get('parent_immediate'))
        if pi.lower() in ('none', 'n/a', 'na', '-'): pi = ''
        if not (pi or 'subsidiary' in o or 'joint venture' in o): continue
        pl = B.clean(d.get('parent_listed')).lower()
        SUB.append([B.clean(d['name']), d['sector'], B.clean(d.get('hq_country')), B.clean(d.get('ownership_type')) or 'requires verification', pi or 'Parent not identified on the pages read', B.clean(d.get('parent_ultimate')) or (pi and 'Same as the immediate parent') or '',
                    {'listed': 'Listed', 'private': 'Privately held', 'state': 'State-owned'}.get(pl, 'To verify'), B.clean(d.get('pe_swf_owner')), d.get('_parent_master') or 'No', d.get('_parent_f1') or 'No',
                    B.clean(d.get('marketing_autonomy')) or 'unknown', B.clean(d.get('parent_backing'))[:200], lst, d['A']['priority'] if lst == 'Ranked' else 'To Verify', d['A']['total']])
    SUB.sort(key=lambda r: (r[12] != 'Ranked', -r[14], r[0].lower()))
    # ------------------------------------------------------------------ blind spots (a01 table)
    BS = []
    ap = os.path.join(BD, 'a01_instruction_audit.md'); sec = ''
    for l in (open(ap, encoding='utf-8') if os.path.exists(ap) else []):
        if l.startswith('###') or l.startswith('## '): sec = l.strip('# \n')
        if l.startswith('|') and re.match(r'\|\s*\d+', l):
            p = [x.strip().replace('**', '').replace('`', '') for x in l.strip().strip('|').split('|')]
            if len(p) >= 6: BS.append([sec, p[0], p[1], p[2], p[3], p[4], p[5]])
    # ------------------------------------------------------------------ limitations: what would not open, from the notes and the log
    blocked = []
    for t in TASKS:
        if not re.match(r'^(v\d|y\d|x09|x1|k2|clay_j|w\d)', t[0]): continue
        for seg in re.split(r';\s*', t[2]):
            if re.search(r'(?i)not reached|not opened|blocked|did not open|would not open|refused|\b403\b|did not resolve|site down', seg): blocked.append(f'{t[0]}: {seg.strip()[:400]}')
    pend = [l.strip() for l in open(os.path.join(BD, 'pending.txt')) if l.strip()]
    # ------------------------------------------------------------------ write
    n_new = stages.get('New: not yet researched', 0); n_fig = sum(v['newstd'] for v in byroute.values())
    # ------------------------------------------------------------------ Crunchbase cross-check (1 Dec 2026): a validation source only. tools/cbcheck.py wrote `where` into each row on the day of the check
    CBL = [('cb_equity_100m_private_active', 'Cumulative equity funding of USD 100M or more: every private, active company Crunchbase returned'),
           ('cb_round_75m_since_dec2024_equity_under_100m', 'One equity round of USD 75M or more since 1 Dec 2024 with cumulative equity under USD 100M (exceptional band)'),
           ('cb_valuation_1bn_equity_under_100m', 'Valuation of USD 1bn or more with equity funding under USD 100M or not stated'),
           ('cb_revenue_10bn_private_active', 'Estimated revenue of USD 10bn or more: every private, active company Crunchbase returned')]
    def cbline(label, rows, note=''):
        c = Counter(d.get('where') or '?' for d in rows); n = len(rows); out_ = c['master'] + c['delivered'] + c['f1'] + c['listed']; el = n - out_
        own_ = c['researched'] + c['watch'] + c['left out'] + c['register'] + c['queued']; miss = c['MISS'] + c['possible']
        return [label, n, out_, el, own_, pct(own_, el), c['researched'] + c['watch'] + c['left out'], c['register'] + c['queued'], c['older sheet'], c['set aside'], miss, pct(miss, el), note]
    CB = []; cbrows = {}
    for key, lab in CBL:
        fp = os.path.join(H, 'discovery', 'crunchbase', key + '.jsonl')
        cbrows[key] = [json.loads(l) for l in open(fp, encoding='utf-8') if l.strip()] if os.path.exists(fp) else []
    E = cbrows.get('cb_equity_100m_private_active') or []
    if E:
        CB.append(cbline(CBL[0][1], E, 'The companies missed sit almost entirely between USD 100M and 150M. Above USD 150M nearly everything not found by the research is on your older sheet, which was itself built from Crunchbase searches at USD 150M and up; so the fair measure of the research is the column "Reached by the research\'s own streams".'))
        for lab, lo, hi in (('   of which USD 1,000M and above', 1000, 1e9), ('   of which USD 500M to 1,000M', 500, 1000), ('   of which USD 250M to 500M', 250, 500), ('   of which USD 150M to 250M', 150, 250), ('   of which USD 100M to 150M', 100, 150)):
            ln = cbline(lab, [d for d in E if lo <= (d.get('equity_funding_usd_m') or 0) < hi])
            if lo == 100: ln[-1] = f"The band your older sheet's searches did not cover, so the clearest test of the research itself: the investor-portfolio and funding sweeps had reached {ln[5]} of it and {ln[11]} was in no file when research stopped."
            CB.append(ln)
        for lab, st in (('   of which still operating independently (Crunchbase status)', 'operating'), ('   of which acquired since (Crunchbase status)', 'was_acquired')):
            CB.append(cbline(lab, [d for d in E if d.get('status') == st]))
    for key, lab in CBL[1:]:
        rows_ = cbrows.get(key) or []
        if not rows_: continue
        note = ''
        if 'revenue' in key:
            g = Counter((d.get('cb_guess') or '').split(':')[0].split(' of ')[0] or 'company' for d in rows_ if d.get('where') in ('MISS', 'possible'))
            note = (f"NOT a usable miss rate. Crunchbase puts a group's revenue estimate on its units, so the rows it returns are full of country units of listed groups, universities, hospitals and public bodies. "
                    f"Of the rows in no file, {g.get('unit', 0)} are units of a listed company, an F1 partner or a master name by their name and {g.get('institution', 0)} are institutions by their name; a reading of 90 of the other {g.get('company', 0)} found about one separate company in ten. "
                    "They are kept as leads at the back of the queue.")
        CB.append(cbline(lab, rows_, note))
    cb_all = sum(len(v) for v in cbrows.values()); cbE = cbline('', E) if E else None
    CB_LINE = ("Crunchbase: not used." if not cbE else
               f"Crunchbase: used on 1 Dec 2026 as a cross-check only ({cb_all:,} rows from four searches; see Crunchbase Cross-Check). Nothing on the prospect list rests on it and no task depends on it. "
               f"Of the {cbE[1]:,} private, active companies it lists with cumulative equity funding of USD 100M or more, {cbE[2]:,} are on your master, delivered, F1 partners or listed. Of the other {cbE[3]:,}, the research's own streams had reached {cbE[4]:,} ({cbE[5]}); "
               f"{cbE[8]:,} were known only from your older sheet, {cbE[9]:,} only from leads set aside by the access rule, and {cbE[10]:,} ({cbE[11]}) were in no file. The names not yet researched are in the register as Crunchbase leads; none is researched yet.")
    pr = Counter(d['A']['priority'] for d in Q)
    text(wb, 'Read Me', [
        ('Formula 1 prospects, non-public companies: research coverage and register',),
        f"Counted from the research files on {now:%d %b %Y, %H:%M} UTC. This workbook supports the prospect workbook (F1-New-Brands-Research-Only); it does not replace it and the prospect format is unchanged.", '',
        ('Where the research stands',),
        f"On the list now: {len(Q):,} qualified companies (High {pr.get('High', 0)}, Medium {pr.get('Medium', 0)}, Watchlist {pr.get('Watchlist', 0)}, Low {pr.get('Low', 0)}) and {len(W):,} on Verification Required.",
        f"Discovery register: {len(R):,} different companies found by Clay, by independent web research and (since 1 Dec, as a cross-check) by Crunchbase. {n_new:,} of them are new and NOT yet researched; {n_fig:,} of those carry a lead figure at or above a standard threshold.",
        f"Sources opened by researchers and logged with their miss rate: {tot['n']:,}; companies read on them {tot['on']:,}; in no register at the time {tot['nf']:,} ({pct(tot['nf'], tot['on'])}).",
        f"Research tasks finished and logged: {len(TASKS):,}. Tasks waiting to run: {len(pend):,}.",
        "The research is NOT complete. Sources opened today still show many companies in no register (see Sources and Miss Rates), so more remain to be found; and most of what has been found is not yet researched.",
        CB_LINE, '',
        ('The tabs',),
        'Coverage Matrix: one row per sector and geographic market: qualified companies by ownership structure and by financial route, what is on Verification Required, what is found and not yet researched, which kinds of source fed the cell, the coverage achieved and the gap.',
        'Subsectors: the subsectors recorded for the qualified companies in each sector.',
        'Coverage by Route and Coverage by Ownership: the same counts for every financial qualification route and every ownership structure, with the discovery tasks dedicated to each.',
        'Miss Rate Summary: the same by kind of source.',
        'Sources and Miss Rates: every list, ranking, portfolio or registry a researcher opened, how many companies were on it and how many were in no register. A low miss rate on a new source is the sign of diminishing returns; a high one means the group is still open.',
        'Tasks Run: every task and its result in the researcher\'s own summary. Test Cases: the missing-company audits.',
        'Clay vs Web: what each discovery stream found and what became of it. A Clay or Crunchbase row is a lead only: its revenue or funding figure qualifies nothing until a page confirms it.',
        'Crunchbase Cross-Check: the validation run of 1 Dec 2026. For each Crunchbase search, how many of its companies the research already held, how many were known only from your older sheet, and how many were in no file (the miss rate).',
        'Subsidiaries and Parents: every subsidiary or joint venture on the list with its immediate and ultimate parent, whether the parent is listed, already on your master, or holds a Formula 1 deal.',
        'Blind Spots: the audit of every earlier instruction to researchers that narrowed or deferred a group of companies (the cause of the Atera miss), and its status.',
        'Limitations: sources that would not open, queues still open, and questions waiting for your decision.',
        'Register: one row per company found by any stream, with who found it, the lead figure, and what became of it (on the list, on your master, delivered earlier, listed, Formula 1 partner, left out with the reason, or not yet researched).', '',
        ('How to read the evidence',),
        'Verified figure: stated by the company, a regulator, a registry, filed accounts or its investor. Credible estimate: a named ranking or publication. Indicator: staff, sites, fleet, countries. Unverified: a database row or one weak source.',
        'Since 29 Nov 2026 an unverified figure counts for nothing: a company whose only figure is a Clay bracket or an unconfirmed funding total sits on Verification Required until a page confirms it.'], first=True)
    sheet(wb, 'Coverage Matrix', ['Sector', 'Geographic Market', 'Main Subsectors Among Qualified (count)', 'Qualified (Ranked)'] + ['Qualified: ' + o for o in OWNS] + ['Route A (standard threshold)', 'Route B (exceptional band)', 'Route C (indicators)',
          'Verification Required', 'Found, Not Yet Researched', 'Of Which With a Qualifying Lead Figure', 'Checked and Left Out (master, delivered, listed, F1 partner, other)', 'Discovery Sources Used (companies found)', 'Research Coverage Achieved', 'Outstanding Research Gap'],
          MX, [26, 24, 44, 10] + [11] * len(OWNS) + [10, 10, 10, 11, 11, 11, 13, 60, 44, 60], wrap=(3, 23, 24, 25), freeze='C2')
    SUBS = defaultdict(Counter)
    for d in Q: SUBS[d['sector']][B.clean(d.get('subsector')).lower()[:60] or '(not recorded)'] += 1
    sheet(wb, 'Subsectors', ['Sector', 'Subsector (as recorded by the research)', 'Qualified Companies'], [[s, k, v] for s in B.SECTORS for k, v in SUBS[s].most_common()], [30, 60, 12])
    RL = list(ROUTE_TASKS) + ['No figure yet', 'No route met yet (Verification Required)']
    sheet(wb, 'Coverage by Route', ['Financial Qualification Route', 'Discovery Tasks Dedicated to It', 'Qualified on Route A', 'Qualified on Route B', 'Qualified on Route C', 'Verification Required', 'Found, Not Yet Researched',
          'Of Which at a Standard Threshold (lead)', 'Of Which in an Exceptional Band (lead)', 'Note'],
          [[r, ROUTE_TASKS.get(r, 'every sweep that records names without a figure (member lists, portfolios)' if r == 'No figure yet' else ''), byroute[r]['qA'], byroute[r]['qB'], byroute[r]['qC'], byroute[r]['w'], byroute[r]['new'], byroute[r]['newstd'], byroute[r]['newexc'],
            {'EBITDA (USD 20M+)': 'Weakest route: lender schedules give loan sizes, not EBITDA. Task y03b looks for sources that state it.', 'No figure yet': 'Portfolio and member-list names: researched in order of independent signs of scale.',
             'Assets under management (USD 5B+)': 'Largely uncovered until 29 Nov (68% of the SEC roster was in no register). Many are institutional managers with low Formula 1 fit.',
             'Existing substantial sponsorship': 'A shirt or series deal is a lead; many are small local firms. Capacity still has to be shown.'}.get(r, '')] for r in RL], [44, 70, 11, 11, 11, 11, 12, 13, 13, 70], wrap=(2, 10))
    sheet(wb, 'Coverage by Ownership', ['Ownership Structure', 'Qualified (Ranked)', 'Verification Required', 'Found, Not Yet Researched (as the lead describes it)', 'Of Which With a Qualifying Lead Figure', 'Dedicated Discovery Tasks'],
          [[o, byown[o]['q'], byown[o]['w'], byown[o]['new'], byown[o]['newstd'],
            {'Venture-backed': 'v01-v16, v22 investor portfolios; y01a-c, y13 funding totals; y02 ARR; x09-x13, x15 audits; clay_j01-j03, j06, j07, j09', 'Private equity-backed': 'v02, v17-v20 buyout portfolios; y05, y05b buyouts; y03 lender schedules',
             'Family- or founder-owned, bootstrapped': 'y09 hidden champions and bootstrapped lists; y10 family business; y12c Nordic and Alpine owner-managed; national rankings (k, kk)',
             'State-owned or sovereign fund-backed': 'v21 state holdings; national rankings', 'Subsidiary of a listed group': 'y11a, y11b, y12a; clay_j08; u subsidiary research',
             'Subsidiary of a private group or joint venture': 'y11a, y11b; national rankings', 'Co-operative, mutual or partnership': 'y08b (World Cooperative Monitor); national rankings',
             'Ownership to verify': 'Leads whose owner nobody has looked up yet (most Clay rows and ranking names)'}.get(o, '')] for o in OWNS], [44, 12, 12, 16, 14, 100], wrap=(6,))
    SRC.sort(key=lambda r: (r[1], r[0]))
    sheet(wb, 'Miss Rate Summary', ['Kind of Source', 'Sources Opened (with usable counts)', 'Companies Read on Them', 'In No Register When Read (missed)', 'Miss Rate', 'Of the Missed, With a Qualifying Figure', 'Reading'],
          [[k, v['n'], v['on'], v['nf'], pct(v['nf'], v['on']), v['fg'], ('Diminishing returns: under 10% missed' if v['on'] and v['nf'] / v['on'] < 0.10 else 'Still open: more than a third missed' if v['on'] and v['nf'] / v['on'] > 0.33 else 'Partly covered')]
           for k, v in sorted(kind.items(), key=lambda kv: -kv[1]['on'])] + [['All sources', tot['n'], tot['on'], tot['nf'], pct(tot['nf'], tot['on']), tot['fg'], '']], [44, 14, 14, 14, 10, 16, 44])
    sheet(wb, 'Sources and Miss Rates', ['Research Task', 'Kind of Source', 'Source', 'Companies on It', 'Already Known', 'Listed, F1 Partner or on the Master', 'In No Register (missed)', 'Of Those With a Qualifying Figure', 'Miss Rate'], SRC, [30, 34, 90, 11, 11, 13, 12, 13, 9])
    sheet(wb, 'Tasks Run', ['Research Task', 'Kind of Source', "Result (the researcher's summary as logged)"], TASKS, [32, 34, 200], wrap=(3,))
    sheet(wb, 'Test Cases', ['Audit', 'Test Set', 'Company', 'Country', 'Ownership', 'Figure the Test Page Gave', 'Known When Tested?', 'Check Result When Tested', 'Where It Is Now', 'Test Page'], TC, [26, 8, 30, 16, 20, 60, 16, 22, 30, 50], wrap=(6,))
    T = X2.coverage(R, raw, Q3, W3, I3, X, leads, D)
    if CB:
        sheet(wb, 'Crunchbase Cross-Check', ['Crunchbase Search (1 Dec 2026)', 'Companies Crunchbase Lists', 'On Your Master, Delivered, F1 Partner or Listed', 'Eligible (the rest)', "Reached by the Research's Own Streams", 'Share of Eligible',
              'Of Which Researched (ranked, verification, watchlist or left out with a reason)', 'Of Which Found and Waiting for Research', 'Known Only From Your Older Sheet', 'Seen Only on a Lead Set Aside by the Access Rule', 'In No File (missed)', 'Miss Rate Among Eligible', 'Reading'],
              CB, [70, 12, 14, 11, 13, 10, 16, 13, 13, 14, 11, 11, 110], wrap=(1, 13))
    sheet(wb, 'Clay vs Web', ['Batch 3 Register', 'Clay', 'Crunchbase (cross-check, 1 Dec)', 'Independent Web Research', 'Found by More Than One', 'Total', 'Note'], [list(t) + [''] * (7 - len(t)) for t in T], [70, 12, 12, 14, 12, 12, 110], wrap=(1, 7))
    sheet(wb, 'Subsidiaries and Parents', ['Company', 'Sector', 'Headquarters Country', 'Ownership Structure', 'Immediate Parent', 'Ultimate Parent', 'Parent Listed or Private', 'Private Equity or Sovereign Owner', 'Parent Already on Your Master?',
          'Parent or Shareholder Holds an F1 Deal?', 'Own Marketing Function', 'Parent or State Backing (evidence)', 'On the List As', 'Priority', 'Priority Score'], SUB, [32, 26, 18, 24, 34, 34, 14, 26, 30, 30, 12, 50, 18, 11, 9], wrap=(12,))
    sheet(wb, 'Blind Spots', ['Part of the Audit', '#', 'Where the Instruction Was', 'Its Words', 'Group of Companies Left Uncovered', 'Covered Elsewhere?', 'Correction and Status'], BS, [34, 5, 30, 50, 60, 60, 70], wrap=(3, 4, 5, 6, 7))
    # rows set aside by the access audit: read from the quarantine files so the line stays true as they change
    def _n(fp): return sum(1 for l in open(fp, encoding='utf-8') if l.strip()) if os.path.exists(fp) else 0
    _q1 = _n(os.path.join(BD, 'scratch_k21c', 'QUARANTINED_disc_k21c_registries_nordics.jsonl')); _q2 = _n(os.path.join(BD, 'scratch_final', 'QUARANTINED_access_rows.jsonl'))
    _hp = os.path.join(BD, 'access_hold.json'); _h = len(json.load(open(_hp, encoding='utf-8'))) if os.path.exists(_hp) else 0
    ACCESS_LINE = (f"Set aside after an access audit on 29 Nov 2026: {_q1 + _q2:,} discovery and queue rows that researchers read from sites which refuse automated requests "
                   f"(three Nordic company directories, two Indian rating agencies, one trade ranking, two investor sites, one company site), and {_h:,} companies already researched from those leads. "
                   "They are in no count in this workbook and on no tab of the prospect workbook; you decide whether they are deleted. The Nordic countries below the rankings already used, "
                   "the Inc. 5000 and the tech.eu funding ranking are not covered for the same reason: their sites refuse automated requests.")
    LIM = [('What limits this research today',),
           f"Found and not yet researched: {n_new:,} companies, {n_fig:,} of them with a lead figure at or above a standard threshold. Until they are researched they are not on the list.",
           f"On Verification Required: {len(W):,} companies with no financial route confirmed on a page.",
           f"Tasks waiting to run: {len(pend):,} ({', '.join(pend[:12])}{' ...' if len(pend) > 12 else ''}).",
           CB_LINE + ' Clay: used for search only; its paid enrichment was not used. Apollo: not used.',
           ACCESS_LINE,
           'Company sites in mainland China, several Brazilian and Spanish company sites and a number of trade publications refuse automated reading; those companies were taken from registries, rankings and press instead, or sit on Verification Required.', '',
           ('Sources researchers could not open (from their summaries)',)] + blocked + ['',
           ('Questions waiting for your decision',),
           'Order of the rows: you asked for Tier 1 to Tier 5 on 29 Nov and the correction says "rank by outreach priority". The file is sorted by tier, then by priority score inside a tier.',
           'Whether companies traded over the counter (K-OTC, OTC Markets) count as non-public. Whether an F1 Academy deal counts as a Formula 1 partnership.',
           'Subsidiaries whose parent is on your master or holds a Formula 1 deal are kept and marked (see Subsidiaries and Parents). Say if they should come off.',
           'The 698 companies from the first research batch of 27 Nov are on the list. Say if only later research should be shown.']
    text(wb, 'Limitations', LIM)
    regrows.sort(key=lambda t: t[:2]); RC = ['Company', 'Website', 'Country', 'Sector', 'Found By (stream)', 'Kind of Source', 'Research Task(s) That Found It', 'Lead Figure (unconfirmed unless researched)', 'Route the Lead Points To', 'Status', 'Where It Is Now / Check Result', 'Source']
    per = 60000
    for i in range(0, len(regrows), per):
        sheet(wb, f'Register {i // per + 1}', RC, [t[2] for t in regrows[i:i + per]], [34, 24, 16, 26, 20, 34, 30, 50, 34, 40, 50, 60])
    wb.save(path)
    print(path, round(os.path.getsize(path) / 1e6, 1), 'MB | qualified', len(Q), '| verification', len(W), '| register', len(R), '| not yet researched', n_new, '| with a standard lead figure', n_fig)
    print('matrix rows', len(MX), '| sources', len(SRC), '| miss', tot['nf'], 'of', tot['on'], '| tasks', len(TASKS), '| test cases', len(TC), dict(tcs), '| subsidiaries', len(SUB), '| blind-spot rows', len(BS), '| blocked lines', len(blocked))
    print('stages', dict(stages.most_common(12)))
if __name__ == '__main__': main(sys.argv[1])
