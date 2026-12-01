"""Usage: cblead.py [--write]      (venv python, -I; run cbcheck.py --write on each file first)
Prepares the Crunchbase cross-check rows (discovery/crunchbase/cb_*.jsonl) as leads for the register (1 Dec 2026).
Crunchbase is a validation source only: a row is a lead, its figure is a database row that counts for nothing until a page states it.
Adds to every row the fields the register reads (funding_total_usd, valuation_usd, last_round, revenue_estimate) and, for rows no
stream had (where = MISS, possible, older sheet, set aside), `cb_guess`: a guess FROM THE NAME ONLY at what the row is, used to
order the queue, never to remove a row:
  ''                      a company to research
  'institution: ...'      a university, hospital, public body or foundation by its name (non-profits and public bodies are an open question)
  'unit of ...'           the leading words are a listed company, an F1 partner or a master name (HSBC UK, Toyota Motor North America):
                          a same-brand unit of a listed parent is not a separate prospect; one with its own brand is.
                          Only for the revenue searches: Crunchbase puts a group's revenue estimate on its units, so about half
                          of those rows are units, universities or public bodies. In the funding searches the guess was wrong
                          for most rows (Mission Bio is not MISSION), so it is not made there.
Prints the counts; --write stores the fields."""
import collections, glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import check as C
from register import norm
INST = re.compile(r"(?i)\b(universit\w+|college|school|schools|hospital|hospitals|health system|medical cent(er|re)|government|ministry|department of|city of|state of|county|council|municipal\w*|commission|united nations|air force|army|navy|foundation|church|diocese|museum|librar(y|ies)|world bank|programme|pension plan|retirement system)\b")
GENERIC = set('american national first general global united china india new royal pacific atlantic delta alpha apex summit premier advanced standard universal international central southern northern eastern western capital liberty pioneer phoenix titan mercury apollo'
              ' world power energy green blue red black white gold silver smart digital data cloud prime star sun sky ocean river mountain eagle lion tiger union allied alliance group holdings the big great grand super ultra micro macro'
              ' north south east west europe asia africa america british french german italian spanish japanese korean chinese indian canadian australian nordic swiss dutch city state federal bank banco insurance life health care'
              ' home food foods auto motor motors air aero space tech technologies systems solutions services partners industries medical pharma bio one two three four five six seven eight nine ten open clear bright true pure core'.split())
LAB = {'listed': 'a listed company', 'f1': 'an F1 partner', 'dup': 'a master or delivered name'}
REVTXT = {'r_10000000': 'USD 10bn+', 'r_01000000': 'USD 1bn to 10bn', 'r_00500000': 'USD 500M to 1bn', 'r_00100000': 'USD 100M to 500M'}
OPEN = ('MISS', 'possible', 'older sheet', 'set aside')

def guess(name, units=True):
    m = INST.search(name)
    if m: return 'institution: ' + m.group(0).lower()
    if not units: return ''                 # venture-funded rows: a shared first word (Mission Bio, Hexagon Bio) is not a parent; the unit guess was wrong for most of them
    w = re.split(r'\s+', name.strip())
    for i in range(len(w) - 1, 0, -1):
        pre = ' '.join(w[:i]).strip(' ,&-'); k = norm(pre)
        if len(k) < 4 or (i == 1 and (len(k) < 5 or pre.lower() in GENERIC)): continue
        st, disp, src, hits = C.lookup(pre)
        if st in LAB: return f'unit of {disp} ({LAB[st]})'
    return ''

def main(write):
    tot = collections.OrderedDict()
    for p in sorted(glob.glob(os.path.join(H, 'discovery', 'crunchbase', 'cb_*.jsonl'))):
        R = [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]; c = collections.Counter()
        for d in R:
            if d.get('equity_funding_usd_m') is not None: d['funding_total_usd'] = round(d['equity_funding_usd_m'] * 1e6)
            if d.get('valuation_usd_m') is not None: d['valuation_usd'] = round(d['valuation_usd_m'] * 1e6)
            if d.get('last_round_usd_m') is not None: d['last_round'] = f"USD {d['last_round_usd_m']:,.0f}M" + (f" on {d['last_funding_at']}" if d.get('last_funding_at') else '')
            if 'revenue' in os.path.basename(p): d['revenue_estimate'] = 'USD 10bn+' if '10bn' in os.path.basename(p) else 'USD 1bn to 10bn'
            if d.get('where') in OPEN:
                d['cb_guess'] = guess(str(d['name']), 'revenue' in os.path.basename(p)); c[(d['where'], d['cb_guess'].split(':')[0].split(' of ')[0] or 'company to research')] += 1
            else: d.pop('cb_guess', None)
        tot[os.path.basename(p)[:-6]] = (len(R), c)
        if write:
            with open(p, 'w', encoding='utf-8') as f:
                for d in R: f.write(json.dumps(d, ensure_ascii=False) + '\n')
    for k, (n, c) in tot.items():
        print(k, '| rows', n, '| not held by the research', sum(c.values()))
        for w in OPEN:
            x = {g: v for (ww, g), v in c.items() if ww == w}
            if x: print(f'    {w:12}', dict(sorted(x.items(), key=lambda t: -t[1])))
    print('companies to research, all files:', sum(v for n, c in tot.values() for (w, g), v in c.items() if g == 'company to research'))

if __name__ == '__main__':
    main('--write' in sys.argv)
