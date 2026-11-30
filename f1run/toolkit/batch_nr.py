# F1-New-Brands-Research-Only-2, 30 Nov 2026 (328 names, v9 template: Arial 12, new opener/hook, up to 5 contacts): brands ranked by F1 priority, packed IN ORDER into <=40-contact batches
# (Batch 01 = the highest-priority brands), one organized zip. Usage: python3.13 -I batch11.py [--dry]
import json, glob, re, subprocess, sys, os, shutil, zipfile, openpyxl
from openpyxl.styles import Font, PatternFill
CAP = 40; TITLE = 'New Brands Research 2 (best chance first)'
items = json.load(open('nr/items.json'))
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
def clean(ppl):
    out = []
    for p in ppl:
        if p['email'].lower() in DROP: continue
        p = dict(p)
        for kk in ('title', 'name'):
            if p.get(kk): p[kk] = re.sub(r'\s*[–—]\s*', ', ', p[kk])
        out.append(p)
    return out[:5]
for u in C: C[u]['people'] = clean(C[u]['people'])
order = []; missing = []
for it in items:
    r = byuser.get(it['user_name'])
    if r is None: missing.append(it['user_name']); continue
    r = dict(r); r['_tab'] = it['tab']; r['_user'] = it['user_name']
    if it['user_name'] in DEC['decline']: r['skip'] = DEC['decline'][it['user_name']]
    if it['user_name'] in DEC.get('email_name', {}): r['email_name'] = DEC['email_name'][it['user_name']]
    order.append(r)
if missing: print('MISSING ROWS', len(missing), missing[:15])
dec = lambda r: bool(r.get('skip') or any(str(x).startswith('DECLINED') for x in r.get('flags', [])))
declined = [r for r in order if dec(r)]; live = [r for r in order if not dec(r)]
CB = {r['brand']: C.get(r['_user'], {'people': [], 'note': ''}) for r in order}
# ---- priority ranking ----
HOLD = re.compile(r'^(HARD HOLD|HOLD|ON HOLD|COMPLIANCE HOLD|CHECK BEFORE|ALREADY|ACQUIRED|PENDING ACQUISITION|PENDING TAKEOVER|PENDING MERGER)')   # case-sensitive: plain 'Compliance:' notes are information, not holds
def rank_key(r):
    p = r.get('priority') or {}; sc = float(p.get('score') or 0) + float(DEC.get('priority_adj', {}).get(r['_user'], 0))
    fl = [str(x) for x in r.get('flags', [])]
    tier = 2 if any(HOLD.match(x) for x in fl) else 0
    if not CB[r['brand']]['people']: tier = 3          # no contact: template only, at the very end
    r['_score'] = round(sc, 1); r['_tier'] = tier
    return (tier, -sc, r['_user'].lower())
live.sort(key=rank_key)
for n, r in enumerate(live, 1):
    r['_rank'] = n
    r['flags'] = [x for x in r.get('flags', []) if not str(x).startswith('Contacts:') and not str(x).startswith('PRIORITY #')]
    why = (r.get('priority') or {}).get('reason', '')
    tierword = {0: '', 2: ' (held back: hold or check flag)', 3: ' (no contact found)'}[r['_tier']]
    r['flags'].insert(0, f"PRIORITY #{n} of {len(live)}, score {r['_score']}{tierword}: {why}")
    if not CB[r['brand']]['people']: r['flags'].append('Contacts: none found in Apollo.')
def pack(rs, CBx, lim):           # strict order: never move a lower-ranked brand ahead
    out = []; cur = []; n = 0; held = False
    for r in rs:
        kx = len(CBx[r['brand']]['people']); h = r['_tier']
        if cur and (n + kx > lim or h != held or (h == 3 and len(cur) >= 60)): out.append(cur); cur = []; n = 0   # held brands get their own folder
        held = h; cur.append(r); n += kx
    if cur: out.append(cur)
    return out
