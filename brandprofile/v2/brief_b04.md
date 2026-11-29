# Brief (fourth instruction, 29 November 2026): discovery that depends on no single database

Today is 29 November 2026. Work from `/home/user/rg42/brandprofile`.
Python: `/tmp/claude-0/-home-user-rg42/f658b5c3-a5ae-5398-b208-f286520b1971/scratchpad/venv/bin/python -I`.
The user's words are in `v2/INSTRUCTION-NO-CRUNCHBASE-DEPENDENCY.md`: read sections 1 to 5 and 10 to 12 of it once.
This brief OVERRIDES anything in an older brief or task line that conflicts with it.

Why: Atera (Israel, IT management software, about USD 102M of equity raised, valued at about USD 500M) meets the funding
threshold and was in no register. Earlier sector tasks were told to leave venture start-ups to the Crunchbase stream, Crunchbase
never ran, and the Clay searches asked only for revenue of USD 200M+ (Clay shows Atera at "10M-25M"). The user does not want any
group of companies to depend on one database or one stream again.

## Rules for every researcher from now on
1. Nothing is left to another stream. Assume Crunchbase does not exist and that nobody else will cover what you skip. Inside your
   scope cover every ownership type: venture-backed (whatever the valuation), bootstrapped, founder- and family-owned, private
   equity-backed, state-owned, co-operative, and commercially independent subsidiaries. Older wording such as "not venture
   start-ups", "outside the famous names", "outside the best-known names" or "outside the companies already researched" is
   WITHDRAWN: only `check.py` / `found.py` decides whether a company is already known. Never skip a name because it is famous.
2. Thresholds are unchanged and one is enough. Standard: total equity funding USD 100M+; revenue USD 150M+; ARR USD 50M+;
   EBITDA USD 20M+; valuation USD 1B+; acquisition or transaction value USD 1B+; AUM USD 5B+; substantial existing sponsorship
   spend; documented parent or state backing with a commercial mandate. Exceptional (needs supporting evidence, which you record):
   funding USD 75M to below 100M; revenue USD 75M to below 150M; valuation USD 500M to below 1B; acquisition below USD 1B where
   operating performance supports it. Alternative: two independent indicators of scale when figures are not published.
3. Funding. Cumulative equity funding counts with NO date limit: USD 120M raised over six rounds, the last one years ago, qualifies
   for discovery. Count equity only: not debt, venture debt, credit lines, project finance, grants, secondary share sales or an
   acquisition price. Use a total that a page states, or add the rounds yourself: list each round (date, amount, type) and never add
   a "total raised to date" on top of the rounds inside it. Say in `figure` which of the two it is, and give the date of the last
   round. Old funding lowers confidence and priority; it does not remove eligibility.
4. Say what kind of evidence each figure is: verified (company, regulator, registry, accounts, investor page), estimate (credible
   press or ranking estimate), indicator (staff, sites, fleet, countries), unverified (a database row or one weak source). A buying
   signal is confirmed (dated page) or inferred: never present an inference as confirmed.
5. A database row (Clay or any directory) is a lead, not a fact: confirm ownership, listing status and the figure on an independent
   page. A company missing from Clay or Crunchbase may still qualify; a company in a funding announcement does not qualify
   automatically.
6. If a source will not open, try two alternatives (company newsroom, investor page, registry, local-language press) before
   writing "unverified".
7. For every subsidiary name the immediate parent, the ultimate parent and whether the parent's shares trade.
8. Duplicates: check the name with its website, without its legal suffix, and under trading and former names. Regional entities,
   plants and alternative names of one company are one prospect.

## MODE sweep (keys v.., y.., k2x): list and portfolio sweeps. Breadth first.
1. Your task line names kinds of sources and starting points. They are a start, not the limit: add every comparable source you find
   (the next investor of that kind and region, the next ranking) and name them in NOTES. Do not stay with the best-known ones.
2. Open each source and take EVERY company on it, paging to the end. On a portfolio page take current and past ("exited",
   "realised") companies: many were sold to a private owner and still qualify.
