"""radar.py <out.xlsx>      (venv python, -I)
Under-the-radar watch list (8 Dec 2026, the user: "Are there any companies that we've missed that could be the next big
companies that are flying under the radar maybe due to the parameters being set etc?"). The parameters are NOT changed: this is
a separate list for the user's decision.
  Researched - Just Below: companies the research profiled whose page-stated equity funding, revenue, ARR or valuation sits under
      the line (and under the exceptional band that would have let them in), ranked by a momentum score: how recent the figure is,
      how close to the line, confirmed 2025-26 signals (rounds, new markets, contracts, hires), sector fit and reach.
  Leads - Not Yet Researched: register leads with a 2025-26 figure in the same bands that the queue never took (it takes only
      leads at or above a line). Leads, not facts.
  Parameter Effect: how many companies each lower line would add (researched / leads).
Holds (hold_extra.txt), the user's two sheets (user_sheets.json) and current F1 partners stay out."""
import json, os, re, sys
from collections import Counter
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import build as B
from register import norm
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
LINE = {'equity_funding': (100, 75, 'total equity funding USD 100M (USD 75M with supporting evidence)'),
        'revenue': (150, 75, 'annual revenue USD 150M (USD 75M with supporting evidence)'),
        'arr': (50, None, 'ARR USD 50M'),
        'valuation': (1000, 500, 'valuation USD 1B (USD 500M with supporting evidence)')}
FLOOR = {'equity_funding': 25, 'revenue': 40, 'arr': 10, 'valuation': 250}
LABEL = {'equity_funding': 'Equity raised', 'revenue': 'Revenue', 'arr': 'ARR', 'valuation': 'Valuation'}
REACH = {'Global': 10, 'International': 8, 'Regional': 4, 'Domestic': 1}
clean = B.clean
def yr(s):
    m = re.findall(r'(20\d\d)', str(s)); return max(int(x) for x in m) if m else 0
def held_names():
    out = set()
    for l in open(os.path.join(H, 'hold_extra.txt'), encoding='utf-8'):
        if l.strip() and not l.startswith('#'): out.add(norm(l.split('|')[0].strip()))
    try:
        for x in json.load(open(os.path.join(H, 'user_removed_applied.json'), encoding='utf-8')): out.add(norm(x[0] if isinstance(x, list) else x))
    except Exception: pass
    return out
def money(v): return f'USD {v / 1000:,.2f}B' if v >= 1000 else f'USD {v:,.0f}M'
PART = re.compile(r'(?i)\bQ[1-4]\b|\bH[12]\b|half|quarter|nine months|\b9M\b|\b6M\b|months? to|projection|forecast|guidance|target|expected|run[- ]rate')
PARTYEAR = []
def researched(D, W, HOLD):
    rows = []
    for d in W:
        if norm(clean(d['name'])) in HOLD: continue
        M = d['A']['M']; best = None
        for m, (line, exc, _) in LINE.items():
            if m not in M: continue
            v = M[m][0]
            if not (FLOOR[m] <= v < (exc or line)): continue
            close = v / line
            if best is None or close > best[1]: best = (m, close, v, M[m][1], M[m][3])
        if not best: continue
        m, close, v, period, src = best
        if m in ('revenue', 'arr') and PART.search(str(period)):                                       # a quarter, half-year or projection: the full year may be above the line
            PARTYEAR.append([clean(d['name']), clean(d.get('hq_country')), d.get('sector'), f"{LABEL[m]} {money(v)} ({period})", src, clean(d.get('desc'))]); continue
        sig = [s for s in (d.get('signals') or []) if isinstance(s, dict) and clean(s.get('status')).lower() == 'confirmed' and yr(s.get('date')) >= 2025]
        fy = yr(period); rec = 30 if fy >= 2026 else 20 if fy >= 2025 else 8 if fy >= 2024 else 0
        if not rec and any(yr(s.get('date')) >= 2026 for s in sig): rec = 15
        if rec == 0 and not sig: continue                                  # nothing recent: not a rising company on the evidence found
        reach = clean(d.get('reach')).title()
        score = rec + 20 * min(1, close) + 5 * min(4, len(sig)) + 1.5 * float(d['A'].get('fit') or 0) + REACH.get(reach, 2)
        flags = []
        if clean(d.get('distress')): score -= 20; flags.append('distress: ' + clean(d.get('distress'))[:120])
        if clean(d.get('parent_listed')).lower() == 'listed': flags.append('parent listed: ' + clean(d.get('parent_ultimate')))
        if m == 'equity_funding' and not re.search(r'(?i)\bto\b|cumulative|total|since|rounds|-\s*20\d\d|20\d\d\s*-\s*20\d\d', str(period) + ' ' + str(M[m][1])):
            flags.append('the figure may be one round, not the total raised: check before relying on it')
        why = f"{LABEL[m]} {money(v)} ({period or 'date not stated'}): under the line of {LINE[m][2]}"
        rows.append(dict(score=round(score, 1), name=clean(d['name']), hq=', '.join(x for x in (clean(d.get('hq_city')), clean(d.get('hq_country'))) if x), sector=d.get('sector'),
                         desc=clean(d.get('desc')), figure=why, src=src, line=LINE[m][2], metric=m, value=v,
                         signals='; '.join(f"{clean(s.get('date'))}: {clean(s.get('what'))} ({clean(s.get('source'))})" for s in sig[:5]),
                         reach=reach or 'not stated', owner=' / '.join(x for x in (clean(d.get('ownership_type')), clean(d.get('parent_ultimate'))) if x), flags='; '.join(flags),
                         web=clean(d.get('website'))))
    rows.sort(key=lambda r: -r['score']); return rows
