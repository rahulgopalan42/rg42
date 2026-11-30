# QC for the final public batch rows. Run from the scratchpad: python3.13 -I nr/qc_nr.py [--fix] [--all]
# --fix: normalise the stock B2B sentence, strip "No X is on the grid." sentences, fill priority.score when missing.
import json, glob, re, collections, sys
FIX = '--fix' in sys.argv; ALL = '--all' in sys.argv
STOCK = 'B2B brands are in the sport to host key clients, show their technology working under pressure and meet buyers worldwide.'
F = ['designation', 'fit_reason', 'target_audience', 'market_overlap', 'market_reference', 'shared_values', 'f1_audience']
NOGRID = re.compile(r'(?:^|(?<=\. ))No [^.]*?(?:on the grid|in Formula 1|on the Formula 1 grid)[^.]*\.\s*')
HOLD = re.compile(r'^(HARD HOLD|HOLD|ON HOLD|COMPLIANCE HOLD|CHECK BEFORE|ALREADY|ACQUIRED|PENDING ACQUISITION|PENDING TAKEOVER|PENDING MERGER)')
HOLDISH = re.compile(r'\b(hold|check before|already on the grid|acquired|pending acquisition|taken private|delisted|chapter 11|sanction)', re.I)
items = json.load(open('nr/items.json')); names = [i['user_name'] for i in items]
iss = collections.defaultdict(list); seen = {}; brands = {}; nrows = 0; ndec = 0; nhold = 0
for fn in sorted(glob.glob('nr/rows/nr_[0-9][0-9][0-9]_rows.json')):
    R = json.load(open(fn)); ch = 0
    for r in R:
        u = (r.get('user_name') or '').strip(); nrows += 1
        if u in seen: iss['duplicate user_name'].append(f'{u}: {seen[u]} and {fn}')
        seen[u] = fn
        if u not in names: iss['user_name not on sheet'].append(f'{u} ({fn})')
        fl = [str(x) for x in (r.get('flags') or [])]
        if r.get('skip') or any(x.startswith('DECLINED') for x in fl): ndec += 1; continue
        if fl and HOLD.match(fl[0]): nhold += 1
        else:
            for i, x in enumerate(fl):
                if HOLD.match(x) and i > 0: iss['hold flag not first'].append(f'{u}: [{i}] {x[:110]}')
            if fl and HOLDISH.search(fl[0][:60]) and not HOLD.match(fl[0]): iss['hold-like first flag (check wording)'].append(f'{u}: {fl[0][:130]}')
        p = r.get('priority') or {}
        if not p: iss['no priority'].append(u)
        else:
            parts = [p.get(k) for k in ('affordability', 'fit', 'appetite', 'open_door')]
            if any(not isinstance(x, (int, float)) for x in parts): iss['priority parts'].append(f'{u}: {parts}')
            else:
                s = sum(parts)
                if not isinstance(p.get('score'), (int, float)):
                    iss['priority score missing'].append(u)
                    if FIX: p['score'] = s; ch += 1
                elif abs(p['score'] - s) > 0.5:
                    iss['priority score != sum'].append(f"{u}: {p['score']} vs {s}")
                    if FIX: p['score'] = s; ch += 1
                lim = dict(affordability=30, fit=30, appetite=25, open_door=15)
                for k, m in lim.items():
                    if not (0 <= p[k] <= m): iss['priority out of range'].append(f'{u}: {k}={p[k]}')
            if not (p.get('reason') or '').strip(): iss['priority reason empty'].append(u)
        ta = r.get('target_audience') or ''
        if r.get('variant') == 'B2B':
            m = re.search(r'B2B brands are in the sport to[^.]*\.', ta)
            if not m: iss['no stock sentence'].append(u)
            elif m.group(0) != STOCK:
                if FIX: r['target_audience'] = ta = ta.replace(m.group(0), STOCK); ch += 1
                iss['stock variant'].append(f'{u}: {m.group(0)[:90]}')
            if not ta.startswith('Your target customers are'): iss['TA opener'].append(f'{u}: {ta[:60]}')
            if not re.search(r'Teams also introduce partners to each other', ta): iss['no intro sentence'].append(u)
            if (r.get('f1_audience') or '').strip(): iss['B2B has f1_audience'].append(u)
        elif r.get('variant') == 'B2C':
            if not r.get('f1_audience'): iss['B2C no f1_audience'].append(u)
        else: iss['variant?'].append(f"{u}:{r.get('variant')}")
        if (r.get('fit_reason') or '').strip():
            iss['fit_reason not empty (v9 wants blank)'].append(u)
            if FIX: r['fit_reason'] = ''; ch += 1
        if not (r.get('designation') or '').startswith('Official '): iss['designation'].append(f"{u}: {r.get('designation')}")
        for f in F:
            t = r.get(f) or ''
            if re.search(r'[—–]', t) or ' - ' in t: iss['dash'].append(f'{u}:{f}')
            if re.search(r'\b(actually|genuinely|honestly)\b', t, re.I): iss['banned word'].append(f'{u}:{f}')
            if re.search(r'Zandvoort|Barcelona|Sepang|Imola|Dutch Grand Prix|Spanish Grand Prix', t.split('expanding into:')[-1] if f == 'market_overlap' and 'expanding into:' in t else (t if f != 'market_overlap' else re.sub(r'FC Barcelona', '', t))): iss['2027 calendar'].append(f'{u}:{f}')
            if re.search(r'\bbold\b|\*\*', t): iss['markup'].append(f'{u}:{f}')
            if 'Skip (Alpine)' in t: iss['Skip (Alpine) cited'].append(f'{u}:{f}')
            if f != 'designation':
                nv = NOGRID.sub('', t).strip()
                if nv != t.strip():
                    iss['"No X on the grid" sentence'].append(f'{u}:{f}: {t[:90]}')
                    if FIX: r[f] = nv[:1].upper() + nv[1:] if nv else ''; ch += 1
        mo = r.get('market_overlap') or ''
        if not re.search(r'aligns with the markets you are present in and expanding into|brings the sport to your home market|brings the sport close to', mo): iss['calendar form'].append(f'{u}: {mo[-110:]}')
        for f in ('target_audience', 'market_overlap', 'shared_values'):
            if not (r.get(f) or '').strip(): iss[f'empty {f}'].append(u)
        if not r.get('market_reference') and not any('market reference' in x.lower() for x in fl): iss['MR empty no flag'].append(u)
        if not (r.get('brand') or '').strip(): iss['no brand'].append(u)
        bk = (r.get('brand') or '').strip().lower()
        if bk in brands: iss['duplicate brand name'].append(f"{u} and {brands[bk]}: {r.get('brand')}")
        brands[bk] = u
    if FIX and ch: json.dump(R, open(fn, 'w'), indent=1, ensure_ascii=False)
miss = [n for n in names if n not in seen]
print('rows', nrows, 'unique', len(seen), 'declined', ndec, 'hold-first', nhold, '| not yet researched', len(miss))
for k, v in iss.items():
    print(f'\n## {k} ({len(v)})'); [print('  ', x) for x in (v if ALL else v[:12])]