batches = pack(live, CB, CAP)
print('brands', len(order), 'live', len(live), 'declined', len(declined), 'contacts', sum(len(CB[r['brand']]['people']) for r in live), 'batches', len(batches))
for i, b in enumerate(batches, 1): print(f"  batch {i:02d} ranks {b[0]['_rank']}-{b[-1]['_rank']} brands {len(b):2d} contacts {sum(len(CB[r['brand']]['people']) for r in b):2d} top: {', '.join(r['_user'] for r in b[:4])}")
if '--dry' in sys.argv: sys.exit()
os.environ['V7_KEEP_ORDER'] = '1'
root = 'nr/build/pkg/' + TITLE; shutil.rmtree('nr/build/pkg', ignore_errors=True); os.makedirs(root)
tr = openpyxl.Workbook(); ws = tr.active; ws.title = 'Priority order'
ws.append(['Priority', 'Batch', 'Folder', 'Sheet tab', 'Brand (your sheet)', 'Email name', 'Chance score', 'Why this rank', 'Status', 'Contacts', 'Mail merge to use', 'Sent? (tick)', 'Key flags', 'Can afford (30)', 'F1 fit (30)', 'Appetite (25)', 'Open door (15)'])
summ = []
ORDER = ['B2B', 'B2B no reference', 'B2C', 'B2C no reference']
GRP = lambda r: ('B2C' if (r.get('variant') or 'B2B').upper().startswith('B2C') else 'B2B') + ('' if r.get('market_reference') else ' no reference')
for i, b in enumerate(batches, 1):
    n = sum(len(CB[r['brand']]['people']) for r in b); tag = 'NR'
    chk = all(r['_tier'] >= 2 for r in b); tonly = all(r['_tier'] == 3 for r in b)
    label = f'{tag} - Batch {i:02d}'; folder = f'Batch {i:02d} - {"TEMPLATE ONLY, no contacts - " if tonly else "CHECK FIRST - " if chk else ""}priority {b[0]["_rank"]} to {b[-1]["_rank"]} ({n} contacts)'
    d = f'{root}/{folder}'; os.makedirs(d)
    json.dump(b, open(f'nr/build/{tag}{i:02d}_rows.json', 'w'), indent=1)
    json.dump({'rows': [{'brand': r['brand'], 'people': CB[r['brand']]['people']} for r in b]}, open(f'nr/build/{tag}{i:02d}_contacts.json', 'w'), indent=1)
    json.dump(CB, open('nr/build/_c.json', 'w'))
    out = subprocess.run(['python3.13', '-I', 'v9_assemble.py', label, f'nr/build/{tag}{i:02d}_rows.json', f'nr/build/{tag}{i:02d}_contacts.json'], capture_output=True, text=True, env=os.environ)
    if 'DONE' not in out.stdout: print('ASSEMBLE FAIL', i, out.stdout[-300:], out.stderr[-300:])
    open(f'nr/build/{tag}{i:02d}_names.txt', 'w').write('\n'.join(r['brand'] for r in b))
    subprocess.run(['python3.13', '-I', 'contacts_sheet.py', f'nr/build/{tag}{i:02d}_names.txt', f'nr/build/{tag}{i:02d}_rows.json', 'nr/build/_c.json', f'{label} - Contacts.xlsx'], capture_output=True)
    shutil.move(f'{label} - Emails Ready.docx', f'{d}/Batch {i:02d} - Emails.docx')
    shutil.move(f'{label} - Contacts.xlsx', f'{d}/Batch {i:02d} - Contacts.xlsx')
    lists = sorted(glob.glob(f'{label} - Merge List - *.xlsx'), key=lambda g: ORDER.index(g.split(' - Merge List - ')[1][:-5]))
    mm = []
    for kk, g in enumerate(lists, 1):
        grp = g.split(' - Merge List - ')[1][:-5]; cnt = openpyxl.load_workbook(g).active.max_row - 1
        pre = f'Batch {i:02d} - Mail merge {kk} of {len(lists)} - {grp}'
        shutil.move(g, f'{d}/{pre} - Merge list ({cnt} contacts).xlsx')
        shutil.copy(f'F1 Merge Master v9 - {grp}.docx', f'{d}/{pre} - Word template.docx')
        mm.append((grp, cnt))
    for g in glob.glob(f'{label} - Flagged Brands.xlsx') + glob.glob(f'{label.upper()} - Complete.zip'): os.remove(g)
    names = [g for g, _ in mm]
    for r in b:
        kx = len(CB[r['brand']]['people'])
        fl = [str(x) for x in r.get('flags', []) if not str(x).startswith(('Contacts:', 'PRIORITY #', 'Rebuilt'))]
        imp = [x for x in fl if re.search(r'HOLD|resign|PENDING|ACQUIRED|ALREADY|1260H|Entity List|USER INSTRUCTION|Same house|Reputation|Capacity: (hard|firm)|HQ override|Existing F1|former F1|SPORTFIVE|sanction|COMPLIANCE|CHECK BEFORE|DUPLICATE|RENAMED|not formed|Identity', x, re.I)]
        key_flags = ' | '.join(dict.fromkeys([x[:170] for x in (fl[:1] + imp)]))[:600]
        mmu = (f'Mail merge {names.index(GRP(r)) + 1} - {GRP(r)}' if kx and GRP(r) in names else '-')
        ws.append([r['_rank'], f'Batch {i:02d}' + (' (template only)' if tonly else ' (check first)' if chk else ''), folder, r['_tab'], r['_user'], r.get('email_name') or r['brand'], r['_score'], (r.get('priority') or {}).get('reason', ''),
                   'Template + contacts' if kx else 'Template only (no contacts found)', kx, mmu, '', key_flags] + [(r.get('priority') or {}).get(k, '') for k in ('affordability', 'fit', 'appetite', 'open_door')])
    summ.append((f'Batch {i:02d}' + (' (template only)' if tonly else ' (check first)' if chk else ''), folder, f"{b[0]['_rank']}-{b[-1]['_rank']}", len(b), n, '; '.join(f'{k}. {g} ({c})' for k, (g, c) in enumerate(mm, 1)), ', '.join(r['_user'] for r in b[:6]) + (' ...' if len(b) > 6 else '')))
