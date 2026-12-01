# Apollo REST contact search + enrichment for 'luxury real estate - V1' (1 Dec 2026). Copied from nr_contacts.py.
# NOTE: /mixed_companies/search (company-name fallback) costs about 1 credit per call; /mixed_people/api_search is free.
# The API key is NOT stored here: the session proxy adds it to requests for api.apollo.io (header X-Api-Key).
# Usage (run from the scratchpad):
#   python3.13 -I lre_contacts.py search                      free: searches every brand that has a research row and no search yet
#   python3.13 -I lre_contacts.py enrich --max N [--min S]     spends up to N credits, best chance score first (only brands with score >= S)
#   python3.13 -I lre_contacts.py final                        writes lre/contacts/final.json (saved + enriched people per brand)
#   python3.13 -I lre_contacts.py status
# HARD RULES: work emails only. No phone reveals, no personal emails, no waterfall. Never enrich the same id twice. Up to 5 people per brand.
import json, os, re, sys, time, glob, urllib.request, urllib.error, collections, unicodedata
BASE = 'https://api.apollo.io/api/v1'
D = 'lre/contacts'; os.makedirs(D, exist_ok=True)
SF, EF, LF = f'{D}/search.json', f'{D}/enriched.json', f'{D}/log.json'
load = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
def save(f, o):
    json.dump(o, open(f + '.tmp', 'w'), indent=0, ensure_ascii=False); os.replace(f + '.tmp', f)
norm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())
def plain(x): return ''.join(c for c in unicodedata.normalize('NFKD', x or '') if not unicodedata.combining(c)).lower()
calls = collections.Counter()
ENR = {}

def call(path, body, tries=5):
    for a in range(tries):
        req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), method='POST',
                                     headers={'Content-Type': 'application/json', 'Cache-Control': 'no-cache', 'X-Api-Key': 'injected-by-proxy'})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                calls[path] += 1
                left = r.headers.get('X-Minute-Requests-Left')
                if left and int(left) < 8: time.sleep(20)
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code == 429: time.sleep(65); continue
            if e.code >= 500: time.sleep([5, 15, 45, 90, 120][a]); continue
            print(f'HTTP {e.code} on {path}: {msg}'); return {'_error': e.code, '_msg': msg}
        except Exception as ex:
            print('network error', path, str(ex)[:120]); time.sleep(10)
    return {'_error': 0, '_msg': 'no response'}

# ---------- brands ----------
def brands():
    items = json.load(open('lre/items.json')); prior = json.load(open('lre/prior.json'))
    rows = {}
    for f in sorted(glob.glob('lre/rows/lre_*_rows.json')):
        try:
            for r in json.load(open(f)):
                if r.get('user_name'): rows[r['user_name'].strip()] = r
        except Exception as e: print('bad rows file', f, e)
    out = []
    for it in items:
        r = rows.get(it['user_name'])
        if not r: continue
        fl = [str(x) for x in r.get('flags', [])]
        if any(x.startswith('DECLINED') for x in fl): continue
        dom = re.sub(r'^https?://', '', str(r.get('domain') or '').strip().lower()).split('/')[0].split(' ')[0].replace('www.', '')
        saved = prior.get(f"{it['src_tab']}|{it['src_row']}", {}).get('saved', [])
        txt = plain(' '.join(str(x) for x in fl) + ' ' + str(r.get('legal_name') or '') + ' ' + ' '.join(str(x) for x in (r.get('sources') or [])[:0]))
        out.append({'user_name': it['user_name'], 'extra': load(f'{D}/extra_domains.json', {}).get(it['user_name'], []), 'brand': r.get('brand') or it['brand'], 'domain': dom, 'score': float((r.get('priority') or {}).get('score') or 0),
                    'saved': saved, 'hq': r.get('hq') or '', 'text': txt})
    return out

