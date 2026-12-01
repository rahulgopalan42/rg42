import json, glob, re, collections
OK = {'Bahrain','Jeddah','Melbourne','Suzuka','Shanghai','Miami','Montreal','Monaco','Portimao','Portimão','Silverstone','Spielberg','Spa','Budapest','Monza','Madrid','Baku','Istanbul','Singapore','Austin','Mexico City','Sao Paulo','São Paulo','Las Vegas','Lusail','Abu Dhabi'}
BAD = re.compile(r'Zandvoort|Barcelona|Sepang|Imola')
F = ['category','target_audience','market_alignment','market_reference','shared_values','f1_audience']
iss = collections.defaultdict(list)
for fn in sorted(glob.glob('lre/rows/lre_*_rows.json')):
    for r in json.load(open(fn)):
        u = r.get('user_name'); fl = [str(x) for x in r.get('flags', [])]
        if any(x.startswith('DECLINED') for x in fl): iss['declined'].append(u); continue
        for k in ['category','target_audience','market_alignment','shared_values','variant','priority','brand','domain']:
            if not r.get(k): iss['missing '+k].append(u)
        for f in F:
            t = r.get(f) or ''
            if re.search(r'[—–]', t) or ' - ' in t: iss['dash'].append(f'{u}:{f}')
            if re.search(r'\b(actually|genuinely|honestly)\b|!|\*\*|\$', t, re.I): iss['banned/markup/$'].append(f'{u}:{f}')
            if BAD.search(t): iss['non-2027 race'].append(f'{u}:{f}')
        ta = r.get('target_audience') or ''
        if re.search(r'your target customers', ta, re.I): iss['old TA phrasing'].append(u)
        if not re.match(r'Some of the world', ta): iss['TA opener'].append(f'{u}: {ta[:60]}')
        ma = r.get('market_alignment') or ''
        if not ma.startswith('The F1 calendar offers a strong overlap with'): iss['MA opener'].append(f'{u}: {ma[:70]}')
        cat = r.get('category') or ''
        if re.search(r'official|partner', cat, re.I) or cat[:1].isupper(): iss['category form'].append(f'{u}: {cat}')
        if (r.get('variant') or '').upper().startswith('B2B') and r.get('f1_audience'): iss['B2B with f1_audience'].append(u)
        if (r.get('variant') or '').upper().startswith('B2C') and not r.get('f1_audience'): iss['B2C no f1_audience'].append(u)
        p = r.get('priority') or {}
        s = sum(p.get(k, 0) or 0 for k in ('affordability','fit','appetite','open_door'))
        if abs(s - (p.get('score') or 0)) > 0.5: iss['score sum'].append(f"{u}: {p.get('score')} vs {s}")
        w = lambda f: len((r.get(f) or '').split())
        print(f"{u[:34]:34} {r.get('variant','')[:3]} score {p.get('score')} | cat: {cat} | TA {w('target_audience')} MA {w('market_alignment')} MR {w('market_reference')} SV {w('shared_values')} F1 {w('f1_audience')}")
for k, v in iss.items(): print('##', k, len(v)); [print('   ', x) for x in v[:12]]
