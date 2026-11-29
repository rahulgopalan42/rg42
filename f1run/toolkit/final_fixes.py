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