# ---------- title scoring ----------
REGION = re.compile(r'\b(emea|apac|asia|asean|europe|european|americas|america|american|latam|latin|nordic|nordics|benelux|dach|mena|africa|african|middle east|gcc|anz|oceania|pacific|iberia|cee|cis|sea|baltic|baltics|balkans|scandinavia|caribbean|'
                    r'uk|usa|us|canada|mexico|brazil|brasil|argentina|chile|colombia|peru|ecuador|uruguay|venezuela|guatemala|panama|puerto rico|india|china|japan|korea|taiwan|hong kong|singapore|malaysia|indonesia|thailand|vietnam|'
                    r'philippines|cambodia|myanmar|pakistan|bangladesh|sri lanka|australia|new zealand|germany|france|italy|spain|portugal|netherlands|belgium|switzerland|austria|poland|sweden|norway|denmark|finland|ireland|turkey|turkiye|israel|uae|emirates|dubai|'
                    r'saudi|qatar|kuwait|bahrain|oman|jordan|egypt|morocco|south africa|nigeria|kenya|ghana|russia|ukraine|greece|czech|hungary|romania|regional|region|country|zone|north|south|east|west|central|northern|southern|eastern|western|international|internacional)\b')
GLOBAL = re.compile(r'\b(global|worldwide)\b|^ ?group |\bgroup (head|chief|cmo|ceo|marketing|brand|communications|director|vp|vice)\b')
JUNIOR = ('assistant', 'intern ', 'internship', 'trainee', 'student', 'coordinator', 'specialist', 'analyst', 'associate', 'apprentice', 'graduate', 'junior', 'secretary', 'receptionist', 'volunteer',
          'to the ceo', 'to ceo', 'ceo office', 'office of the', 'retired', 'former', 'ex-', 'freelance', 'consultant', 'self-employed', 'self employed', 'owner', 'franchise', 'dealer', 'distributor',
          'agent', 'broker', 'board member', 'non-executive', 'non executive', 'independent director', 'advisor', 'adviser')
OFFTOPIC = ('counsel', 'legal', 'lawyer', 'attorney', 'investor relations', 'human resources', ' hr ', 'people ', 'talent', 'recruit', 'financ', ' cfo', 'treasur', 'accountant', 'accounting', 'controller', 'audit', ' tax',
            'engineer', 'technology', 'technical', 'information', ' cio', ' cto', ' ciso', 'security', ' data', 'software', 'developer', 'architect', 'supply chain', 'procurement', 'purchasing', 'logistics', 'quality',
            'safety', 'research', 'scientist', 'scientific', 'medical', 'clinical', 'regulatory', 'pharmacovigilance', 'product manager', 'project manager', 'program manager', 'account manager', 'account executive',
            'sales representative', 'sales rep', 'business development manager', 'administrat', 'manufacturing', 'plant ', 'production', 'maintenance', 'facility', 'facilities', 'warehouse', 'underwrit', 'claims',
            'actuar', 'risk ', 'compliance', 'sustainab', 'esg', 'learning', 'training', 'payroll', 'real estate', 'customer service', 'customer support', 'customer success', 'store manager', 'teacher', 'professor',
            'driver', 'pilot', 'nurse', 'physician', 'doctor', 'pharmacist', 'chef', 'designer', 'photograph', 'editor', 'writer', 'journalist', 'producer', 'internal comm', 'employee comm', 'employer brand')
ROLEWORDS = set(('head of director vp svp evp avp vice president senior sr executive exec global worldwide group corporate and marketing brand brands branding communications communication comms officer chief managing '
                 'ceo coo cmo cco cro chairman chair chairwoman chairperson sponsorship sponsorships partnerships partnership public relations pr advertising media growth strategy strategic creative reputation affairs external '
                 'customer commercial revenue operating the for at in to a on general manager integrated lead leader co deputy joint division '
                 'amministratore delegato consejero directeur diretor presidente direttore directora responsabile leiter marketingleiter geschaftsfuhrer de del della di du e et y und').split())
MINUS = ('intelligence', 'insight', 'enablement', 'excellence', 'analytics', 'operations', 'digital', 'product marketing', 'trade', 'channel', 'field', 'performance', 'content', 'crm', 'automation', 'event',
         'sales', 'social', 'ecommerce', 'e-commerce', 'lifecycle', 'loyalty', 'technology', 'planning')
LEGAL = set('inc plc ltd limited corp corporation company co sa ag se nv ab spa holdings holding hd the'.split())

