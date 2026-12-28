"""qh.py <first h number> <number of files> [--tier1 | --all] [--min-like N]      (venv python, -I; run from anywhere)
Queues the next names for research after discovery runs: calls queue.py on the whole register (every stream: sweeps, Clay, earlier
discoveries; names already in a queue file are skipped), writes in_hNN.jsonl (80 names each), a prompt for each, and puts the new
keys at the head of batches/b03/pending.txt, alternating with the discovery tasks still waiting, ahead of the older r / g files.
Default: names with a figure at or above a standard threshold (--tier0). --tier1: also the exceptional band and sourced names."""
import os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bd = os.path.join(H, 'batches', 'b03')
start, count = int(sys.argv[1]), int(sys.argv[2]); flag = '--tier1' if '--tier1' in sys.argv else '--all' if '--all' in sys.argv else '--tier0'   # --all (28 Dec 2026, once tier 0 and 1 were used up): every unresearched name, tier 2 included
ML = ['--min-like', sys.argv[sys.argv.index('--min-like') + 1]] if '--min-like' in sys.argv else []   # tier 1 and 2 names only at or above this likelihood
r = subprocess.run([sys.executable, '-I', os.path.join(H, 'queue.py'), 'b03', '80', str(count), str(start), 'h', flag] + ML, capture_output=True, text=True)
print('\n'.join(l[:230] for l in r.stdout.splitlines() if not l.startswith('in_h') or l.startswith(f'in_h{start:02d}'))); print(r.stderr[-600:])
T = open(os.path.join(bd, 'prompts', 'h11_queue.txt'), encoding='utf-8').read()
a = "companies the user asked about by name and that no research stream had found, each with the figure found on an investor or company page on the day the user asked; confirm the figure, check that each is unlisted and read its news page"
assert a in T and 'WebSearch limit: 0 (WebFetch only)' in T
T = T.replace(a, "companies found by the discovery sweeps, Clay searches, the Crunchbase cross-check of 1 Dec 2026 and earlier discovery runs that nobody has researched, each with the figure and source its lead gave (a Clay or Crunchbase figure is a database row: it counts for nothing until a company, investor, registry or publication page states it; do not fetch crunchbase.com pages, the row came through the user's own Crunchbase connection; for such a lead write discovery_source 'Crunchbase cross-check'); confirm ownership, listing status and the figure on independent pages, and read the news page").replace('WebSearch limit: 0 (WebFetch only)', 'WebSearch limit: 6, for companies whose own pages will not open or whose figure needs a second source (WebFetch for the rest)')
ACCESS_ADD = "\nACCESS, added 30 Nov 2026 09:10 UTC (tightens the rule above, never loosens it): never fetch a search engine's results page (google.com/search, bing.com/search, duckduckgo and the like) with WebFetch or curl: searching is done with the WebSearch tool only, within its limit. Before you open a company's own site, read the lead's note: a site named there as refused (403, bot check, challenge page) stays off limits for you too, by any tool. If WebFetch's own site safety check fails or is rate-limited for a site, that is not a go-ahead: try WebFetch again later and, if it still fails, leave the site; do not read it with curl instead (added 30 Nov 2026 09:45 UTC). An HTTP 429 (too many requests) is a refusal too: do not read that site with another tool or agent string (added 30 Nov 2026 09:55 UTC).\n"   # added 30 Nov 2026 after two researchers fetched a search engine's results page and a fact checker requested a site that had refused
new = []
for n in range(start, start + count):
    if not os.path.exists(os.path.join(bd, f'in_h{n:02d}.jsonl')): break
    k = f'h{n:02d}_queue'; open(os.path.join(bd, 'prompts', k + '.txt'), 'w', encoding='utf-8').write(T.replace('h11', f'h{n:02d}').rstrip('\n') + '\n' + ACCESS_ADD); new.append(k)
pp = os.path.join(bd, 'pending.txt'); pend = [l.strip() for l in open(pp) if l.strip()]
isq = lambda x: re.match(r'^[rgeh]\d\d+_queue$', x) or x.startswith('clay_i')
disc = [x for x in pend if not isq(x)]; rest = [x for x in pend if isq(x)]; head = []
while new or disc:
    if new: head.append(new.pop(0))
    if disc: head.append(disc.pop(0))
open(pp, 'w').write('\n'.join(head + rest) + '\n')
print('pending now', len(head) + len(rest), '| head:', head[:8])
