"""Usage: list_page.py <consolidated.xlsx> <out dir>      (venv python, -I)
Writes the new-brands list as a page that opens inside the Claude app (an Artifact), so the user needs no download:
  <out dir>/index.html   from tools/list_page.html (search, sector, priority and source filters, copy names)
  <out dir>/brands.json  one record per line: [name, headquarters, sector, priority, score, reach, status, source, template,
                         description, list (0 qualified, 1 verification required), position on its tab, tier (0 = Tier 1 ... 4 = Tier 5, 5 = none)]
The sector of a brand is the sector tab it sits on; a Verification Required row takes the sector named before the colon in
its Sector / Industry cell. Publish with the Artifact tool: file_path index.html, files {"brands.json": ...}, and the url of
the page already published (CHECKPOINT.md) so the user's link stays the same."""
import datetime, json, os, re, sys
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import public_format as P    # SHORT: full sector name -> the shorter name used on its tab

PRI = {'High': 0, 'Medium': 1, 'Watchlist': 2, 'Low': 3, 'To Verify': 4}
TIERS = ['Tier 1: USD 20M+', 'Tier 2: USD 8M to below 20M', 'Tier 3: USD 3M to below 8M', 'Tier 4: USD 1M to below 3M', 'Tier 5: below USD 1M', 'No tier yet (unverified)']
def tier(v):
    m = re.match(r'\s*Tier\s*([1-5])', str(v or '')); return int(m.group(1)) - 1 if m else 5

def main(xlsx, out):
    wb = openpyxl.load_workbook(xlsx, read_only=True); names = wb.sheetnames
    tabs = [n for n in names if re.match(r'\d\d ', n)]; sectors = [n[3:] for n in tabs]
    where = {}
    for i, t in enumerate(tabs):
        it = wb[t].iter_rows(values_only=True); next(it)
        for r in it:
            if r[0] is not None: where[r[0]] = i
    by_name = {s.lower(): i for i, s in enumerate(sectors)}
    for full, short in P.SHORT.items():
        if short.lower() in by_name: by_name[full.lower()] = by_name[short.lower()]
    status = []; recs = []; miss = []; nosec = []
    def add(tab, lst):
        it = wb[tab].iter_rows(values_only=True); h = next(it)
        assert h[0] == 'Company Name' and h[21].startswith('Priority Score') and h[22] == 'Qualification Status', h
        for k, r in enumerate(it, 1):
            if r[0] is None: continue
            sec = where.get(r[0]) if lst == 0 else by_name.get(str(r[5] or '').split(':')[0].strip().lower())
            if sec is None:
                (miss if lst == 0 else nosec).append(r[0]); sec = -1
            st = str(r[22] or '')
            if st not in status: status.append(st)
            score = r[21]; score = round(float(score), 1) if isinstance(score, (int, float)) or re.match(r'^\d+(\.\d+)?$', str(score or '')) else 0
            if score == int(score): score = int(score)
            recs.append([str(r[0]), str(r[1] or ''), sec, PRI[r[3]], score, str(r[13] or ''), status.index(st), 0 if str(r[23] or '').startswith('New research') else 1,
                         1 if str(r[25] or '').startswith('Yes') else 0, str(r[4] or ''), lst, k, tier(r[2])])
    add('All New Brands', 0); add('Verification Required', 1)
    if miss: raise SystemExit(f'{len(miss)} qualified brands sit on no sector tab: {miss[:5]}')
    if nosec: raise SystemExit(f'{len(nosec)} verification rows name a sector that has no tab: {nosec[:5]}')
    q = [r for r in recs if r[10] == 0]; v = [r for r in recs if r[10] == 1]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'brands.json'), 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in recs) + '\n]\n')
    here = os.path.dirname(os.path.abspath(__file__)); html = open(os.path.join(here, 'list_page.html'), encoding='utf-8').read()
    nnew = sum(1 for r in q if r[7] == 0); nold = len(q) - nnew
    split = (f'<b>{nnew:,}</b> were found by the new research and <b>{nold:,}</b> are from your older sheet, re-scored.' if nold else
             'All of them were found by the new research; brands on your Batch 2 and Wave 1 sheets and brands from your older sheet are not included.')
    built = datetime.datetime.fromtimestamp(os.path.getmtime(xlsx), datetime.timezone.utc); date = f'{built.day} {built:%b %Y}'
    for k, val in {'__NQ__': f'{len(q):,}', '__NV__': f'{len(v):,}', '__NS__': str(len(sectors)), '__SPLIT__': split, '__DATE__': date, '__TIERS__': json.dumps(TIERS), '__SECTORS__': json.dumps(sectors, ensure_ascii=False), '__STATUS__': json.dumps(status, ensure_ascii=False)}.items():
        html = html.replace(k, val)
    assert '__' not in re.sub(r'__proto__', '', html), 'a placeholder was left in the page'
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
    print('qualified', len(q), '| new research', sum(1 for r in q if r[7] == 0), '| older sheet', sum(1 for r in q if r[7] == 1), '| verification', len(v), '| sectors', len(sectors),
          '| template built', sum(r[8] for r in q), '| priority', [sum(1 for r in q if r[3] == i) for i in range(4)],
          '| verification rows with no sector match', len(nosec), '| brands.json', os.path.getsize(os.path.join(out, 'brands.json')), 'bytes')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
