# Derives batch_nr.py (builder for the New Brands Research 2 sheet) from batch13.py. Run from the scratchpad: python3.13 -I nr/make_batch_nr.py
s = open('batch13.py').read()
i = s.index("items = json.load(open('nb13/items.json'))"); j = s.index("def clean(ppl):")
load = '''items = json.load(open('nr/items.json'))
DEC = json.load(open('nr/decisions.json')) if os.path.exists('nr/decisions.json') else {'decline': {}, 'email_name': {}, 'priority_adj': {}}
rows = []
for f in sorted(glob.glob('nr/rows/nr_[0-9][0-9][0-9]_rows.json')): rows += json.load(open(f))
key = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())
byuser = {}; bykey = {}
for r in rows:
    if r.get('user_name'): byuser[r['user_name'].strip()] = r
    bykey.setdefault(key(r['brand']), r)
DROP = json.load(open('nr/drop_contacts.json')) if os.path.exists('nr/drop_contacts.json') else {}
C = {u: {'people': list(v['people']), 'note': v.get('note', '')} for u, v in json.load(open('nr/contacts/final.json')).items()}
'''
s = s[:i] + load + s[j:]
rep = [
 ("# New Brands 24 Nov (27 names", "# F1-New-Brands-Research-Only-2, 30 Nov 2026 (328 names"),
 ("TITLE = 'New Brands 24 Nov (priority order)'", "TITLE = 'New Brands Research 2 (best chance first)'"),
 ("'NEW BRANDS 24 NOV - Complete.zip'", "'NEW BRANDS RESEARCH 2 - Complete.zip'"),
 ("tag = 'NQ'", "tag = 'NR'"),
 ("    r = byuser.get(it['user_name']) or bykey.get(key(it['brand']))", "    r = byuser.get(it['user_name'])"),
 # ranking: the chance score already includes affordability and open door, so no extra capacity penalty
 ("    cap = next((x for x in fl if x.startswith('Capacity:')), '')\n    if re.search(r'hard caution', cap, re.I): sc -= 20\n    elif re.search(r'firm caution', cap, re.I): sc -= 8\n", ""),
 ("HOLD = re.compile(r'^(HARD HOLD|HOLD|ON HOLD|COMPLIANCE HOLD|CHECK BEFORE|ALREADY)')", "HOLD = re.compile(r'^(HARD HOLD|HOLD|ON HOLD|COMPLIANCE HOLD|CHECK BEFORE|ALREADY|ACQUIRED|PENDING ACQUISITION|PENDING TAKEOVER|PENDING MERGER)')"),
 ("ws.append(['Priority', 'Batch', 'Folder', 'Sheet tab', 'Brand (your sheet)', 'Email name', 'Priority score', 'Why this rank', 'Status', 'Contacts', 'Mail merge to use', 'Sent? (tick)', 'Key flags'])",
  "ws.append(['Priority', 'Batch', 'Folder', 'Sheet tab', 'Brand (your sheet)', 'Email name', 'Chance score', 'Why this rank', 'Status', 'Contacts', 'Mail merge to use', 'Sent? (tick)', 'Key flags', 'Can afford (30)', 'F1 fit (30)', 'Appetite (25)', 'Open door (15)'])"),
 ("                   'Template + contacts' if kx else 'Template only (no contacts found)', kx, mmu, '', key_flags])",
  "                   'Template + contacts' if kx else 'Template only (no contacts found)', kx, mmu, '', key_flags] + [(r.get('priority') or {}).get(k, '') for k in ('affordability', 'fit', 'appetite', 'open_door')])"),
 ("    ws.append(['-', '-', '-', r['_tab'], r['_user'], r['brand'], '', '', 'Not built: ' + reason[:300], 0, '-', '', ''])", "    ws.append(['-', '-', '-', r['_tab'], r['_user'], r['brand'], '', '', 'Not built: ' + reason[:300], 0, '-', '', '', '', '', '', ''])"),
 ("for wsx, widths in ((ws, [9, 10, 34, 22, 30, 26, 9, 70, 30, 9, 26, 11, 100]),", "for wsx, widths in ((ws, [9, 10, 34, 30, 30, 26, 9, 70, 30, 9, 26, 11, 100, 9, 9, 9, 9]),"),
 # no-contact brands get their own TEMPLATE ONLY folders (max 60 brands each), after the CHECK FIRST folders
 ("kx = len(CBx[r['brand']]['people']); h = r['_tier'] >= 2", "kx = len(CBx[r['brand']]['people']); h = r['_tier']"),
 ("if cur and (n + kx > lim or h != held): out.append(cur); cur = []; n = 0", "if cur and (n + kx > lim or h != held or (h == 3 and len(cur) >= 60)): out.append(cur); cur = []; n = 0"),
 ("""    chk = all(r['_tier'] >= 2 for r in b)\n    label = f'{tag} - Batch {i:02d}'; folder = f'Batch {i:02d} - {"CHECK FIRST - " if chk else ""}priority""",
  """    chk = all(r['_tier'] >= 2 for r in b); tonly = all(r['_tier'] == 3 for r in b)\n    label = f'{tag} - Batch {i:02d}'; folder = f'Batch {i:02d} - {"TEMPLATE ONLY, no contacts - " if tonly else "CHECK FIRST - " if chk else ""}priority"""),
 ("f'Batch {i:02d}' + (' (check first)' if chk else '')", "f'Batch {i:02d}' + (' (template only)' if tonly else ' (check first)' if chk else '')"),
]
for a, b in rep:
    assert a in s, a[:70]
    s = s.replace(a, b)
a = s.index("for line in ['Brands are ranked by an F1 priority score"); b = s.index("    s3.append([line])")
s = s[:a] + '''for line in ['Brands are ranked by their chance of signing a Formula 1 team partnership in the next 12 to 18 months. The score is out of 100 and comes from fresh research on each brand:',
             'Can afford it (up to 30): revenue, profit and cash, and the size of the marketing budget, against a fee of USD 3.5M or more a year.',
             'F1 fit (up to 30): how much Formula 1 does for what the brand sells: buyers or fans already in the sport, a product a team can use and show.',
             'Appetite (up to 25): signs that the brand buys sponsorship or big marketing: sports deals today, a rival already in F1, a new marketing chief, a push into new countries.',
             'Open door (up to 15): how free the way in is: category open on several teams, no owner or customer conflict, no legal or reputation obstacle.',
             'Batch 01 holds the brands with the best chance. Batches are filled strictly in rank order, up to 40 contacts each, so the last batches hold the weakest brands.',
             'Held back to the end, in folders marked CHECK FIRST: brands with a HOLD, CHECK BEFORE SENDING, ALREADY ON THE GRID or ACQUIRED flag (for example weapons makers), then brands with no contact found (template only). Read the Key flags column before sending these.',
             'Brands that were not built (for example companies on a US restricted list) are listed at the bottom of the Priority order tab with the reason.']:
''' + s[b:]
s = s.replace("nb13/", "nr/build/")
s = s.replace("'nr/build/items.json'", "'nr/items.json'")
open('batch_nr.py', 'w').write(s)
import ast; ast.parse(s); print('batch_nr.py written', len(s))
print([l.strip()[:110] for l in s.split('\n') if 'nb13' in l or 'cs13' in l or 'en13' in l])
