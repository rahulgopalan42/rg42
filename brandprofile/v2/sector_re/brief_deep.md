# Brief: deep research on named luxury real estate developers (round 2, 1 December 2026)

Today is 1 December 2026. The user sells Formula 1 sponsorship (SPORTFIVE) and asked: "Draft at least the top 75 luxury real estate
developers, residential and commercial, each, across different markets, public and private ... do a very deep research and give me
the most qualified prospects that would be a good fit for Formula One based on the parameters that were shared, and of course for
real estate."

A first pass today was too thin (Wikipedia infobox figures, news pages unread). You get a SHORT list of named developers and you
research each one properly. There is no time limit and no token limit: do not hand back early.

Work from `/home/user/rg42/brandprofile`. Python: `/tmp/claude-0/-home-user-rg42/f658b5c3-a5ae-5398-b208-f286520b1971/scratchpad/venv/bin/python -I`.
First read section 3 (qualification routes, money rules) and section 4 (the JSON record; what `fit`, `signals` and `access` mean)
of `v2/brief_discovery.md`. This brief overrides it where they differ.

## Your files (all in `v2/sector_re/`; KEY is in your task, SHORT is KEY without the leading `d_`)
- INPUT `din_<KEY>.jsonl`: your developers. Each line: `name`, hints written from general knowledge (LEADS ONLY: confirm everything),
  `check` (duplicate check against the user's sheets and the Formula 1 partner roster), `have_public` (a row of the user's
  public-company workbook built from market data in November: check it is the same company), and `existing_record` (a first-pass
  record of today or the November research record). Start from the existing record: keep facts whose source you can open or that
  come from a filing; re-check anything thin; replace Wikipedia-only figures with the primary page where one exists.
- MAIN `<KEY>.jsonl`: one deep record per developer (append each as you finish it).
- LEFT `dleft_<SHORT>.jsonl`: a developer that should NOT be on the list after you looked: `{"name": "", "country": "", "reason": "", "source": ""}`.
  Reasons: not a developer; not luxury or prime; no financial route can be shown (say what you tried); in default; Russian or
  Belarusian owned or sanctioned; merged into <name>.
- F1 `df1_<SHORT>.jsonl`: a developer with a CURRENT Formula 1 deal (championship, team or Grand Prix, on a page you opened):
  `{"name": "", "country": "", "deal": "", "since": "", "source": ""}`. Not a prospect: no MAIN record. An ENDED deal goes in the
  MAIN record under `motorsport_links`.
- NOTES `dnotes_<SHORT>.txt`: pages used, sites that refused, what could not be confirmed.

## For EVERY developer open, in this session
a. its own site: about page and projects or portfolio page (flagship projects, price positioning, brand partners);
b. the source of its latest financial figure: results release, annual report, investor page, registry filing (for example UK
   Companies House accounts) or a named business publication. Latest financial year (FY2025 or FY2025-26 where published). A figure
   older than FY2024 must be refreshed or flagged in `outstanding`. For a listed company the `have_public` row gives revenue and
   market value from market-data pages: you may use them (kind "reported", source as the row states), and add what the company's
   own results page says;
c. its news, press or media page (or recent coverage found with a search): dated `signals` since December 2024; then
   `"signals_checked": "yes"`;
d. sponsorships: its own partnership or sponsorship news, or one search "<company> sponsor OR sponsorship OR official partner".
   Sports, events, arts, cars: every paid sponsorship with the rights holder and the page;
e. leadership page: the job titles that would own a sponsorship decision (titles only, never personal contact details);
f. one independent page on its luxury or prime standing (ranking, award, branded-residence report, business press).
An important private developer with no published accounts is NOT dropped: qualify it on Route C (two independent, sourced indicators
of scale: portfolio value or size, units or square metres built and in the pipeline, staff, a published ranking, named landmark
assets, a sourced sales total) or on a named publication's estimate (kind "estimated"). Contracted or pre-sales value is not revenue:
put it in `alt_indicators`. If a page fails, use another public source for the same fact; a refusal stays final for that site.