def score(title, brand=''):
    """returns (score, kind, regional, fam). kind: dm (decision maker), mk (marketing), cm (commercial). fam: spons, cmo, comms, mkt, brand, part, adv, dm, cm"""
    raw = plain(title).replace('u.s.', 'us').replace('u.k.', 'uk'); t = ' ' + re.sub(r'\s+', ' ', raw) + ' '
    if not raw.strip(): return 0, '', False, ''
    nb = norm(plain(brand))
    if (' at ' in t or '@' in t) and nb[:5] not in norm(t): return 0, '', False, ''
    spons = 'sponsor' in t; mkish = spons or 'marketing' in t or 'brand' in t
    if any(k in t for k in JUNIOR): return 0, '', False, ''
    if any(k in t for k in ('account director', 'account executive', 'account manager', 'onboarding', 'talent acquisition', 'employer brand', 'recruit', 'seasoned')): return 0, '', False, ''
    if any(k in t for k in OFFTOPIC) and not mkish: return 0, '', False, ''
    isceo = 'chief executive' in t or re.search(r'\bceo\b', t) is not None or any(k in t for k in ('amministratore delegato', 'consejero delegado', 'directeur general', 'director general', 'geschaftsfuhrer', 'diretor presidente', 'diretor-presidente'))
    if 'founder' in t and not (isceo or 'president' in t or 'chair' in t): return 0, '', False, ''
    chief = 'chief ' in t or re.search(r'\bc[mcrbgd]o\b', t) is not None
    vp = any(k in t for k in ('vice president', ' vp', 'svp', 'evp', 'avp', 'head ', 'head,', ' lead ', 'vice-president'))
    gm = 'general manager' in t
    director = 'director' in t or 'direttore' in t or 'directeur' in t or 'directora' in t or 'diretor' in t or 'leiter' in t or 'responsabile' in t or (gm and any(k in t for k in ('marketing', 'brand', 'communication', 'sponsor', 'public relations', 'corporate affairs', 'advertising'))); mgr = 'manager' in t
    s, kind, fam = 0, '', ''
    if spons: s, kind, fam = (104 if (chief or vp or director) else 90 if mgr else 0), 'mk', 'spons'
    elif 'chief marketing' in t or re.search(r'\bcmo\b', t) or 'chief brand' in t: s, kind, fam = 100, 'mk', 'cmo'
    elif 'chief communication' in t or 'chief corporate affairs' in t: s, kind, fam = 88, 'mk', 'comms'
    elif any(k in t for k in ('chief commercial', 'chief revenue', 'chief growth', 'chief customer', 'chief sales')) or re.search(r'\b(cco|cro)\b', t): s, kind, fam = 85, 'cm', 'cm'
    elif isceo: s, kind, fam = 86, 'dm', 'dm'
    elif (re.search(r'\bpresident\b', t) and not vp) or 'managing director' in t or 'chief operating' in t or re.search(r'\bcoo\b', t) or 'chairman' in t or 'chief strategy' in t:
        s, kind, fam = 76, 'dm', 'dm'
    elif 'marketing' in t: s, kind, fam = (95 if vp else 82 if director else 45), 'mk', 'mkt'
    elif 'brand' in t: s, kind, fam = (93 if vp else 80 if director else 40), 'mk', 'brand'
    elif any(k in t for k in ('communications', 'communication', 'corporate affairs', 'public relations', 'external affairs', 'public affairs')): s, kind, fam = (86 if vp else 74 if director else 35), 'mk', 'comms'
    elif any(k in t for k in ('partnership', 'alliances')): s, kind, fam = (84 if vp else 72 if director else 30), 'mk', 'part'
    elif any(k in t for k in ('advertising', 'media', 'demand generation', 'growth')): s, kind, fam = (84 if vp else 74 if director else 30), 'mk', 'adv'
    elif 'commercial' in t and (vp or director): s, kind, fam = 70, 'cm', 'cm'
    if not s: return 0, '', False, ''
    words = [w for w in re.split(r'[^a-z0-9]+', raw) if w]
    bt = set(w for w in re.split(r'[^a-z0-9]+', plain(brand)) if w)
    resid = [w for w in words if w not in ROLEWORDS and w not in bt and w not in LEGAL and not (nb and len(w) >= 4 and w in nb) and len(w) > 1]
    rm = REGION.search(t); g = GLOBAL.search(t)
    regional = bool(rm) and not (g and g.start() < rm.start() and not resid)
    if kind == 'dm':
        if regional: s = 58
        elif resid: s = 64
    else:
        if any(k in t for k in MINUS) and fam != 'spons': s -= 10
        if regional: s = min(s, 60)
        elif resid: s -= 8
        if g and not regional: s = min(107, s + 3)
    return s, kind, regional, fam

