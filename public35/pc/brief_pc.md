# Public check, 8 December 2026: listed companies the private research set aside

The user (an F1 partnerships seller) has two public-company lists: a master of 7,558 listed companies (15 Nov) and a list of
1,426 more under updated parameters (19 Nov), both screened from a pool of 24,554 listed companies. While researching private
companies in late November and early December, researchers set aside companies because their shares trade. Your input file holds
some of them that could not be matched to that pool. The task: find out which are genuinely new public prospects and profile them
in the format of the 19 Nov list. Today is 8 December 2026.

## For every line of your input file, in order

1. **Identify the listed company.** The input name may be a brand, a unit or an operating company of a listed group; the
   `research_note` says what an earlier researcher saw. Work out which entity's shares trade, on which exchange, under which
   ticker, and its country. Your own knowledge is fine for well-known companies; otherwise confirm on a page (the exchange's own
   page, the company's investor page, Wikipedia).
2. **Run the pool check** with that ticker, country and the listed company's name:
   `python3 -I /home/user/rg42/public35/inpool.py "<ticker>" "<country>" "<listed company name>"`
   If it prints `ON YOUR PUBLIC MASTER`, `ON THE 19 NOV LIST` or `IN THE POOL`, write the short line (status "on_list" or
   "in_pool", with what it printed) and go to the next company. If you think it should have matched (same company under a
   different ticker form or name), try once more with the other form; do not research it.
3. **Leave out**, with a short line and the reason: not listed after all (status "not_listed"; say what it is); delisted or
   taken private (status "delisted", with the date); Russian or Belarusian company or majority-owned from there (status
   "russia"); a fund, trust, SPAC or shell (status "not_operating"); shares quoted only over the counter (status "otc",
   e.g. Iran Fara Bourse, UPCoM, K-OTC: the user decides those, so still give the ticker).
4. **Otherwise research it** (status "new") and fill every field below.

## Fields for a "new" company (one JSON object per input line, JSON Lines, same order as the input)

```
{"input_name": "...", "status": "new|on_list|in_pool|not_listed|delisted|russia|not_operating|otc",
 "pool_check": "<what inpool.py printed>",
 "listed_name": "...", "ticker": "...", "exchange": "...", "country": "...", "listing_source": "<url that shows the shares trade>",
 "unit_note": "", // if the input name is a brand or unit: "the input name is <what> of <listed company>"
 "sector": "NN", "hq": "City, Country", "desc": "...", "reach": "Domestic|Regional|International|Global",
 "markets": "...", "rationale": "...", "rel": 1-5, "b2b": 1-5, "act": 1-5,
 "f1": "", "f1_source": "", "sports": "", "signals": "", "flags": "", "conf": "high|medium|low",
 "fin": {"currency": "...", "fy_end": "YYYY-MM-DD",
         "revenue": null, "revenue_prior": null, "pretax": null, "pretax_kind": "Pre-tax profit|Net income|Operating profit",
         "ebitda": null, "cash": null, "debt": null, "marketing": null, "marketing_kind": "",
         "mcap": null, "mcap_date": "", "usd_rate": null,
         "sources": ["<url for each figure>"], "note": ""},
 "notes": ""}
```

- `sector`, `hq`, `desc`, `reach`, `markets`, `rationale`, `rel`, `b2b`, `act`, `sports`, `signals`, `flags`, `conf`: exactly as
  defined in `/home/user/rg42/public35/enrich_brief.md` and `/home/user/rg42/public35/np_enrich_brief.md` (read both; sector codes
  01-50, FF and DD are there). Where those briefs say "from your own knowledge, no web search", this brief differs: read pages.
- `sports` and `signals`: only what a page shows, each item with its month or year and the page's address in brackets. Read the
  company's news or press page for signals from 2025-2026 (new CEO or marketing chief, rebrand, new markets, a sponsorship, a
  share sale, a major launch). "" if none found. Never guess.
- `f1`: a CURRENT (2025-2026) Formula 1 deal of the company, its parent, a subsidiary or one of its brands (championship, a team,
  a Grand Prix), with `f1_source`. Check against the roster in `enrich_brief.md`, `/home/user/rg42/brandprofile/v2/sector_net/
  f1_team_partners.jsonl`, `/home/user/rg42/brandprofile/v2/f1_gp_partners_2026.json` and `/home/user/rg42/brandprofile/v2/f1_extra.json`.
  An F1 link is flagged, not a reason to leave the company out.
- `fin`: figures in the company's own currency, in units (not thousands or millions), for the LATEST FULL financial year, each
  read on a page whose address is in `sources` (annual report, results release, the exchange's company page, or a financial data
  page such as stockanalysis.com or companiesmarketcap.com if it answers). `revenue_prior` is the year before (for growth).
  Banks and insurers: revenue = total operating income or net premiums, as the page gives it. `mcap`: market value on a dated
  page, with `mcap_date`. `usd_rate`: units of the currency per US dollar on or near that date, from a page, and name it in
  `note`. Never a quarter, half-year or nine-month figure as a year's figure; never a figure from a search summary only; null
  when no page states it.

## Rules

- ACCESS: public pages only, with WebFetch, or curl with its default user agent. Never send a browser user-agent string. A
  403, a bot challenge, a login or pay wall, a robots refusal, an HTTP 429, a failed or rate-limited safety check, or a refusal
  by this session's permission check is FINAL for that site: do not request it again by any tool, and do not use a data feed,
  API, site map, cache, mirror or proxy to reach the same content. A second address of the same company is not a way around a
  refusal. Never fetch a search engine's results page. Do not fetch crunchbase.com.
- WebSearch: at most 6 searches in total, only where no page you can name answers the question.
- No personal contact details. No databases (Apollo, Clay, Crunchbase, Lusha, ZoomInfo).
- Never invent a figure, ticker, owner, sponsorship or signal. Unknown is null or "".
- Write only your output file. Never run git. Do not edit any other file.

## Output

`/home/user/rg42/public35/pc/out_<KEY>.jsonl`, one line per input line, appended as you go (so work survives a stop). If the
file already has lines when you start, keep them and continue after the last input name already written.
Final report under 80 words: counts per status, the new companies by name, sites that refused.
