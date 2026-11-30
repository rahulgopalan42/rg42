# Build research items and chunk files for "F1-New-Brands-Research-Only-2" (30 Nov 2026)
import json, re, collections, os
S = '/tmp/claude-0/-home-user-rg42/bea3638a-9cd1-5978-aed5-ea75f3313425/scratchpad'
R = '/home/user/rg42/f1run/'
items = json.load(open('nr/items_all.json')); prior = json.load(open('nr/prior.json'))
STOP = re.compile(r'\b(inc|corp|corporation|company|co|ltd|limited|plc|group|holdings|holding|s\.?a\.?|n\.?v\.?|ag|se|ab|publ|asa|oyj|spa|s\.p\.a\.|the)\b\.?', re.I)
key = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', (s or '').lower()).replace('&', 'and'))
k2 = lambda s: key(STOP.sub(' ', re.sub(r'\(.*?\)', '', s or '')))
FIELDS = [('Headquarters – City and country', 'HQ'), ('Company Description', 'Description'), ('Sector / Industry', 'Sector'), ('Stock Ticker / Exchange', 'Ticker'),
          ('Annual Revenue (USD)', 'Revenue'), ('Market Capitalization (USD)', 'Market cap'), ('Revenue Growth (YoY)', 'Revenue growth'), ('EBITDA / Operating Profit', 'Profit'),
          ('Free Cash Flow / Liquidity', 'Cash'), ('Marketing Expenditure (if disclosed)', 'Marketing spend'), ('Main Customer Markets & International Expansion', 'Markets'),
          ('F1 Sponsorship Rationale', 'F1 rationale in sheet'), ('Latest Financial Reporting Period', 'Period'), ('F1 Sponsorship Verification Source', 'F1 check in sheet'),
          ('Financial Capacity Confidence', 'Capacity confidence in sheet'), ('Verification Notes', 'Sheet notes'), ('F1 Investment Category', 'Sheet category'), ('Outreach Priority', 'Sheet outreach priority'), ('Priority Score (0-100)', 'Sheet score'), ('Qualification Status', 'Sheet qualification'), ('Your Marking on the Older Sheet', 'Older sheet marking'), ('Template Already Built? (Your Trackers)', 'Tracker says')]
seen = {}; out = []; dups = []
for it in items:
    sh = it['sheet']; nm = it['user_name']; k = re.sub(r'[^a-z0-9]', '', nm.lower().replace('&', 'and'))   # exact name incl. any bracket hint
    if k in seen: seen[k]['also'].append(f"{it['tab']} row {it['row']}"); dups.append(nm); continue
    brand = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip(); brand = re.sub(r'\s+', ' ', brand)
    m = re.search(r'\((.*?)\)', nm); hint = f" User's hint in brackets: {m.group(1)}." if m and m.group(1).lower() != 'publ' else ''
    data = '; '.join(f"{lab}: {str(sh.get(col))[:320]}" for col, lab in FIELDS if sh.get(col) not in (None, '', 'None'))
    sector = sh.get('Sector / Industry') or ''
    p = prior[it['tab'] + '|' + str(it['row'])]
    pt = ''
    if p['prior']:
        f, b = p['prior'][0].split(' :: ')
        pt = f"{R}{f} (brand field there: '{b}')"
    o = {'order': len(out), 'tab': (f"{it['tab']} - {sector.split(':')[0]}" if it['tab'].startswith('Sheet') and sector else it['tab']), 'src_tab': it['tab'], 'src_row': it['row'], 'user_name': nm, 'brand': brand, 'country': str(sh.get('Headquarters – City and country') or ''),
         'mark': it['mark'], 'also': [],
         'note': f"User sheet 'F1-New-Brands-Research-Only-2' (30 Nov 2026), tab {it['tab']}. User wrote the name as: '{nm}'.{hint} {'The sheet says this is a PRIVATE company (not listed).' if 'private' in str(sh.get('Stock Ticker / Exchange') or '').lower() else 'The sheet says this company is listed.'} SHEET DATA (the user's own research; treat as leads to verify, not as facts): {data}",
         'prior_template': pt}
    seen[k] = o; out.append(o)
json.dump(out, open('nr/items.json', 'w'), indent=1, ensure_ascii=False)
os.makedirs('nr/chunks', exist_ok=True)
N = 10; nch = 0
for c in range(0, len(out), N):
    json.dump(out[c:c + N], open(f'nr/chunks/nr_{nch:03d}.json', 'w'), indent=1, ensure_ascii=False); nch += 1
print('unique', len(out), 'dups dropped', dups, 'chunks', nch, 'with prior', sum(bool(o['prior_template']) for o in out))
print(max(len(o['note']) for o in out), sum(len(o['note']) for o in out) // len(out))