EXEC_TITLES = ["chief executive officer", "ceo", "amministratore delegato", "consejero delegado", "directeur general", "director general", "geschaftsfuhrer", "president", "managing director", "chief operating officer", "chief marketing officer", "chief commercial officer", "chief revenue officer",
               "chief brand officer", "chief communications officer", "chief growth officer", "chief customer officer", "chairman"]
MKT_TITLES = ["marketing", "direttore marketing", "directeur marketing", "director de marketing", "responsabile marketing", "marketingleiter", "brand", "communications", "sponsorship", "sponsorships", "partnerships", "advertising", "corporate affairs", "public relations"]
STATUS = ['verified', 'likely to engage']

GEN = set('group company corporation holdings holding international global industries industrier inc plc ltd limited corp co sa ag se nv ab spa the oyj asa as bv gmbh kk tbk bhd pte llc lp sab cv de publ'.split())
EXTRA_OK = GEN | set('sales foods food americas europe brasil usa uk us north america asia pacific india china japan mexico canada australia germany france italy spain brands corporate hq headquarters worldwide'.split())
def toks(s): return [w for w in re.split(r'[^a-z0-9]+', plain(re.sub(r'\(.*?\)', '', s or '')).replace('.', '')) if w and w not in GEN]

def find_orgs(b):
    """Apollo company records that are this brand or a plainly named unit of it (name + country/region word). Returns up to 4 (id, domain, name)."""
    names = []
    for n in (b['brand'], re.sub(r'\(.*?\)', '', b['brand']).strip(), ' '.join(toks(b['brand'])), ' '.join(toks(b['user_name']))):
        if n and n.lower() not in [x.lower() for x in names]: names.append(n)
    bt = toks(b['brand']); lb = label(b['domain']); found = {}
    if not bt: return []
    for n in names[:3]:
        r = call('/mixed_companies/search', {'q_organization_name': n, 'per_page': 10, 'page': 1})
        for o in ((r or {}).get('organizations') or []) + ((r or {}).get('accounts') or []):
            oid = o.get('id') or o.get('organization_id'); ot = toks(o.get('name'))
            if not oid or not ot or oid in found: continue
            exact = ot == bt
            dom = bool(lb) and label(o.get('primary_domain') or '') == lb
            sub = len(ot) > len(bt) and ot[:len(bt)] == bt and all(w in EXTRA_OK or REGION.fullmatch(w) for w in ot[len(bt):])
            if exact or dom or sub: found[oid] = ((0 if o.get('primary_domain') else 1) if (exact or dom) else 2, o.get('primary_domain'), o.get('name'))
    ranked = sorted(found.items(), key=lambda kv: kv[1][0])[:6]
    return [(k, v[1], v[2]) for k, v in ranked]

