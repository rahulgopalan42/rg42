import json, glob, re, shutil, os
# Remove races from the "That includes ..." sentence when the "It also brings ..." sentence repeats them.
RACES = ['Bahrain','Jeddah','Melbourne','Suzuka','Shanghai','Miami','Montreal','Monaco','Portimao','Silverstone','Spielberg','Spa','Budapest','Monza','Madrid','Baku','Istanbul','Singapore','Austin','Mexico City','Sao Paulo','Las Vegas','Lusail','Abu Dhabi']
US = {'Miami', 'Austin', 'Las Vegas'}

def jl(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

def races_in(t):
    return [x for x in RACES if re.search(r'\b' + re.escape(x) + r'\b', t)]

def fix(ma):
    if 'That includes ' not in ma or ' It also brings ' not in ma: return ma, None
    pre, rest = ma.split('That includes ', 1)
    s2, s3 = rest.split(' It also brings ', 1)
    s3 = 'It also brings ' + s3
    dup = set(races_in(s2)) & set(races_in(s3))
    if not dup: return ma, None
    body = s2.rstrip().rstrip('.')
    toks = re.split(r', | and ', body)
    groups, pend = [], []
    for t in toks:
        m = re.fullmatch(r'(.+?) in (.+)', t)
        if m and m.group(1) in RACES:
            groups.append((pend + [m.group(1)], m.group(2))); pend = []
        elif t in RACES:
            if t in US: pend.append(t)
            else:
                if pend: return ma, 'bare-US-before-standalone'
                groups.append(([t], None))
        else:
            return ma, 'unparsed token: ' + t
    if pend: groups.append((pend, None))
    new = []
    for rs, c in groups:
        rs = [r for r in rs if r not in dup]
        if rs: new.append(jl(rs) + (' in ' + c if c else ''))
    s2n = ('That includes ' + jl(new) + '. ') if new else ''
    return pre + s2n + s3, None

if __name__ == '__main__':
    os.makedirs('fb10/out_bak', exist_ok=True)
    changed = 0; bad = []
    for f in sorted(glob.glob('fb10/out/o*.json')):
        bak = 'fb10/out_bak/' + os.path.basename(f)
        if not os.path.exists(bak): shutil.copy(f, bak)
        d = json.load(open(f))
        for t in d:
            n, err = fix(t['market_alignment'])
            if err: bad.append((t['user_name'], err)); continue
            if n != t['market_alignment']: t['market_alignment'] = n; changed += 1
        json.dump(d, open(f, 'w'), indent=1, ensure_ascii=False)
    print('changed', changed); print('needs hand fix', bad)
