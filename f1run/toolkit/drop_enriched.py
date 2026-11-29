# Manual audit tool. Run from the scratchpad:
#   python3.13 -I fb/drop_enriched.py "<user_name>" "<org name fragment | *fb>" "<reason>"
# Drops every kept person of that brand whose Apollo employer name contains the fragment (case-insensitive), and adds the fragment to
# fb/contacts/block.json so the picker never chooses from that employer again. "*fb" = everyone found by the company-NAME search (not by domain).
import json, os, sys
D = 'fb/contacts'; E = json.load(open(f'{D}/enriched.json')); S = json.load(open(f'{D}/search.json'))
B = json.load(open(f'{D}/block.json')) if os.path.exists(f'{D}/block.json') else {}
u, frag, why = sys.argv[1], sys.argv[2].lower(), sys.argv[3]; n = 0
fbids = {p['id'] for p in (S.get(u) or {}).get('pool') or [] if p.get('fb')}
for pid, e in E.items():
    if e.get('user_name') != u or not e.get('keep'): continue
    if (frag == '*fb' and pid in fbids) or (frag != '*fb' and frag in (e.get('org') or '').lower()):
        e['keep'] = False; e['reason'] = 'manual audit: ' + why; n += 1
if frag not in B.setdefault(u, []): B[u].append(frag)
for f, o in ((f'{D}/enriched.json', E), (f'{D}/block.json', B)):
    json.dump(o, open(f + '.tmp', 'w'), indent=0, ensure_ascii=False); os.replace(f + '.tmp', f)
print(u, '| dropped', n, '| block', B[u])