def search_brand(b):
    pool = {}; note = ''
    def run(base, extra):
        for page in (1, 2):
            r = call('/mixed_people/api_search', {**base, **extra, 'contact_email_status': STATUS, 'page': page})
            for p in (r or {}).get('people') or []:
                if p.get('id') and p.get('has_email') is not False: pool.setdefault(p['id'], p)
            if ((r or {}).get('total_entries') or 0) <= 100 * page: break
    def sweep(base):
        run(base, {'person_titles': EXEC_TITLES, 'person_seniorities': ['c_suite', 'owner', 'founder', 'partner'], 'per_page': 100})
        run(base, {'person_titles': MKT_TITLES, 'person_seniorities': ['c_suite', 'vp', 'head', 'director'], 'per_page': 100})
        if len(pool) < 6: run(base, {'person_titles': MKT_TITLES + ['commercial', 'general manager'], 'person_seniorities': ['vp', 'head', 'director', 'manager'], 'per_page': 100})
    if b['domain']: sweep({'q_organization_domains_list': [b['domain']]})
    for d in b.get('extra') or []: sweep({'q_organization_domains_list': [d]})          # the brand's other own domains, checked by hand
    if sum(1 for p in pool.values() if score(p.get('title'), b['brand'])[0] >= 70) < 5:
        orgs = find_orgs(b)
        if orgs:
            before = set(pool); sweep({'organization_ids': [o[0] for o in orgs]})
            for k in pool:
                if k not in before: pool[k]['_fb'] = True
            if len(pool) > len(before): note = 'also searched by company name: ' + '; '.join(f'{o[2]} ({o[1]})' for o in orgs)
    ppl = [{'id': p['id'], 'first_name': p.get('first_name'), 'last': p.get('last_name_obfuscated') or p.get('last_name'), 'title': p.get('title'), 'org': (p.get('organization') or {}).get('name'), 'fb': bool(p.get('_fb'))} for p in pool.values()]
    return {'domain': b['domain'], 'pool': ppl[:400], 'note': note, 'at': time.strftime('%Y-%m-%d %H:%M')}

def cands_of(b, srch):
    out = []; blk = load(f'{D}/block.json', {}).get(b['user_name'], [])
    for p in srch.get('pool') or []:
        if blk and (('*fb' in blk and p.get('fb')) or any(f != '*fb' and f in (p.get('org') or '').lower() for f in blk)): continue   # manual audit block list
        sc, kind, reg, fam = score(p.get('title'), b['brand'])
        if sc <= 0: continue
        if p.get('fb') and toks(p.get('org')) != toks(b['brand']) and not GLOBAL.search(' ' + plain(p.get('title')) + ' '): sc = min(sc, 62)   # found under a subsidiary record
        if fam == 'dm' and named_in(b.get('text') or '', p): sc += 10                                                    # the research names this person (e.g. as CEO)
        out.append({**p, 'score': sc, 'kind': kind, 'regional': reg, 'fam': fam})
    out.sort(key=lambda c: -c['score'])
    return out

def named_in(text, p):
    fn = plain(p.get('first_name') or '').strip(); ln = plain(p.get('last') or '').strip()
    if len(fn) < 2 or not ln or not text: return False
    if '*' in ln:
        m = re.match(r'^([a-z]+)\*+([a-z]*)$', ln)
        if not m: return False
        pat = r'\b' + re.escape(fn) + r'\b(?: [a-z]\.?)? ' + re.escape(m.group(1)) + r"[a-z'\-]*" + re.escape(m.group(2)) + r'\b'
    else:
        pat = r'\b' + re.escape(fn) + r'\b(?: [a-z]\.?)? ' + re.escape(ln) + r'\b'
    return re.search(pat, text) is not None

def label(dom):
    parts = [x for x in (dom or '').lower().split('.') if x]
    if len(parts) >= 3 and parts[-2] in ('co', 'com', 'net', 'org', 'ac', 'gov') and len(parts[-1]) == 2: return parts[-3]
    return parts[-2] if len(parts) >= 2 else (parts[0] if parts else '')

def keep_saved(b):
    out = []; blk = [f for f in load(f'{D}/block.json', {}).get(b['user_name'], []) if f.startswith('@')]
    for p in b['saved']:
        em = (p.get('email') or '').lower()
        if '@' not in em: continue
        if any(em.endswith(f) for f in blk): continue   # manual audit: saved contact belongs to another company
        tt = ' ' + plain(p.get('title') or '') + ' '
        if re.search(r'specialist|coordinator|analyst|assistant manager|associate (brand |marketing )?manager|intern\b|trainee|consultant|public inbox|investor relations', tt) and not re.search(r'director|vice president|\bvp\b|head of|chief', tt): continue   # junior or generic saved contact
        s, kind, reg, fam = score(p.get('title'), b['brand'])
        if s <= 0: continue                                   # empty, junior or off-topic title
        l1, l2 = label(em.split('@')[1]), label(b['domain'])
        ok = (not b['domain']) or l1 == l2 or (len(l2) >= 4 and (l2 in l1 or l1 in l2)) or norm(b['brand'])[:6] in norm(em.split('@')[1])
        if not ok: continue
        out.append({'name': p.get('name'), 'title': p.get('title'), 'email': p['email'], 'score': s, 'kind': kind or 'mk', 'fam': fam or 'mkt', 'saved': True})
    out.sort(key=lambda x: -x['score'])
    return out[:5]

