import json, glob, re, collections
BAD = re.compile(r'Zandvoort|Barcelona|Sepang|Imola')
RACES = ['Bahrain','Jeddah','Melbourne','Suzuka','Shanghai','Miami','Montreal','Monaco','Portimao','Silverstone','Spielberg','Spa','Budapest','Monza','Madrid','Baku','Istanbul','Singapore','Austin','Mexico City','Sao Paulo','Las Vegas','Lusail','Abu Dhabi']
iss = collections.defaultdict(list); n = 0
for f in sorted(glob.glob('fb10/rows/*.json')):
    for r in json.load(open(f)):
        if 'market_alignment' not in r: continue
        n += 1; u = r['user_name']; ta = r['target_audience']; ma = r['market_alignment']; cat = r['category']
        for k, t in (('category', cat), ('target_audience', ta), ('market_alignment', ma)):
            if re.search(r'[—–]', t) or ' - ' in t: iss['dash'].append(f'{u}:{k}')
            if re.search(r'\b(actually|genuinely|honestly)\b|!|\*\*|\$', t, re.I): iss['banned'].append(f'{u}:{k}')
            if BAD.search(t): iss['non-2027 race'].append(f'{u}:{k}')
        if re.search(r'your target customers', ta, re.I): iss['old TA'].append(u)
        if not ma.startswith('The F1 calendar offers a strong overlap with'): iss['MA opener'].append(f'{u}: {ma[:60]}')
        if re.search(r'official|partner\b', cat, re.I): iss['category form'].append(f'{u}: {cat}')
        old = r.get('market_overlap_v9') or ''
        added = [x for x in RACES if x in ma and x not in old and not (x == 'Spa' and 'Spain' in ma)]
        if added: iss['race not in source'].append(f'{u}: {added}')
        names_old = set(re.findall(r'([A-Z][\w&.\' ]+?) \((?:[A-Z][\w ]+)\)', r.get('target_audience_v9') or ''))
        names_new = set(re.findall(r'([A-Z][\w&.\' ]+?) \((?:[A-Z][\w ]+)\)', ta))
        if names_new - names_old and len(names_new - names_old) > 1: iss['grid names changed'].append(f'{u}: +{sorted(names_new - names_old)[:3]}')
        w = len(ta.split()); m = len(ma.split())
        if not 40 <= w <= 110: iss['TA length'].append(f'{u}: {w}')
        if not 30 <= m <= 110: iss['MA length'].append(f'{u}: {m}')
print('rows checked', n)
for k, v in iss.items(): print('##', k, len(v)); [print('   ', x) for x in v[:10]]