for r in declined:
    reason = re.sub(r'^DECLINED:\s*', '', str(r.get('skip') or next(x for x in r['flags'] if str(x).startswith('DECLINED'))))
    ws.append(['-', '-', '-', r['_tab'], r['_user'], r['brand'], '', '', 'Not built: ' + reason[:300], 0, '-', '', '', '', '', '', ''])
s2 = tr.create_sheet('Batches', 0); s2.append(['Batch', 'Folder', 'Priority ranks', 'Brands', 'Contacts', 'Mail merges in this batch (Word template + merge list, contacts)', 'Top brands in this batch', 'Sent? (tick)'])
for x in summ: s2.append(list(x) + [''])
s2.append([]); s2.append(['Total', '', '', sum(x[3] for x in summ), sum(x[4] for x in summ), '', f'{len(declined)} not built (see Priority order tab)'])
s3 = tr.create_sheet('How ranked', 2)
for line in ['Brands are ranked by their chance of signing a Formula 1 team partnership in the next 12 to 18 months. The score is out of 100 and comes from fresh research on each brand:',
             'Can afford it (up to 30): revenue, profit and cash, and the size of the marketing budget, against a fee of USD 3.5M or more a year.',
             'F1 fit (up to 30): how much Formula 1 does for what the brand sells: buyers or fans already in the sport, a product a team can use and show.',
             'Appetite (up to 25): signs that the brand buys sponsorship or big marketing: sports deals today, a rival already in F1, a new marketing chief, a push into new countries.',
             'Open door (up to 15): how free the way in is: category open on several teams, no owner or customer conflict, no legal or reputation obstacle.',
             'Batch 01 holds the brands with the best chance. Batches are filled strictly in rank order, up to 40 contacts each, so the last batches hold the weakest brands.',
             'Held back to the end, in folders marked CHECK FIRST: brands with a HOLD, CHECK BEFORE SENDING, ALREADY ON THE GRID or ACQUIRED flag (for example weapons makers), then brands with no contact found (template only). Read the Key flags column before sending these.',
             'Brands that were not built (for example companies on a US restricted list) are listed at the bottom of the Priority order tab with the reason.']:
    s3.append([line])
s3.column_dimensions['A'].width = 140
for wsx, widths in ((ws, [9, 10, 34, 30, 30, 26, 9, 70, 30, 9, 26, 11, 100, 9, 9, 9, 9]), (s2, [10, 40, 12, 8, 9, 60, 70, 11])):
    for c in wsx[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3864')
    for j, wd in enumerate(widths): wsx.column_dimensions[openpyxl.utils.get_column_letter(j + 1)].width = wd
    wsx.freeze_panes = 'A2'
ws.auto_filter.ref = ws.dimensions
tr.save(f'{root}/00 Tracker - {TITLE}.xlsx')
fud = f'{root}/Follow-up templates (send 4 working days later, same subject)'; os.makedirs(fud)
for g in ORDER:
    if os.path.exists(f'Follow-up v9 - {g} - Word template.docx'): shutil.copy(f'Follow-up v9 - {g} - Word template.docx', f'{fud}/Follow-up - {g} - Word template.docx')
zn = 'NEW BRANDS RESEARCH 2 - Complete.zip'
if os.path.exists(zn): os.remove(zn)
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(os.path.join(dp, f) for dp, _, fs in os.walk('nr/build/pkg') for f in fs): z.write(p, os.path.relpath(p, 'nr/build/pkg'))
print('done', zn)