FILL = False
CAPS = {'dm': 1, 'cm': 1, 'spons': 2, 'cmo': 2, 'comms': 2, 'mkt': 3, 'brand': 2, 'part': 1, 'adv': 1}
def choose(b, srch, enriched_ids):
    """candidate ids to enrich now for this brand, given what is already kept or enriched"""
    kept = [k for k in keep_saved(b) if k['score'] >= 66]          # weak saved contacts (e.g. plain 'Marketing Manager') do not stop us finding senior people
    have = kept + [e for e in ENR.values() if e.get('user_name') == b['user_name'] and e.get('keep')]
    need = (3 if FILL else 5) - len(have)          # gap-fill mode: bring thin brands up to 3
    if need <= 0: return []
    cnt = collections.Counter(x.get('fam') or x.get('kind') for x in have)
    titles = collections.Counter(norm(x.get('title'))[:28] for x in have)
    cands = [c for c in cands_of(b, srch) if c['id'] not in enriched_ids]
    picks = []
    def take(c): picks.append(c); titles[norm(c['title'])[:28]] += 1; cnt[c['fam']] += 1
    if not cnt['dm']:
        d = [c for c in cands if c['fam'] == 'dm' and c['score'] >= 68]
        if d: take(d[0])
    caps = dict(CAPS, dm=2) if FILL else CAPS
    for floor in ((70, 56, 40) if FILL else (70, 56)):
        for c in cands:
            if len(picks) >= need: break
            if c in picks or c['score'] < floor: continue
            if floor < 56 and (c.get('regional') or c.get('fb') or c['fam'] not in ('mkt', 'brand', 'comms', 'spons', 'cmo', 'dm')): continue   # gap fill: the brand's own marketing people, no regional or name-search records
            if titles[norm(c['title'])[:28]] >= 2 or cnt[c['fam']] >= caps.get(c['fam'], 1): continue
            take(c)
        if not FILL and len(picks) >= max(2, need - 1): break
    return picks[:need]

def valid(m, b):
    """returns (ok, reason, record)"""
    em = (m.get('email') or '').lower(); org = m.get('organization') or {}
    rec = {'name': m.get('name'), 'title': re.sub(r'\s*[–—]\s*', ', ', (m.get('title') or '').strip()), 'email': m.get('email'), 'email_status': m.get('email_status'),
           'org': org.get('name'), 'org_domain': org.get('primary_domain'), 'linkedin': m.get('linkedin_url'),
           'location': ', '.join(x for x in (m.get('city'), m.get('country')) if x), 'headline': (m.get('headline') or '')[:120]}
    if not em or '@' not in em or 'email_not_unlocked' in em: return False, 'no email returned', rec
    if (m.get('email_status') or '').lower() not in ('verified', 'likely to engage', 'likely_to_engage'): return False, f"email status {m.get('email_status')}", rec
    lb, lo, le = label(b['domain']), label(org.get('primary_domain') or ''), label(em.split('@')[1])
    nb, no = norm(plain(b['brand'])), norm(plain(org.get('name')))
    ta, tb = toks(b['brand']), toks(org.get('name'))
    org_ok = (lb and lo == lb) or (nb and no and nb == no) or bool(ta and tb and (ta == tb[:len(ta)] or tb == ta[:len(tb)])) or (len(lb) >= 4 and lo and (lo.startswith(lb) or lb.startswith(lo))) or (lb and le == lb)
    xl = {label(d) for d in b.get('extra') or []}
    if xl and (lo in xl or le in xl): org_ok = True
    if not org_ok: return False, f"current employer in Apollo is {org.get('name')} ({org.get('primary_domain')})", rec
    cur = [h for h in (m.get('employment_history') or []) if h.get('current') and h.get('organization_name')]
    if cur and not any(norm(plain(h['organization_name']))[:6] in no or no[:6] in norm(plain(h['organization_name'])) for h in cur): rec['flag'] = 'current job list does not show this company'
    if not (le == lb or le == lo or (len(lb) >= 4 and (lb in le or le in lb))): rec['off_domain'] = em.split('@')[1]
    return True, '', rec

