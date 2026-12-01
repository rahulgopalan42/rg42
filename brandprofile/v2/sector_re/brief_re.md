# Brief: luxury real estate developers as Formula 1 sponsorship prospects (1 December 2026)

Today is 1 December 2026. The user sells Formula 1 sponsorship (SPORTFIVE). Their request, in their words: "Draft at least the top 75
luxury real estate developers, residential and commercial, each, across different markets, public and private ... do a very deep
research and give me the most qualified prospects that would be a good fit for Formula One based on the parameters that were shared,
and of course for real estate."

You research ONE market group (your KEY). Work from `/home/user/rg42/brandprofile`.
Python: `/tmp/claude-0/-home-user-rg42/f658b5c3-a5ae-5398-b208-f286520b1971/scratchpad/venv/bin/python -I`.
Read section 3 (qualification routes, money rules and fixed exchange rates) and section 4 (the JSON record and what `fit`, `signals`
and `access` mean) of `v2/brief_discovery.md` before you start. This brief overrides it where they differ.

## Your files (all in `v2/sector_re/`)
- IN `in_<KEY>.jsonl`: seed candidates, written from general knowledge as LEADS ONLY. A seed may be wrong, renamed, merged, listed,
  delisted or gone: confirm everything on a page. Each line has `check` (the result of the duplicate check against the user's sheets
  and the Formula 1 partner roster), `have_research` (a research record from November exists) and `have_public` (a row from the
  user's public-company workbooks, built from filings in November: check the row is the same company before you use it).
- HAVE `have_<KEY>.jsonl`: the full November research records for the seeds that have one. Start from them: keep their sourced facts,
  refresh what is stale (a figure older than FY2024: look for a newer one) and add the new fields below.
- MAIN `<KEY>.jsonl`: your output, one full JSON record per company (format below).
- LEFT `left_<KEY>.jsonl`: every seed or discovered name that is NOT in MAIN, one line: `{"name": "", "country": "", "reason": "", "source": ""}`.
  Reasons: not a developer; not luxury or prime; no financial route shown; distress or default; Russian or Belarusian owned or
  sanctioned; not confirmed on a page; merged into <name>; lower priority than those chosen (not researched).
- F1 `f1_<KEY>.jsonl`: developers that hold a CURRENT Formula 1 deal (championship, team or Grand Prix partner, on a page you
  opened): `{"name": "", "country": "", "deal": "", "since": "", "source": ""}`. They are not prospects and do not go in MAIN.
  A developer whose deal has ENDED goes in MAIN with the history in `motorsport_links`.
- NOTES `notes_<KEY>.txt`: sources used, sites that refused, what you could not confirm, names worth a later look.

## What counts
A luxury real estate developer: a company that develops property (to sell or to hold) and whose offer is luxury or prime: high-end
and branded residences, prime offices, luxury retail destinations, luxury resort or master-planned communities, landmark mixed-use.
A large diversified developer counts when it has a named luxury line or prime flagship assets that matter to it (say which).
Not counted: brokers and agencies, fund or REIT managers that do not develop, contractors with no development arm, mass-market or
affordable housing builders, logistics and data-centre developers.
"Residential and commercial, public and private": the user wants both kinds of asset and both kinds of ownership. Being on the
user's master or delivered earlier does NOT exclude a company here (this is a sector view): copy the `check` text into the record.

## What to deliver
1. Triage every seed with one look at its own site or a reliable page. Add developers the seeds missed: use local rankings (sales
   value, branded-residence reports, top-developer lists, luxury property awards, family-business rankings) in the local language.
   Run new names through `<python> v2/check.py "Name | site.com" ...` and keep the output as `check`.
2. Write FULL records for the 16 to 22 strongest companies in your market group, strongest first. Strongest = luxury or prime
   positioning proven on a page + a financial route met on a page + a concrete reason Formula 1 would help it sell. Keep a mix:
   residential and commercial or mixed-use, listed and unlisted (at least a third unlisted where the market has them). Do not pad:
   fewer good records beat weak ones, and do not lower a threshold to add a name.
3. Everything else goes to LEFT with a reason.

## The record (MAIN)
The record of `v2/brief_discovery.md` section 4, with `"sector": "Real Estate"`, plus these fields:

    "re_segment": "residential|commercial|mixed-use",          // what most of its development is
    "re_luxury": [{"evidence": "", "source": "url"}],          // REQUIRED, from a page: price point, prime address, branded residences, awards, ranking
    "flagship_projects": "",                                    // up to five named projects, with city
    "branded_partners": "",                                     // hotel, fashion or CAR brands on its buildings (Bugatti, Mercedes-Benz, Aston Martin, Porsche, Bentley, Lamborghini, Pagani, Armani, Ritz-Carlton ...), only if a page says so
    "motorsport_links": "",                                     // any Formula 1, motorsport or car-brand tie, past or present, with the page; "" if none found
    "listing": {"status": "listed|private|state-owned|subsidiary of listed group", "ticker": "", "exchange": "", "market_cap_usd_m": null, "market_cap_date": "", "source": ""},
    "check": "",                                                // from IN or check.py, unchanged
    "refreshed": "2026-12-01"

Rules for the usual fields:
- `fin`: revenue (or property sales recognised) for the latest financial year is the figure that matters; add ebitda or net_income
  when the same page gives it. Contracted or pre-sales value is NOT revenue: record it as `{"metric": "transaction_value", ...}` only
  if you explain it in `exception_note`, otherwise put it in `alt_indicators`. For a listed company you may take revenue, period and
  source from `have_public` (kind "reported"). Every figure needs the page it came from; `kind` is "reported" (the company, a filing,
  a regulator or its investor states it) or "estimated" (a named publication's estimate). Never work a figure out yourself.
- `ownership_type`, `parent_*`: who owns it, on a page. For a listed company use `"ownership_type": "listed company"`.
- Route for an unlisted company: A, B or C as in brief_discovery section 3. A listed company qualifies on reported revenue of
  USD 150M+ or a market value of USD 1B+ (put the market value in `listing`). State-owned developers: record the state backing in
  `parent_backing` with the page.
- `signals` (since December 2024, dated, with the page): new launches abroad, sales offices or roadshows in other countries, branded
  residence deals, IPO or bond plans, new owner or investor, new CMO or marketing head, big campaigns, new sponsorships.
- `sponsorships`: every sports or event sponsorship it pays for (football shirts, golf, tennis, cricket, sailing, motorsport), with
  the rights holder and the page. This is the strongest sign that a developer buys sponsorship: look for it on the news page.
- `fit` (0 to 3 each) and `fit_rationale` (15 to 35 words, specific): who buys from it (wealthy international buyers? in which Grand
  Prix countries?), whether it sells abroad, whether race hospitality would help it host buyers, brokers and investors, whether it
  already works with car or luxury brands. Never "F1 gives global exposure".
- `category_conflict`: name the current Formula 1 real estate partners you found on team or race pages (for example
  "potential: <developer> (<team>)"), or "none found".
- `access`: owner-led or not, structure, and the job titles that would own the decision (titles only, no personal contact details).
- `distress`, `compliance`: defaults, restructurings, fraud cases, sanctions, with the page. A developer in default goes to LEFT.
- `signals_checked`: "yes" once you have read its news or press page.
- `sources`: every page you used. `conf`: high, medium or low.

## Hard rules
1. Never write a fact from memory. Figures, owners, projects, brand partners, sponsorships and signals need a page you opened in
   this session. `""` or `null` is fine; a wrong fact is not. Do not invent sources.
2. ACCESS (overrides everything): public pages only, with your normal declared user agent. A 403, a bot challenge, a login or pay
   wall, a robots refusal, an HTTP 429 or a refusal by this session's permission check is FINAL for that site: do not change the
   user agent to look like a browser, do not add cookies or headers to pass a check, do not use a private data feed or API the page
   calls, a cache, a mirror or a proxy to reach the same content. A failed or rate-limited WebFetch safety check is not a go-ahead
   to read the site with curl. Never fetch a search engine's results page with WebFetch or curl: searching is done with the
   WebSearch tool only. Never send a browser user-agent string with curl, wget or a script. Record the site as refused in NOTES and
   use another public source. A result obtained by working around a refusal is thrown away.
3. No Apollo, no Clay, no Crunchbase, no contact databases. No personal contact details.
4. WebSearch: at most the number in your task, in total. If a search is refused, stop searching. WebFetch is not limited.
5. Write only your own four files. Do not run git. Do not edit scripts, briefs or other files. Append to MAIN as you go, one record
   at a time, so nothing is lost if you are stopped. At the end check that every line of your files parses as JSON and that no
   company is in MAIN twice.
6. Final report: under 120 words: counts (MAIN, LEFT, F1), the strongest five names, and the main gaps.

## Depth (added 1 Dec 2026, 13:00 UTC, after the first two hand-backs came in after three minutes with 9 and 14 records; it overrides the rest)
The user asked for VERY DEEP research. There is no time limit and no token limit on this task. A hand-back after a few minutes with
Wikipedia infobox figures, empty `signals` and unresearched seeds is not acceptable and will be sent back to you.
Do not hand back until ALL of these are true:
1. Every seed has been looked at on a page (its own site or another reliable page) and is in MAIN, F1 or LEFT with a real reason.
   "lower priority than those chosen (not researched)" is allowed only for names that are clearly not luxury or clearly small.
2. MAIN has at least 16 full records, unless your market group truly has fewer qualifying developers (then say so name by name in NOTES).
3. For EVERY company in MAIN you have opened, in this session:
   a. its own site: the about page and the projects or portfolio page (flagship projects, luxury positioning, brand partners);
   b. the source of its latest financial figure: the results release, annual report, investor page, registry filing or a named
      business publication. A Wikipedia infobox is a last resort: open the source it cites instead. A figure older than FY2024 must
      be refreshed or flagged in `outstanding`;
   c. its news, press or media page (or, failing that, recent coverage found with a search): dated `signals` since December 2024,
      new markets, launches, brand partnerships, leadership and marketing appointments; then `"signals_checked": "yes"`;
   d. a look for sponsorships: its own partnership or sponsorship news, or one search "<company> sponsor OR sponsorship OR partner";
   e. its leadership or management page for the job titles in `access.roles`.
4. Important private developers with no published accounts are NOT dropped: qualify them on Route C (two independent, sourced
   indicators of scale: portfolio value or size, completed and pipeline units or square metres, staff, a published ranking, named
   landmark assets, a sourced sales total) or on a named publication's estimate (kind "estimated"). Only when nothing at all can
   be sourced does such a company go to LEFT, with what you tried.
5. Use your WebSearch allowance: it is there for the private companies' figures, owners and sponsorships.
6. If a page fails (404, empty, refused), try another public source for the same fact (another page of the site if the site itself
   did not refuse, a news wire, a regulator, a registry, a business publication). A refusal stays final for that site.
Keep appending to MAIN as you go. Rewrite LEFT at the end so no company is in both files.