def leads(D, HOLD):
    recs = {norm(clean(d['name'])) for d in D['recs']}; out = {}
    for d in D['disc']:
        k = norm(clean(d.get('name')))
        if not k or k in recs or k in HOLD or k in out: continue
        chk = clean(d.get('check')).upper()
        if chk and not chk.startswith('NEW'): continue
        m = clean(d.get('metric')).lower()
        try: v = float(d.get('usd_m'))
        except Exception: continue
        if m not in LINE or not (FLOOR[m] <= v < (LINE[m][1] or LINE[m][0])): continue
        y = yr(d.get('figure_date') or d.get('figure') or '')
        if y < 2025: continue
        src = clean(d.get('source'))
        if re.search(r'(?i)crunchbase|clay|zoominfo|rankings\.statista|tech\.eu/api|inc\.com/inc5000', src): continue       # database rows and held feeds are not leads here
        out[k] = dict(name=clean(d.get('name')), country=clean(d.get('hq_country')), sector=clean(d.get('sector')), figure=clean(d.get('figure')), metric=m, value=v,
                      date=clean(d.get('figure_date')) or str(y), src=src, investors=clean(d.get('investors')), found=clean(d.get('_cluster')), desc=clean(d.get('desc')),
                      rank=(y, v / LINE[m][0]))
    return sorted(out.values(), key=lambda r: (-r['rank'][0], -r['rank'][1]))
def effect(R, L):
    rows = []
    for m, lines in (('equity_funding', (50, 25)), ('revenue', (50,)), ('valuation', (250,)), ('arr', (25, 10))):      # the exceptional bands already let companies in down to 75M / 75M / 500M
        for ln in lines:
            a = sum(1 for r in R if r['metric'] == m and r['value'] >= ln); b = sum(1 for r in L if r['metric'] == m and r['value'] >= ln)
            rows.append([LINE[m][2], f'USD {ln}M' if ln < 1000 else f'USD {ln / 1000:g}B', a, b])
    return rows
def sheet(wb, title, head, rows, width):
    ws = wb.create_sheet(title); ws.append(head)
    for r in rows: ws.append(r)
    fill = PatternFill('solid', fgColor='1F3864'); wrap = Alignment(wrap_text=True, vertical='top')
    for j, w in enumerate(width, 1):
        ws.column_dimensions[get_column_letter(j)].width = w; c = ws.cell(1, j); c.font = Font(bold=True, color='FFFFFF'); c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical='center')
    for i in range(2, len(rows) + 2):
        for j in range(1, len(head) + 1): ws.cell(i, j).alignment = wrap
    ws.freeze_panes = 'B2'; ws.auto_filter.ref = f'A1:{get_column_letter(len(head))}{max(2, len(rows) + 1)}'
    return ws