def cmd_research(minc):
    """free: search again, with the wider company-name fallback, every brand whose final list has fewer than minc people"""
    S = load(SF, {}); fin = load(f'{D}/final.json', {}); n = 0; grew = 0
    for b in brands():
        u = b['user_name']
        if u not in S or S[u].get('re3') or len((fin.get(u) or {}).get('people') or []) >= minc: continue
        old = {p['id'] for p in S[u].get('pool') or []}
        new = search_brand(b); new['re2'] = True; new['re3'] = True
        ids = {p['id'] for p in new['pool']}
        for p in S[u].get('pool') or []:
            if p['id'] not in ids: new['pool'].append(p)
        if len(new['pool']) > len(old): grew += 1
        S[u] = new; n += 1
        if n % 10 == 0: save(SF, S); print('re-searched', n, u, len(new['pool']), flush=True)
    save(SF, S); print('research done: brands', n, 'with new candidates', grew, 'calls', dict(calls))

def cmd_extra():
    """free: search again the brands that have hand-checked extra domains"""
    S = load(SF, {}); n = 0
    for b in brands():
        if not b.get('extra') or S.get(b['user_name'], {}).get('x1'): continue
        old = S.get(b['user_name'], {}).get('pool') or []
        new = search_brand(b); new['re2'] = new['re3'] = new['x1'] = True
        ids = {p['id'] for p in new['pool']}
        new['pool'] += [p for p in old if p['id'] not in ids]
        S[b['user_name']] = new; n += 1; print('extra', b['user_name'], len(old), '->', len(new['pool']), flush=True)
    save(SF, S); print('extra done', n)

def cmd_search():
    S = load(SF, {}); n = 0
    for b in brands():
        if b['user_name'] in S: continue
        S[b['user_name']] = search_brand(b); n += 1
        if n % 10 == 0: save(SF, S); print('searched', n, b['user_name'], len(S[b['user_name']]['pool']), flush=True)
    save(SF, S); print('search done: new', n, 'total', len(S), 'calls', dict(calls))

def cmd_enrich(maxc, mins):
    global ENR
    S = load(SF, {}); ENR = load(EF, {}); L = load(LF, {'credits': 0, 'runs': []})
    spent = 0; bl = sorted([b for b in brands() if b['user_name'] in S and b['score'] >= mins], key=lambda b: -b['score'])
    done_ids = set(ENR); stop = False
    for b in bl:
        if stop or spent >= maxc: break
        for rnd in (0, 1):                      # second round replaces picks that failed validation
            picks = choose(b, S[b['user_name']], done_ids)
            if not picks: break
            picks = picks[:max(0, maxc - spent)]
            if not picks: stop = True; break
            for i in range(0, len(picks), 10):
                chunk = picks[i:i + 10]
                r = call('/people/bulk_match', {'details': [{'id': c['id']} for c in chunk], 'reveal_personal_emails': False, 'reveal_phone_number': False})
                if r.get('_error') is not None:
                    print('ENRICH STOPPED:', r.get('_error'), r.get('_msg')); stop = True; break
                got = {m.get('id'): m for m in (r.get('matches') or []) if m}
                used = r.get('credits_consumed'); used = len(got) if used is None else used
                spent += used; L['credits'] += used
                for c in chunk:
                    m = got.get(c['id'])
                    if not m: ENR[c['id']] = {'user_name': b['user_name'], 'keep': False, 'reason': 'no match', 'kind': c['kind'], 'fam': c['fam'], 'score': c['score'], 'title': c['title']}
                    else:
                        ok, why, rec = valid(m, b); rec.update({'user_name': b['user_name'], 'keep': ok, 'reason': why, 'kind': c['kind'], 'fam': c['fam'], 'score': c['score']}); ENR[c['id']] = rec
                    done_ids.add(c['id'])
                save(EF, ENR); save(LF, L)
            if stop: break
    L['runs'].append({'at': time.strftime('%Y-%m-%d %H:%M'), 'spent': spent, 'max': maxc, 'min_score': mins}); save(LF, L)
    print('enrich run: credits spent', spent, '| total so far', L['credits'], '| people on file', len(ENR), '| kept', sum(1 for e in ENR.values() if e.get('keep')), '| calls', dict(calls))

