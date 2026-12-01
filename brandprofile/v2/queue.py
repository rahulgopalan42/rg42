"""Usage: queue.py <batch> <rows per file> <max files> [start number]
Builds the research queue from the discovery register: names found by any stream that are new and that nobody has researched,
largest first, and writes them as input files v2/batches/<batch>/in_qNN.jsonl. Names already queued (in any in_q*.jsonl) are skipped."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import build as B, batch2 as X2
from register import norm
_A = sys.argv[1:]; ARGS = [a for i, a in enumerate(_A) if not a.startswith('--') and not (i and _A[i - 1] == '--min-like')]      # flags (--tier0, --gap-regions) may sit anywhere
batch = ARGS[0]; per = int(ARGS[1]); maxf = int(ARGS[2]); start = int(ARGS[3]) if len(ARGS) > 3 else None
PFX = ARGS[4] if len(ARGS) > 4 else 'q'          # 'f' for follow-up files of names discovered during the batch (in_fNN.jsonl, key fNN_queue)
TIER0 = '--tier0' in sys.argv                            # only names that already carry a figure at or above a threshold
TIER1 = '--tier1' in sys.argv                            # those, then names in an exceptional band or with a source but no standard figure (29 Nov: Route B names were never queued)
GAP = '--gap-regions' in sys.argv                        # only companies based in the regions the user named as under-covered (third instruction, 28 Nov)
_G = ['japan', 'south korea', 'korea', 'india', 'indonesia', 'thailand', 'malaysia', 'vietnam', 'philippines', 'singapore', 'taiwan', 'hong kong', 'pakistan', 'bangladesh', 'sri lanka', 'nepal', 'cambodia', 'myanmar',
      'saudi arabia', 'united arab emirates', 'uae', 'qatar', 'kuwait', 'bahrain', 'oman', 'jordan', 'lebanon', 'iraq', 'israel', 'egypt', 'turkey', 'türkiye', 'turkiye', 'morocco', 'algeria', 'tunisia', 'libya',
      'nigeria', 'ghana', 'kenya', 'ethiopia', 'tanzania', 'uganda', 'south africa', 'angola', 'mozambique', 'zambia', 'zimbabwe', 'botswana', 'namibia', 'senegal', 'ivory coast', "côte d'ivoire", "cote d'ivoire",
      'cameroon', 'dr congo', 'mauritius', 'rwanda', 'brazil', 'mexico', 'argentina', 'chile', 'colombia', 'peru', 'uruguay', 'paraguay', 'bolivia', 'ecuador', 'venezuela', 'panama', 'costa rica', 'guatemala',
      'honduras', 'el salvador', 'nicaragua', 'dominican republic', 'puerto rico', 'jamaica', 'trinidad and tobago', 'kazakhstan', 'uzbekistan', 'azerbaijan', 'georgia', 'armenia']
def in_gap(country):                                    # mainland China is left out here: its company sites refuse requests from this environment (see the k17 and k10 notes)
    c = B.clean(country).lower().split(',')[-1].strip()
    return c in _G
D = B.load(batch); Q, W, I, tab = B.classify(D['recs']); X = B.classify.discovered
R, raw = X2.register(D, Q, W, I, X, batch)
bd = os.path.join(H, 'batches', batch); queued = set()
for p in glob.glob(os.path.join(bd, 'in_[qfgeh]*.jsonl')):
    for d in B.read_jsonl(p): queued.add(norm(d['name']))
disc = {}; seen_in = {}
for d in D['disc']:
    k0 = norm(B.clean(d['name'])); disc.setdefault(k0, d); seen_in.setdefault(k0, set()).add(d.get('_cluster'))
SELECT = re.compile(r'^(y04|y09|y02|y08|y12|y13|x1[3-9]|y03|y05)')      # sweeps of selective lists: growth rankings, hidden champions, ARR lists, scale rankings, buyouts, test cases
def likelihood(k, d, c):
    """order for names that carry no qualifying figure yet (CHECKPOINT step 7): the more independent signs of scale, the earlier.
    Found by several sweeps, named with two or more investors, buyout-owned, on a selective list, in an exceptional band,
    state- or group-owned, large staff. It orders the queue only; it is never evidence."""
    s = 0; n = len(seen_in.get(k, ()))
    s += 4 if n >= 3 else 3 if n == 2 else 0
    inv = [x for x in re.split(r'[;,/]| and ', B.clean(d.get('investors'))) if x.strip()]
    s += 3 if len(inv) >= 2 else 0
    own = B.clean(d.get('ownership_hint')).lower(); rh = B.clean(d.get('route_hint')).lower()
    s += 3 if 'private equity' in own else 2 if 'state' in own else 1 if 'subsidiary' in own or 'family' in own else 0
    s += 3 if rh.startswith('b ') else 2 if rh.startswith('c ') else 1 if rh.startswith('a ') else 0
    s += 2 if SELECT.match(B.clean(d.get('_cluster'))) else 0
    try: e = float(c.get('employee_count') or 0)
    except Exception: e = 0
    s += 3 if e >= 5000 else 2 if e >= 1000 else 0
    return s
THR = {'revenue': 150, 'equity_funding': 100, 'valuation': 1000, 'aum': 5000, 'ebitda': 20, 'arr': 50, 'transaction_value': 1000, 'acquisition_value': 1000}
FUND = {'$50M - $100M': 50, '$100M - $250M': 100, '$250M+': 250}     # Clay's funding range on a result row (a lead: the researcher confirms it)
RAISED = re.compile(r'(?i)(?:raised|raising|funding|funded|backed by|investment of|secured)[^.;]{0,60}?(?:USD|US\$|\$|EUR|€|£)\s?(\d{1,4}(?:[.,]\d+)?)\s?(million|billion|bn|m|b)\b')
RAISED2 = re.compile(r'(?i)(?:USD|US\$|\$|EUR|€|£)\s?(\d{1,4}(?:[.,]\d+)?)\s?(million|billion|bn|m|b)\b\s+(?:raised|in (?:total |venture |equity )?funding|of (?:venture |equity )?funding|in venture capital)')
def raised(desc):
    """USD millions a Clay description says the company raised (the largest figure next to a funding word), or None; 50 and up only"""
    best = None
    for m in list(RAISED.finditer(desc or '')) + list(RAISED2.finditer(desc or '')):
        try: v = float(m.group(1).replace(',', '.'))
        except Exception: continue
        v = v * 1000 if m.group(2).lower() in ('billion', 'bn', 'b') else v
        if 50 <= v <= 20000 and (best is None or v > best): best = v
    return best
rows = []
for k, r in R.items():
    if r['stage'] != 'New: not yet researched' or norm(r['name']) in queued: continue
    if GAP and not in_gap(r['country']): continue
    d = disc.get(k) or disc.get(norm(r['name'])) or {}; c = r.get('clay') or {}
    try: usd = float(d.get('usd_m')) if d.get('usd_m') not in (None, '') else None
    except Exception: usd = None
    metric = B.clean(d.get('metric')).lower() or ('revenue' if c else '')
    lo = X2.REV.get(B.clean(c.get('annual_revenue')))
    size = (usd / THR.get(metric, 150) if usd else 0) or ((lo or 0) / 150 * 0.8)        # how far above the threshold; a Clay bracket counts a little less than a stated figure
    fl = FUND.get(B.clean(c.get('funding_range')))
    said = raised(B.clean(c.get('desc')))                                                   # the company's own description states what it raised ("backed by $380M in funding"): a lead, like the range
    if said and (not fl or said > fl): fl = said
    if fl: size = max(size, fl / 100 if fl >= 100 else 0.99)                              # USD 100M+ of funding in Clay counts as a standard figure; 50-100M as the exceptional band
    if metric in ('sponsorship', 'parent_backing') and B.clean(d.get('figure')): size = max(size, 1)
    cbr = r.get('crunchbase') or {}                                                          # a Crunchbase cross-check row (1 Dec 2026): a lead like a Clay row; its figure is a database row the researcher confirms on a page
    try: cbf = float(cbr.get('funding_total_usd') or 0) / 1e6
    except Exception: cbf = 0
    if cbf >= 100: size = max(size, cbf / 100)                                               # cumulative equity of USD 100M+ in Crunchbase: a standard figure to confirm; 50-100M: the exceptional band
    elif cbf >= 50: size = max(size, 0.99)
    if cbf and not metric: metric = 'equity_funding'
    cbonly = r['cluster'].startswith('cb_')                                                  # no other stream had the name
    has_src = bool(B.clean(d.get('source'))) or bool(c) or (bool(cbr) and not B.clean(cbr.get('cb_guess')))   # a row on Crunchbase's revenue estimate alone is a sourced lead, never a standard figure; a row guessed to be a unit or an institution (tools/cblead.py) waits at the back
    if usd is not None and metric in THR and usd < THR[metric] * 0.5 and not lo: continue # clearly below every band
    rows.append((0 if size >= 1 else 1 if has_src else 2, -size, -likelihood(k, d, c), r['name'].lower(),
                 ('cb_older' if cbr.get('where') == 'older sheet' else 'cb_new') if cbonly else re.sub(r'\d+', '', r['cluster'].split('_')[0]) + r['cluster'] if not r['cluster'].startswith('clay') else 'clay',
                 {'name': r['name'], 'website': r['site'], 'hq_country': r['country'], 'sector': r['sector'], 'subsector': B.clean(d.get('subsector')) or B.clean(c.get('industry')),
                  'figure': B.clean(d.get('figure')) or r['figure'], 'metric': metric, 'usd_m': usd if usd else lo or (cbf or None), 'source': B.clean(d.get('source')) or B.clean(c.get('linkedin')) or (B.clean(cbr.get('url')) if cbonly else '') or 'Clay company search',
                  'via': r['via'], 'employee_count': c.get('employee_count'), 'clay_revenue': B.clean(c.get('annual_revenue')), 'clay_funding_range': B.clean(c.get('funding_range')), 'desc': B.clean(c.get('desc'))[:300],
                  'figure_date': B.clean(d.get('figure_date')), 'evidence': B.clean(d.get('evidence')), 'ownership_hint': B.clean(d.get('ownership_hint')), 'parent': B.clean(d.get('parent')), 'investors': B.clean(d.get('investors')), 'found_by': r['cluster']}))
rows.sort(key=lambda t: t[:4])
if TIER0: rows = [t for t in rows if t[0] == 0]
if TIER1: rows = [t for t in rows if t[0] <= 1]
if '--min-like' in sys.argv:                                 # tier 1 and 2 names only above this likelihood (tier 0 always stays)
    ML = int(sys.argv[sys.argv.index('--min-like') + 1]); rows = [t for t in rows if t[0] == 0 or -t[2] >= ML]
from collections import Counter
print('likelihood of the names without a qualifying figure:', sorted(Counter(-t[2] for t in rows if t[0] > 0).items()))
print('queue size', len(rows), '| with a figure at or above a threshold', sum(1 for t in rows if t[0] == 0), '| already queued', len(queued))
# round-robin across the discovery streams, so every sector and source moves forward together and the big country rankings do not crowd out the rest
from collections import defaultdict, deque
G = defaultdict(deque)
for t in rows: G[t[4]].append(t)
print('by stream:', {k: len(v) for k, v in sorted(G.items())})
W8 = {'clay': 3, 'cc01_europe': 2, 'cc02_world': 2, 'cb_new': 3}          # larger streams get more turns per round
rows = []
while any(G.values()):
    for k in sorted(G):
        for _ in range(W8.get(k, 1)):
            if G[k]: rows.append(G[k].popleft())
if start is None: sys.exit(0)
n = 0
for i in range(maxf):
    part = [t[5] for t in rows[i * per:(i + 1) * per]]
    if not part: break
    p = os.path.join(bd, f'in_{PFX}{start + i:02d}.jsonl')
    with open(p, 'w', encoding='utf-8') as f:
        for d in part: f.write(json.dumps(d, ensure_ascii=False) + '\n')
    n += len(part); print(os.path.basename(p), len(part), part[0]['name'], '...', part[-1]['name'])
print('written', n, '| left in the queue', len(rows) - n)