## The record (MAIN)
The record of `v2/brief_discovery.md` section 4 with `"sector": "Real Estate"`, plus:

    "re_segment": "residential|commercial|mixed-use",
    "re_luxury": [{"evidence": "", "source": "url"}],          // REQUIRED, from a page: price point, prime address, branded residences, awards, rankings
    "flagship_projects": "",                                    // up to five named projects, with city
    "branded_partners": "",                                     // hotel, fashion or CAR brands on its buildings, only if a page says so
    "motorsport_links": "",                                     // any Formula 1, motorsport or car-brand tie, past or present, with the page; "" if none found
    "listing": {"status": "listed|private|state-owned|subsidiary of listed group", "ticker": "", "exchange": "", "market_cap_usd_m": null, "market_cap_date": "", "source": ""},
    "check": "",                                                // from INPUT, or from `<python> v2/check.py "Name | site.com"`
    "depth": "deep", "refreshed": "2026-12-01"

- `fin`: revenue for the latest financial year first; ebitda or net_income when the same page gives it. `kind`: "reported" (the
  company, a filing, a regulator or its investor states it) or "estimated" (a named publication's estimate). A figure you saw only
  in a search-result summary is NOT read on a page: open the page, or mark it `kind: "estimated"` with
  `source: "search snippet of <url>"`. Never work a figure out yourself.
- Money: the fixed rates of brief_discovery section 3, plus these fixed rates for this project: HKD 0.128, TWD 0.031, MYR 0.22,
  THB 0.029, IDR 0.000062, PHP 0.0172, VND 0.000039, EGP 0.020, QAR 0.2747, KWD 3.25, BHD 2.65, OMR 2.60, ILS 0.27, NZD 0.60,
  CLP 0.00105, COP 0.00024, PEN 0.27, MAD 0.10. For any other currency use a USD figure the same page gives. Keep `value_orig`.
- `ownership_type` and `parent_*`: who owns it, on a page. Listed company: `"ownership_type": "listed company"`. State-owned: record
  the state backing in `parent_backing` with the page.
- Route: unlisted company A, B or C (brief_discovery section 3). Listed company: reported revenue of USD 150M+ or a market value of
  USD 1B+ (market value goes in `listing`).
- `fit` (0 to 3 each) and `fit_rationale` (15 to 35 words, specific to THIS developer): who buys or rents from it, in which Grand
  Prix countries, whether it sells abroad, whether race hospitality would help it host buyers, brokers, tenants and investors,
  whether it already works with car or luxury brands. Never "F1 gives global exposure". Rate on what the company is, not on how
  much press it has; do not inflate.
- `category_conflict`: the current Formula 1 real estate partners you found on team or race pages, or "none found".
- `distress`, `compliance`: defaults, restructurings, fraud cases, sanctions, with the page.
- `sources`: every page you used. `conf`: high, medium or low. `outstanding`: what is still unverified.

## Hard rules
1. Never write a fact from memory. Figures, owners, projects, brand partners, sponsorships and signals need a page you opened in
   this session. `""` or `null` is fine; a wrong fact is not. Do not invent sources.
2. ACCESS (overrides everything): public pages only, with your normal declared user agent. A 403, a bot challenge, a login or pay
   wall, a robots refusal, an HTTP 429 or a refusal by this session's permission check is FINAL for that site: do not change the
   user agent to look like a browser, do not add cookies or headers to pass a check, do not use a private data feed or API the page
   calls, a cache, a mirror or a proxy to reach the same content. A failed or rate-limited WebFetch safety check is not a go-ahead
   to read the site with curl. Never fetch a search engine's results page with WebFetch or curl: searching is done with the
   WebSearch tool only. Never send a browser user-agent string with curl, wget or a script. A site that the existing record's notes
   name as refused stays off limits. Record refusals in NOTES and use another public source. A result obtained by working around a
   refusal is thrown away.
3. No Apollo, Clay, Crunchbase or contact databases. No personal contact details.
4. WebSearch: at most the number in your task, in total. If a search is refused, stop searching. WebFetch is not limited.
5. Write only your own four files. Do not run git. Do not edit scripts, briefs or other files. Append to MAIN one record at a time.
   At the end check every line parses as JSON and no company is in MAIN twice.
6. Do not hand back until every developer in your INPUT is in MAIN (with a to f done), LEFT or F1.
   Final report: under 120 words: counts, the strongest names, what could not be confirmed.
