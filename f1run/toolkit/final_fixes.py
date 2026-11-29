# One-off corrections to research rows before the final build (safe to run again). Run from the scratchpad: python3.13 -I fb/final_fixes.py
import json, glob
def edit(u, fn):
    for f in sorted(glob.glob('fb/rows/fb_[0-9][0-9][0-9]_rows.json')):
        R = json.load(open(f)); ch = False
        for r in R:
            if r.get('user_name') == u and fn(r): ch = True
        if ch: json.dump(R, open(f, 'w'), indent=1, ensure_ascii=False); print('fixed', u, 'in', f[-16:])
def orion_wealth(r):
    if r['brand'] == 'Orion Advisor Solutions': return False
    r['brand'] = 'Orion Advisor Solutions'; r['email_name'] = 'Orion'; return True       # two sheet rows were both called "Orion Corporation"
def recordati(r):
    fl = r.get('flags') or []
    if fl and str(fl[0]).startswith('Ownership change, check before sending:'):
        fl[0] = 'CHECK BEFORE SENDING (ownership change):' + str(fl[0])[len('Ownership change, check before sending:'):]; return True
    return False
edit('Orion Corporation (Wealth Tech)', orion_wealth)
edit('Recordati', recordati)

# Getty Images: on 3 Nov the user asked for a Getty template built on hold. Use the refreshed on-hold version (kept in the CHECK FIRST folder).
import os
def getty():
    p = 'fb/fb037_work/getty_onhold_alt.json'; f = 'fb/rows/fb_037_rows.json'
    if not os.path.exists(p): return
    g = json.load(open(p)); g = g[0] if isinstance(g, list) else g
    R = json.load(open(f))
    for i, r in enumerate(R):
        if r.get('user_name') == 'Getty Images' and any(str(x).startswith('DECLINED') for x in r.get('flags', [])):
            g['user_name'] = 'Getty Images'
            g['flags'] = [x for x in g.get('flags', []) if not str(x).startswith('DECLINED')]
            if not any('Chapter 11' in str(x) for x in g['flags'][:3]):
                g['flags'].insert(1, 'HOLD: Getty Images is in Chapter 11 (prepackaged case filed 21 Oct 2026, not yet emerged on 29 Nov 2026). Built on hold because you asked for a Getty template on 3 Nov; do not send until it emerges.')
            R[i] = g; json.dump(R, open(f, 'w'), indent=1, ensure_ascii=False); print('fixed Getty Images: on-hold version restored'); return
getty()

# Audience index wording: "132% as likely" reads oddly; use the standard index form.
def idx(r):
    a = r.get('f1_audience') or ''
    b = a.replace('Fans are 132% as likely to buy premium versions, 126% as likely to research online before buying and 131% as likely to have a high income.',
                  'Fans are more likely than the general population to buy premium versions (index 132), research online before buying (126) and have a high income (131).')
    if b != a: r['f1_audience'] = b; return True
    return False
edit('Mohawk Industries', idx); edit('Masco', idx)

# Banned words must not appear anywhere in the pack, notes included.
import re
def nobanned(r):
    ch = False
    for i, x in enumerate(r.get('flags') or []):
        y = re.sub(r'\bhonestly\b', 'fairly', str(x)); y = re.sub(r'\bgenuinely\b', 'truly', y); y = re.sub(r'\bactually \b', '', y)
        if y != x: r['flags'][i] = y; ch = True
    return ch
edit('WuXi AppTec', nobanned); edit('W. P. Carey', nobanned)
