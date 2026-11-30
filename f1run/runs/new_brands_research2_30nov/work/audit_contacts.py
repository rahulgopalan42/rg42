# Contact audit for the final public batch. Run from the scratchpad: python3.13 -I nr/audit_contacts.py [--ok]
# Lists every (brand, employer) pair among the people in fb/contacts/final.json where neither the employer's domain nor the email domain
# matches the brand's researched domain, and which has not been reviewed yet. Read the list; drop wrong companies with nr/drop_enriched.py
# (or add "@domain" to fb/contacts/block.json for saved contacts); then run with --ok to mark the rest as reviewed.
import sys, json, os, collections
sys.path.insert(0, '.')
import nr_contacts as F
D = 'nr/contacts'; OKF = f'{D}/audit_ok.json'
ok = set(json.load(open(OKF))) if os.path.exists(OKF) else set()
E = json.load(open(f'{D}/enriched.json')); fin = json.load(open(f'{D}/final.json'))
byem = {(e.get('email') or '').lower(): e for e in E.values()}
bl = {b['user_name']: b for b in F.brands()}
grp = collections.defaultdict(list)
for u, v in fin.items():
    b = bl.get(u)
    if not b: continue
    lb = F.label(b['domain'])
    for p in v['people']:
        em = (p.get('email') or '').lower(); e = byem.get(em) or {}
        le = F.label(em.split('@')[1]) if '@' in em else ''
        lo = F.label(e.get('org_domain') or '')
        if lb and (lo == lb or le == lb): continue
        key = f"{u} || {e.get('org') or '(saved contact)'} || {e.get('org_domain') or em.split('@')[-1]}"
        grp[key].append(f"{(p.get('title') or '')[:38]} <{em.split('@')[-1]}>")
new = {k: v for k, v in grp.items() if k not in ok}
print(len(grp), 'off-domain pairs in the final list;', len(new), 'not reviewed yet')
for k, v in sorted(new.items()):
    u = k.split(' || ')[0]
    print(f"{k} || brand domain {bl[u]['domain']} || {len(v)}: " + '; '.join(v[:3]))
if '--ok' in sys.argv:
    json.dump(sorted(ok | set(grp)), open(OKF, 'w'), indent=0, ensure_ascii=False); print('marked reviewed:', len(grp))