def main(out):
    D = B.load(None); Q, W, I, tab = B.classify(D['recs']); HOLD = held_names()
    R = researched(D, W, HOLD); L = leads(D, HOLD); E = effect(R, L)
    wb = Workbook(); sm = wb.active; sm.title = 'Summary'
    for line in (['Under the radar, 8 Dec 2026: companies just below your financial lines, for your decision (the parameters are unchanged)'], [],
                 ['Researched - Just Below: profiled by the research, a page-stated figure under the line and under the exceptional band, with something recent (a 2025-26 figure or a confirmed 2025-26 signal)', len(R)],
                 ['Leads - Not Yet Researched: register leads with a 2025-26 figure in the same bands; the queue takes only leads at or above a line', len(L)],
                 ['Check - Part-Year Figures: the only figure found is a quarter, a half-year or a projection, so the full year may already be above the line (possible misses of the list itself)', len(PARTYEAR)], [],
                 ['How the momentum score is made (0-100): how recent the figure is (up to 30), how close to the line (up to 20), confirmed 2025-26 signals such as rounds, new markets, contracts and senior hires (up to 20), sector fit for F1 (up to 15), reach (up to 10); minus 20 for financial distress. It orders the list; it is not a qualification.'],
                 ['These companies are on the Verification Required tab of the new-brands file (no route met) or not researched at all. None is on your master, your two shared sheets, the compliance holds or the F1 partner rosters.']):
        sm.append(line)
    sm.column_dimensions['A'].width = 120; sm.column_dimensions['B'].width = 12; sm['A1'].font = Font(bold=True)
    for r in sm.iter_rows():
        for c in r: c.alignment = Alignment(wrap_text=True, vertical='top')
    sheet(wb, 'Researched - Just Below', ['Company Name', 'Headquarters', 'Sector', 'What It Does', 'The Figure Under the Line', 'Figure Source', 'Confirmed Signals 2025-26 (newest first in the record)', 'Reach', 'Ownership', 'Caution', 'Momentum Score', 'Website'],
          [[r['name'], r['hq'], r['sector'], r['desc'], r['figure'], r['src'], r['signals'] or 'none recorded', r['reach'], r['owner'], r['flags'], r['score'], r['web']] for r in R],
          [30, 22, 24, 50, 50, 40, 70, 12, 30, 30, 10, 26])
    sheet(wb, 'Leads - Not Yet Researched', ['Company Name', 'Country', 'Sector', 'Figure on the Source Page', 'Date', 'Source', 'Investors Named', 'Found By (sweep)', 'Description'],
          [[r['name'], r['country'], r['sector'], r['figure'], r['date'], r['src'], r['investors'], r['found'], r['desc']] for r in L],
          [30, 16, 24, 50, 12, 40, 36, 22, 50])
    sheet(wb, 'Check - Part-Year Figures', ['Company Name', 'Country', 'Sector', 'The Only Figure Found', 'Source', 'What It Does'], PARTYEAR, [30, 16, 24, 50, 40, 50])
    sheet(wb, 'Parameter Effect', ['Line', 'If lowered to', 'Researched companies it would add', 'Unresearched leads it would add'], E, [70, 16, 18, 18])
    wb.save(out)
    print('researched just below', len(R), '| leads', len(L), '| part-year', len(PARTYEAR), '|', out)
    for p in PARTYEAR: print('  PART', p[0], '|', p[3])
    print('by metric', Counter(r['metric'] for r in R), '| leads', Counter(r['metric'] for r in L))
    for r in R[:40]: print(f"  {r['score']:5} | {r['name'][:34]:34} | {r['sector'][:22]:22} | {r['figure'][:70]} | {r['reach']} | {r['flags'][:40]}")
    for e in E: print('  effect', e)
if __name__ == '__main__': main(sys.argv[1])
