# Brief (fourth instruction, 29 Nov 2026): confirm the financial figure of companies already on the list

Today is 29 November 2026. Work from `/home/user/rg42/brandprofile`.
Python: `/tmp/claude-0/-home-user-rg42/f658b5c3-a5ae-5398-b208-f286520b1971/scratchpad/venv/bin/python -I`.

Why: the user sells Formula 1 sponsorships and has said: "Keep financially unverified companies on a separate research watchlist",
"Verify Clay's ownership and financial classifications using independent sources" and "If a source is inaccessible, investigate
alternative sources before classifying the company as unverified". The companies in your INPUT file are on the delivered list, but
the only figure behind them is a database row (a Clay revenue or funding bracket) or a ranking total nobody could confirm
(Failory). Such a figure no longer counts. For each company, find a page that states a real figure, or establish honestly that none
can be found. Never invent, never estimate yourself, never copy the lead's figure into your output: every figure needs a page you opened.

INPUT `v2/batches/b03/in_wNN.jsonl` (NN from your KEY): `name`, `website`, `hq_country`, `sector`, `desc`, `lead` (the unconfirmed
figure: a hint about what to look for, never evidence), `ownership_type`, `parent_immediate`. Work through every line.
OUTPUT `v2/batches/b03/ver_wNN.jsonl`: ONE JSON line per company, written as you go, in exactly this shape:

    {"name": "<exactly as in the input>", "verified": "figure|indicators|nothing|listed|closed|not a separate company",
     "fin": [{"metric": "revenue|arr|ebitda|net_income|equity_funding|valuation|transaction_value|aum|marketing_spend",
              "value_orig": "the figure as the page gives it, with currency", "usd_m": 0, "period": "FY2025", "published": "YYYY-MM",
              "kind": "reported|estimated", "source": "url"}],
     "alt_indicators": [{"indicator": "employees|sites|fleet|countries|customers|production volume|...", "evidence": "the number and what it counts", "source": "url"}],
     "ownership_type": "", "parent_immediate": "", "parent_ultimate": "", "parent_listed": "listed|private|state|", "pe_swf_owner": "",
     "employees": "", "countries": "", "stores_or_sites": "",
     "signals_checked": "yes|no",
     "signals": [{"category": "capital|geographic|marketing|commercial|strategic", "what": "", "date": "YYYY-MM", "status": "confirmed", "source": "url"}],
     "sponsorships": [{"rights_holder": "", "sport": "", "designation": "", "announced": "", "duration": "", "value": "", "source": "url"}],
     "profitability": "profitable|loss-making|", "profitability_basis": "",
     "distress": "", "f1_deal": "", "verify_note": "", "sources": ["url"]}

For each company (about four page fetches):
1. Find its own site from the name (the input website if given). Open the about / company / facts-and-figures / annual report /
   investor page and its Wikipedia article (the local-language version if richer). For a subsidiary, the parent's annual report
   often gives the unit's revenue. For Europe try the national register or a filed-accounts summary page; for a venture-backed company
   the company's own funding announcements and its investors' portfolio pages.
2. `fin`: every figure a page states for the company itself (not its parent, not the market): revenue or sales, ARR, EBITDA or
   operating profit, net income, total equity funding raised (equity only: not debt, not project finance, not secondary sales, not
   an acquisition price; do not add a round twice), valuation, the price paid for it in an acquisition, assets under management.
   `kind` is "reported" when the company, a regulator, a registry, filed accounts or its investor states it; "estimated" when a named
   publication or ranking gives its own estimate (say whose in `value_orig`). Convert to USD millions in `usd_m` at a sensible recent
   rate and keep the original in `value_orig`. Give the financial year in `period`. A database page (ZoomInfo, Growjo, RocketReach,
   Owler, Dun & Bradstreet, Failory, Crunchbase snippets in a search result) is NOT a page that states a figure: leave it out.
3. `alt_indicators`: staff, sites, plants, stores, fleet, countries, customers, volumes, each with the page. Staff counted from
   LinkedIn do not count as a page-stated figure unless the company's own page gives the number.
4. Ownership: who owns it, the immediate and ultimate parent, whether the parent's shares trade. If the company's OWN shares trade on
   an exchange today, write `"verified": "listed"` and `"distress": "LISTED: <exchange, ticker, url>"`; if only the parent is listed,
   `"distress": "LISTED (parent): <parent, exchange, url>"`. If it has closed, been absorbed or is only a brand or plant of another
   company with no management of its own, say so in `verified` and explain in `verify_note` with the page.
5. While you are on its news or press page: `signals` dated December 2024 or later, `sponsorships`, `profitability` (only when a page
   states a profit or loss), exactly as in `v2/brief_signals.md` points 2 to 4, and `signals_checked`.
6. `f1_deal`: if a page shows the company currently holds a Formula 1 championship, team or Grand Prix partnership, write what and the URL.
7. `verified`: "figure" when `fin` holds at least one page-stated revenue, ARR, EBITDA, funding, valuation, transaction or AUM figure;
   "indicators" when only `alt_indicators` were found; "nothing" when no page gave either (say in `verify_note` which pages you tried:
   at least the company site and two alternatives before you write "nothing").

WebSearch limit: 4 for the whole file (keep them for companies whose site you cannot find). Otherwise WebFetch only, public pages,
your normal declared user agent; if a site refuses, do not work around it: use another public page.
Write only your OUTPUT file; scratch in `v2/batches/b03/scratch_wNN/`; do not save whole web pages. Do not run git.
Check at the end that every line parses as JSON and that every input company has exactly one line.
Final report, under 100 words: companies done; how many with a page-stated figure, how many of those at or above the lead's level,
how many clearly below it; indicators only; nothing; listed, closed or not a separate company; any F1 deal found.

## Access rule (added 29 Nov 2026 20:42 UTC; it overrides anything else in this brief)
Public pages only, with your normal declared user agent. A 403, a bot challenge, a login or pay wall, a robots refusal or a refusal by
this session's permission check is FINAL for that site: do not change the user agent to look like a browser, do not add cookies or
headers to pass a check, do not use a private data feed or API the page calls, a cache, a mirror or a proxy to reach the same content.
Record the site as refused in your NOTES and use a different public source. A result obtained by working around a refusal is thrown away.
Never send a browser user-agent string (Chrome, Safari, Firefox, Edge) with curl, wget or a script, not even as a default in a helper:
use WebFetch, or curl with its default agent or with a string that says it is an automated research client.

## Drop field (added 29 Nov 2026 21:30 UTC)
When the pages you opened show that the company is not a real prospect at anything like the size the lead gave (a one-person or small local
firm, a content or training website, a single event, a dormant or parked site, an invented profile), add `"drop": "yes"` to its line and say
why in `verify_note`. Do not set it merely because no figure was found: a real company with no published figure stays (`nothing` or `indicators`).