3. `<python> -I v2/found.py "Name | site" ...` (50 names per call).
4. Every name answered NOT FOUND ANYWHERE gets one line in DISC `v2/batches/b03/disc_<KEY>.jsonl`. Add any figure the source gives,
   or that one quick look at the company's own site or newsroom gives. A name with no figure still goes in, with metric "none":
       {"name": "", "website": "", "hq_country": "", "sector": "<one sector name from brief_discovery.md section 6>", "subsector": "",
        "figure": "as stated, with currency and what it is", "metric": "equity_funding|revenue|arr|ebitda|valuation|acquisition_value|aum|sponsorship|parent_backing|employees|sites|none",
        "usd_m": null, "figure_date": "", "evidence": "verified|estimate|indicator|unverified",
        "ownership_hint": "venture-backed|bootstrapped|family-owned|private equity-backed|state-owned|subsidiary of listed group|subsidiary of private group|co-operative|other",
        "parent": "", "investors": "", "source": "url", "check": "NEW", "stage": "not researched", "why": "",
        "route_hint": "A funding|A revenue|A ARR|A EBITDA|A valuation|A acquisition|A AUM|A sponsorship|A backing|B funding|B revenue|B valuation|C indicators|none yet"}
   Append to the file after every source (a short Python heredoc); do not hold rows for later.
5. Do not write MAIN records: queue researchers do the research from your DISC file.
6. NOTES `v2/batches/b03/notes_<KEY>.txt`, one line per source in exactly this form:
   `SOURCE | <name and url> | companies on it: N | already known: N | listed, F1 partner or on the master: N | not found anywhere: N | of those with a qualifying figure: N`
   then: sources that would not open and what you tried instead; comparable sources you did not reach; and one paragraph on what
   kind of company this sweep kept finding that the earlier streams had missed.
7. Aim to check 400 or more companies. Keep scratch files in `v2/batches/b03/scratch_<first three characters of your KEY>/`; do not save
   whole web pages. Write only your own files. Never run git. No invented facts.
   Final report, under 120 words: sources opened, companies checked, not found anywhere, of those with a qualifying figure.

## MODE clay2 (keys clay_j..): Clay searches that do not depend on Clay's revenue bracket
Tools: ToolSearch `select:mcp__Clay__search-companies,mcp__Clay__load-more-search-results`. No enrichment tools, no widgets.
Clay cannot filter on funding, but every result row carries `total_funding_amount_range_usd`. So search by OTHER indicators (your
task line gives them: words in the description, staff numbers, staff growth, industry, country, hierarchy) with
`company_type in ("Privately Held", "Partnership", "Self Owned")`, and save every row in the `brief_clay.md` row format, putting
`total_funding_amount_range_usd` in "funding_range" and the query in "query". Never require a revenue bracket unless your task says so.
A query with more results than you can page is split by country, then by `company_size`, until each part can be paged to the end;
say in NOTES which parts were left unfinished. Page cap: 10 pages per run (corrected on 29 Nov: Clay rows are long and a first run ran out of room after 10 pages). Use the most selective query first, stop cleanly at 10 pages, and list in NOTES exactly which queries, countries and size bands remain so a follow-up run can take them. OUT `v2/discovery/clay/<KEY>.jsonl`, appended after every
page. Then `<python> -I v2/disc_check.py <OUT>`. NOTES `v2/discovery/clay/notes_<KEY>.txt`: each query, pages read, rows saved, whether
more remained, counts by funding range, counts by check status. Final report under 120 words.

## Queue researchers (keys h.., r.., g.., e..)
A company is never dropped because its own site refuses automated requests (555 were lost that way in batch 3): use the investor's page,
a registry, a press release or local press; if nothing opens, write it to WATCH with the lead's figure marked unverified and list it in
NOTES under 'no page'. Your INPUT line may carry the lead's own fields (`figure`, `evidence`, `investors`, `parent`, `clay_funding_range`,
`found_by`): they are leads to confirm, not facts.
Work as `brief_queue.md` and `brief_b03.md` say (including point 10: read the news page), plus rules 1 to 8 above. In the record use
the existing fields: a figure's `kind` is "reported" for verified and "estimated" for an estimate; operational indicators go in
`alt_indicators`; say "unverified" in `exception_note` when a figure rests on a database row or one weak source. For a company that
qualifies on funding, list the rounds or name the page that states the total, and give the date of the last round.

## Access rule (added 29 Nov 2026 20:42 UTC; it overrides anything else in this brief)
Public pages only, with your normal declared user agent. A 403, a bot challenge, a login or pay wall, a robots refusal or a refusal by
this session's permission check is FINAL for that site: do not change the user agent to look like a browser, do not add cookies or
headers to pass a check, do not use a private data feed or API the page calls, a cache, a mirror or a proxy to reach the same content.
Record the site as refused in your NOTES and use a different public source. A result obtained by working around a refusal is thrown away.
Never send a browser user-agent string (Chrome, Safari, Firefox, Edge) with curl, wget or a script, not even as a default in a helper:
use WebFetch, or curl with its default agent or with a string that says it is an automated research client.