def cmd_final():
    global ENR
    ENR = load(EF, {}); S = load(SF, {}); out = {}
    ROLE = {'dm': 'decision_maker', 'mk': 'vp_marketing', 'cm': 'cro'}
    for b in brands():
        kept = keep_saved(b); ppl = []; seen = set()
        new = sorted([e for e in ENR.values() if e.get('user_name') == b['user_name'] and e.get('keep') and score(e.get('title'), b['brand'])[0] > 0], key=lambda e: -e.get('score', 0))
        allp = sorted(kept + new, key=lambda x: (0 if x.get('score', 0) >= 66 else 1, 0 if x.get('kind') == 'dm' else 1, -x.get('score', 0)))   # senior people first, weak saved contacts only to fill
        used_roles = set()
        for x in allp:
            em = (x.get('email') or '').lower()
            if not em or em in seen: continue
            seen.add(em); role = ROLE.get(x.get('kind'), 'other')
            if role in used_roles: role = 'field_marketing' if (x.get('kind') == 'mk' and 'field_marketing' not in used_roles) else 'other'
            used_roles.add(role)
            ppl.append({'name': x.get('name'), 'title': x.get('title'), 'email': x.get('email'), 'role': role, 'linkedin': x.get('linkedin') or '', 'location': x.get('location') or ''})
            if len(ppl) >= 5: break
        notes = []
        off = [e for e in new if e.get('off_domain')]
        if off: notes.append('Email on another domain: ' + '; '.join(f"{e['name']} ({e['off_domain']})" for e in off[:5]))
        fl = [e for e in new if e.get('flag')]
        if fl: notes.append('Check: ' + '; '.join(f"{e['name']}: {e['flag']}" for e in fl[:5]))
        if b['user_name'] in S and S[b['user_name']].get('note'): notes.append(S[b['user_name']]['note'])
        nk = len([p for p in ppl if any(p['email'] == k['email'] for k in kept)])
        if nk: notes.append(f"{nk} saved from earlier Apollo runs.")
        out[b['user_name']] = {'people': ppl, 'note': ' '.join(notes)}
    save(f'{D}/final.json', out)
    c = collections.Counter(len(v['people']) for v in out.values())
    print('final: brands', len(out), 'contacts', sum(len(v['people']) for v in out.values()), 'by count', dict(sorted(c.items())))

def cmd_status():
    S = load(SF, {}); E = load(EF, {}); L = load(LF, {'credits': 0}); bl = brands()
    print('brands with rows', len(bl), '| searched', sum(1 for b in bl if b['user_name'] in S), '| no candidates', sum(1 for b in bl if b['user_name'] in S and not cands_of(b, S[b['user_name']])),
          '| enriched people', len(E), 'kept', sum(1 for e in E.values() if e.get('keep')), '| credits', L['credits'])

if __name__ == '__main__':
    ENR = load(EF, {})
    a = sys.argv[1:]
    if a[0] == 'search': cmd_search()
    elif a[0] == 'research': cmd_research(int(a[1]) if len(a) > 1 else 3)
    elif a[0] == 'extra': cmd_extra()
    elif a[0] == 'enrich':
        mx = int(a[a.index('--max') + 1]); mn = float(a[a.index('--min') + 1]) if '--min' in a else 0
        FILL = '--fill' in a
        cmd_enrich(mx, mn)
    elif a[0] == 'final': cmd_final()
    elif a[0] == 'status': cmd_status()
