# Instruction audit: every narrowing given to researchers in batches 1 to 3 (a01_instruction_audit, 29 Nov 2026)

Scope read: `v2/brief_*.md` (13 briefs), `v2/README.md`, `v2/batches/b03/tasks.md` (257 lines), all 234 files in
`v2/batches/b03/prompts/` (they fall into 23 templates; the narrowings in them are listed once per template), and, because they
decide what reaches a researcher, `v2/queue.py`, `v2/tools/auditq.py` and `v2/tools/discq.py`. No web use.

**Batches 1 and 2 have no tasks.md and no prompt files** (`v2/batches/b01/`, `v2/batches/b02/` hold only research, notes and
`to_assess.json`/`gaps.txt`). Their task lines were given in launch messages that are not on disk. For them this audit uses the
cluster labels in `v2/build.py` lines 14-30 and the first lines of each `notes_*.txt`, which restate each researcher's scope.

Coverage evidence used in the "covered elsewhere?" column: `grep` of `notes_*.txt` in all three batches, `launch_log.md`,
`pending.txt`, `CHECKPOINT.md`, the audit SOURCE lines (`notes_x01`-`x08`, `x12`), and counts over `discovery/clay/*.jsonl` and
`batches/b03/disc_*.jsonl` made for this audit.

---

## 1. The table

Status words: **Withdrawn** = brief_b04.md / tasks.md line 201 already cancel it; **Open** = still in force or its effect not yet repaired;
**Repaired** = a later task really covered the group.

### 1a. Exclusions and deferrals by ownership type or stream (the Atera cause)

| # | File:line | Words | Group left uncovered | Covered elsewhere? | Correction needed |
|---|---|---|---|---|---|
| 1 | brief_discovery.md:3-4 | "Their existing lists lean towards venture-backed technology companies." | Framing that steered every batch 1-3 discovery run away from venture-backed companies. | No task before 29 Nov searched for funded companies below USD 1B (see rows 2-6). | Delete or reword: "Every ownership type is in scope, venture-backed included." |
| 2 | build.py:19 (b01 cluster d10 label; notes_d10 line 1: "software non-VC cluster") | "bootstrapped and private equity-owned software" | Venture-backed software, cyber and AI companies in batch 1. | No. b02 gave software no depth run at all (`b02/gaps.txt`: "Sectors not given a depth run ... software and AI"). | Withdrawn in effect by brief_b04 rule 1; repair through v01, v02, v05-v12, y01a-c, y02 (running or pending). |
| 3 | tasks.md:9 (t01) | "software owned by private equity or bootstrapped/founder-owned (not venture start-ups)" | Venture-backed software (ERP, vertical, fintech, healthcare IT, HR, legal, edtech) under USD 1B valuation. | No: notes_t01 lists PE/bootstrapped/subsidiary names only. | Withdrawn (tasks.md:201, brief_b04 rule 1). Open in effect until the v/y sweeps' DISC names are researched. |
| 4 | tasks.md:10 (t02) | "outside the famous US start-ups: Europe, Israel, India, China, Japan, Korea, Gulf" | US AI, data-centre, cloud, cyber and data companies that are venture-backed; Israel was named but only unicorns were read (notes_t02: Wikipedia unicorn list). | Unicorns only (x07, h01-h04). Below USD 1B: no until v01, v02, v08, x09 (running). notes_x07: "the Crunchbase stream will need to add mainly US AI/SaaS/fintech/blockchain unicorns". | Withdrawn. Open in effect until x09 / v01 / v02 / v08 DISC names are queued (discq.py) and researched. |
| 5 | tasks.md:46 (t38) | "edtech that is not venture start-up ... outside the companies already researched" | Venture-backed edtech; and any education or environmental company a previous run had touched but not researched. | No sector-specific repair; general v-sweeps only. | Withdrawn. Add edtech and climate/waste-tech to the next funding-list sweep explicitly. |
| 6 | tasks.md:192 (x07) | "(this measures what the Crunchbase stream, not yet run, will have to add)" | Unicorn misses were to be measured, not researched. | **Repaired**: the 19 + 264 misses were queued in in_h01-h04 (282 rows) and researched. | None for unicorns. Companies valued USD 500M-1B (Route B) were outside x07: covered only by y04 (pending). |
| 7 | README.md:60 and CHECKPOINT.md:139 (coordinator notes, read by researchers through brief_b03 links) | "Crunchbase: check `cb_metering_get_state` first. It was exhausted for the whole of batch 2." / "ask first" | The whole funding route (USD 100M+ equity, 75-100M exceptional) was assigned to one database that never ran. | No until 29 Nov (x09-x12, v01-v21, y01a-c). | Done in principle by brief_b04 rule 1. README should say Crunchbase is an extra source, not the owner of a route. |
| 8 | tasks.md:102 (t41) | "outside the United States first (China, Japan, Korea, Europe, Israel, India), then large private US names" | US robotics, drones, space, quantum and autonomy companies that are not "large" (venture-backed, under USD 1B). | Partly: v01 (running), v03 (pending: Lux, DCVC, 8VC, Eclipse, Shield). | Read as "and every US company in scope"; make sure v03 runs. |

### 1b. "Outside the famous names" and "already researched" wording

| # | File:line | Words | Group left uncovered | Covered elsewhere? | Correction needed |
|---|---|---|---|---|---|
| 9 | brief_b02.md:7-8 | "Batch 1 reached only the best-known names. ... go past the obvious brands" | Famous non-public brands not on the master could be skipped as "obvious". | **Largely repaired**: audits of the big rankings show low misses (x01 Wikipedia largest private 0%, Forbes private 3%; x05 Food Engineering 0%, Deloitte Retail 0%, Luxury 0%; x08 Fortune Global 500 14%). | Withdrawn by brief_b04 rule 1 ("Never skip a name because it is famous"). Re-word brief_b02 so the two do not conflict. |
| 10 | brief_b03.md:21 | "Go past the famous names" | As row 9. | As row 9. | Withdrawn; same fix. |
| 11 | tasks.md:28 (t20) | "in regions and categories outside the best-known names" | Well-known private food and drink brands in Europe and North America. | Yes: x05 Food Engineering Top 100, 28 unlisted, 0 missed. | Withdrawn; no further work. |
| 12 | tasks.md:30 (t22) | "apparel and footwear outside the luxury names" | Luxury fashion (by design). | Yes: b02 s18, b03 t36; x05 Deloitte Luxury 2023, 43 unlisted, 0 missed. | None (a split, not a gap). |
| 13 | prompts t22-t38 (16 files) and k06-k14 (9 files) | "spend your time on the subsectors, regions and names they left unresearched" | Names an earlier run had put in DISC but not researched were steered to the queue, which only takes names with a qualifying figure (row 28). | Partly (see row 28). | Keep the instruction, but fix row 28 so DISC names without a figure are researched. |
| 14 | tasks.md:47-62, 178, 180-183 (u08, u09, t53-t56) | "Read notes_... first so you do not repeat it" / "do not repeat what it researched" | None: these avoid duplicate work. | n/a | None. |

### 1c. Revenue brackets, size floors and page caps (database searches)

| # | File:line | Words | Group left uncovered | Covered elsewhere? | Correction needed |
|---|---|---|---|---|---|
| 15 | brief_clay.md:14-15 | `annual_revenue in (<brackets>)` "first (1B-10B, 10B-100B, 100B-1T), then (500M-1B), then (200M-500M) where your task says so" | Every Clay company whose modelled revenue is below USD 200M: funding-route companies (Atera: "10M-25M"), Route B revenue (USD 75-150M), Route C (scale without revenue), ARR companies. Of 12,564 Clay rows saved before clay_j01, 12,480 are 200M+ and **4** are "75M-200M". | No until clay_j01-j08 (j01 running, j02-j08 pending). | brief_b04 MODE clay2 replaces it ("Never require a revenue bracket"). Run all of clay_j02-j08. |
| 16 | tasks.md:82-87 (clay_f..o) | "up to 4 pages; ... up to 4 pages; ... up to 3 pages ... Stop when you have read about 45 pages in total" | The rest of every query: almost every query stopped with hasMore = true (b02/gaps.txt; notes_clay_a-c "UNFINISHED"). | Partly: clay_i01-i12 and c01-c13 paged deeper. | Keep paging (clay_i13-i23 pending) and split queries by country and size so each can be paged to the end. |
| 17 | tasks.md:97 (clay_o) | "the revenue groups (1B+) then (500M-1B), 2 pages each" | Country pulls below USD 500M and past page 2. | Partly: clay_c01-c13 (P1=3, P2=2, P3=2, still capped). | As row 16. |
| 18 | tasks.md:132-135 | "you can read about 20 pages ... Industry lines: P1=2, P2=2, P3=1. Country lines: P1=3, P2=2, P3=2" | Deeper pages of every industry and country query. | clay_c11-c13 picked up some country pages; industry pages beyond the caps: no. | Same as row 16. |
| 19 | brief_b04.md:72 | "Page cap: 60 pages in total." | Parts of clay2 queries beyond 60 pages. | Notes must name unfinished parts. | Acceptable as a context limit, but any part left unfinished needs a follow-up key. |
| 20 | tasks.md:250-252 (clay_j01-j03) | "estimated_employee_count >= 150, description contains any of ('backed', ... 'raised')" | Funded companies with fewer than 150 staff (biotech, crypto, deep-tech, holding-light fintech) and funded companies whose Clay description does not use those words. | Partly: v-sweeps and y01a-c take them from portfolio and funding lists. | Add a run with no staff floor for the funding words, or rely on y01 and check its notes. |
| 21 | tasks.md:256 (clay_j07) | "company_size in ('501-1,000', '1,001-5,000') only" for the US, Canada, UK and Western Europe | Technology companies with 201-500 staff in those markets: Atera's own Clay row is "201-500 staff (421)" (launch_log 29 Nov). | Partly: j01/j02 (if the description has a funding word), v01-v07, y01a/b. | Add '201-500' to clay_j07 or add a clay_j09 for it. |
| 22 | tasks.md:255 (clay_j06) | "year_founded >= 1995" and seven named industries | Older or non-tech companies in the gap regions with modest Clay revenue (covered by j05 only above 2,000 staff). | Partly: j05, k21-k28 registries. | Acceptable; note in j06 NOTES what the founded-year filter removed. |
| 23 | tasks.md:257 (clay_j08) | "subsidiaries ... estimated_employee_count >= 1000" | Subsidiaries with their own brand that qualify on revenue or parent backing with fewer than 1,000 staff (trading, software, finance arms). | Partly: y11a/b (pending), u01-u09. | Lower to 500 or add a revenue-bracket variant. |

### 1d. "Largest first" and size floors in web tasks

| # | File:line | Words | Group left uncovered | Covered elsewhere? | Correction needed |
|---|---|---|---|---|---|
| 24 | brief_b02.md:32 and :42 | "Take the NEW candidates in order of size and Formula 1 relevance" / "Stop a subsector when new sources give few new qualifying names" | Smaller qualifying names on each list stayed in DISC "not researched". | Only through the queue (row 28). | Fine as an order, provided every DISC name later reaches a queue file. |
| 25 | brief_b03.md:24-26 | "Keep researching NEW candidates, largest and most Formula 1-relevant first, until you have written at least 45 MAIN or WATCH records" | As row 24. | As row 24. | As row 24. |
| 26 | tasks.md:64-66 (MODE country), tasks.md:178 (t53), brief_audit.md:16-17 | "then research the largest and most relevant" / "research their unresearched DISC names that are the largest" / "research the largest and most Formula 1-relevant of them" | As row 24. | As row 24. | As row 24. |
| 27 | tasks.md:52-53 (MODE subsidiaries) | "of real scale (a stated revenue of USD 150M+, 500+ employees, or clear market position)" / "Research the most Formula 1-relevant ones to MAIN; put the rest in DISC" | Subsidiaries that qualify by parent backing, funding or Route B revenue but show none of those three; and the "rest" in DISC. | Partly: y11a/b (pending); DISC rest only via queue. | Add "or documented parent backing" and make the queue take the DISC rest. |
| 28 | queue.py:11, :46 (`--tier0`); prompts e01-e16, f12-f25, g01-g24 ("each with a qualifying figure") | "only names that already carry a figure at or above a threshold" | Names on the register with no figure yet, names in the exceptional bands (Route B), names known by staff or sites (Route C), and names whose metric is sponsorship or parent backing (they have no usd_m). DISC lines in batch 3 that are NEW and "not researched" (raw count, before matching against later research): 32,817 unique names, of which 22,492 have no figure and 2,027 sit in a Route B band (revenue 1,959; funding 59; valuation 9). | No: the r files (queue.py without --tier0) reach no-figure names only after all figured ones; e and g files never do. discq.py (fourth instruction) does keep every tier, but reads only v, y, k21-k28 and x09-x14 DISC files. | Run queue.py without `--tier0` for the remaining e/g files, add `sponsorship`, `parent_backing`, `acquisition_value` and staff/sites tiers to queue.py as discq.py has them, and queue the Route B band ahead of no-figure names. |
| 29 | queue.py:18 | "mainland China is left out here: its company sites refuse requests from this environment" | Mainland Chinese companies on the register in the under-covered-regions (g) queue. | Partly: e files have no region filter; k17/k18/k25 and v09 (running). notes_k10 names 104 of 116 ACFIC groups unopened. | Keep China in the queue and tell researchers to use rule 6 of brief_b04 (registry, investor page, local-language press, Wikipedia zh). |
| 30 | tools/auditq.py:16 | `re.match(r'(?i)\s*(KNOWN|below)', why)` -> skip | Audit names marked "below" a standard threshold were never queued: 390 rows (x01 331, x06 48, x02 11), of which 182 carry USD 75M+ (Route B band, e.g. the Ecuador registry rows "below USD 150m revenue: Route B or C only"). | No. | Queue the "below" rows that have USD 75M+ or two indicators; drop only those below every band. Some are local arms of multinationals (Colgate-Palmolive del Ecuador) and will go to DUPS on research. |
| 31 | brief_audit.md:14-15 and :22 | "meets a route (revenue USD 150M+, funding USD 100M+, valuation USD 1B+, AUM USD 5B+, or two indicators of scale)" / "Do not count ... a company below the thresholds as a miss" | ARR USD 50M+, EBITDA USD 20M+, acquisition value USD 1B+, existing sponsorship spend, parent/state backing and the whole of Route B were not counted as misses, so the audits under-measured those routes and auditq.py dropped them (row 30). | No until y02-y07, y04 (pending). | Rewrite step 4 of brief_audit.md with the full route list of brief_b04 rule 2, Route B included. |
| 32 | tasks.md:54 (u01) and :55 (u08), :241 (y11b) | "Nikkei 225 members and large trading houses" / named list of the largest Japanese groups / "the 150 largest listed groups by region" | Independently branded subsidiaries of mid-size listed groups (outside the Nikkei 225 or the 150 largest), the AFL/Fujikura pattern one tier down. | Partly: y11a (keiretsu generally, pending); u03-u05 had no size cut. | Add a pass over listed groups ranked 151-500 per region (or Japan Prime market groups outside the Nikkei 225). |
| 33 | tasks.md:205 (v01) | "Take the mature and growth-stage companies and those sold to private owners" | Early-stage portfolio companies (rarely qualify; a company with USD 100M+ raised is growth-stage by definition). | n/a | Acceptable; say "any company with USD 75M+ raised, whatever its stage". |
| 34 | tasks.md:194 (x09-x12 scope) | "or ONE ROUND of USD 75M or more since 1 Dec 2024" | Companies with USD 75-100M raised in total whose last round is older than Dec 2024 (Route B funding). | Yes, if y01a-c finish: "Totals of USD 75M and above, any year" (y01a running, y01b/c pending). | None beyond running y01c. |

### 1e. Dropped when a page will not open; search limits; depth limits

| # | File:line | Words | Group left uncovered | Covered elsewhere? | Correction needed |
|---|---|---|---|---|---|
| 35 | brief_queue.md:29, brief_clayverify.md:24, brief_assess.md:22-23 | "If you cannot open any page about a company, do not write a line; list it in NOTES under 'not researched'" | Companies whose sites block automated requests. launch_log.md records 555 "no page" names in batch 3 alone; b02 left 37 (notes_a05). queue.py and discq.py skip any name already in an in_ file, so these are never re-queued. | No. | Collect the "not researched" names from NOTES into a retry file; brief_b04 rule 6 (two alternatives before giving up) applies to them. |
| 36 | brief_b03.md:30 | "If a site refuses, move on." | As row 35. | As row 35. | Replace with brief_b04 rule 6. |
| 37 | tasks.md:6, :8, :99, :113, :174; prompts (most queue, signals, Clay and dedupe prompts allow 0 searches; 24 prompts allow 1, 9 allow 2, 4 allow 4, 45 allow 6, 2 allow 8); every brief ("WebSearch: the number in your task") | "WebSearch: 0 (WebFetch only)" / "WebSearch 2 each" | Sources whose URL a researcher cannot guess (local-language press, regional rankings without a known address); the queue researchers had no way to find a company's site except guessing the domain (brief_queue.md:31). | Partly: brief_b04 sweeps list sources by name. | A session budget, not a methodology choice; keep, but list unreachable sources in NOTES and give those to a key with a search allowance. |
| 38 | brief_queue.md:31, brief_assess.md:25, brief_clayverify.md:26 | "Pace: about two page fetches per company" | Ownership, listing and figure checks that needed a third page; companies left "requires verification". | brief_b03 point 10 adds a news page; signals files s01-s28. | Acceptable; say "two pages, more if ownership or the figure is unsettled". |
| 39 | brief_assess.md:18 | "`sponsorships` ... and `signals` only where a page you open shows them. Do not hunt for them." | Not a company group: the buying-signal and sponsorship evidence of the 569 batch 1 ranking companies assessed in b02. | Repaired for batch 3 by brief_b03 point 10 and brief_signals.md. | None for new work; the b02 assess records may still lack signals (signals queue). |
| 40 | brief_clay.md:7; brief_b04.md:56 | "Another step checks and researches them; you extract." / "Do not write MAIN records: queue researchers do the research from your DISC file." | Everything the Clay and sweep runs find depends on a queue step being run afterwards. | Clay: queue.py tier0 takes Clay brackets of 200M+; about 4,200 register names with a figure outside the gap regions are not queued yet, "most are Clay rows" (CHECKPOINT:103). Sweeps: discq.py not yet run (CHECKPOINT step 2). | Run discq.py after the sweeps and the e/g queue files from CHECKPOINT step 4; never treat an extracted name as covered. |
| 41 | build.py:19-30 (b01 clusters d04, d08, d09, d13); notes_d13 line 1 | "HQ outside Europe" / "HQ in Europe or North America" / "Europe, North America, Australia/NZ HQs" | b01 d13 (services, construction, real estate) left Asia, the Middle East, Africa and Latin America. | Yes: b03 t08, t12, t13, t33 and the k-country runs ("all regions including Gulf, India, China, South-East Asia"). | None. |
| 42 | b01 notes (all 14 clusters) | First check rule: older-sheet and earlier-research names counted as duplicates ("IN REGISTER") | Brands on the older 48-tab sheet but not on the master. | **Repaired** mid-task (every cluster re-ran check.py) and by `older.py` (5,636 names re-scored). | None. |
| 43 | tasks.md:116-117 (k17, k18) | "ranks 1 to 250" / "ranks 251 to 500" | A split, not a cut; but notes_k10/CHECKPOINT:105 say 104 of 116 ACFIC groups were never opened. | k25 (pending: "open them and the rest of the list"). | Run k25. |

---

## 2. Uncovered groups, ranked by how many qualifying companies they probably hold

The order is a judgement from the counts above; no figure here is a count of qualifying companies unless it says so.

1. **Venture- and investor-backed companies valued below USD 1B (funding route USD 100M+, and USD 75-100M exceptional), world-wide, all sectors.**
   Causes: rows 1-8, 15, 20, 21. Unicorns (USD 1B+) were covered (x07, h01-h04: 3% and 16% miss rates), but no task before 29 Nov
   looked for funded companies below that, and Clay's revenue brackets hid them. Size signal: the partial v-sweeps have already
   written 3,476 DISC names that no file knew (v01 818, v07 575, v05 451, v11 381, v09 318, v02 223, v10 216, v08 211, v12 180,
   v06 103), and the funding-list audits that have finished show high miss rates outside the US (x12: Crunchbase News LatAm 27%,
   two Turkish lists 100%; y01a: 100 of 330 not found, 21 of them with a qualifying figure on the page). Probably the largest gap:
   likely low thousands of qualifying companies. Being repaired by the fourth-instruction sweeps; open until discq.py queues them
   and queue researchers confirm each figure.
2. **Names already discovered but never researched because the queue only takes standard-threshold figures** (rows 13, 24-28, 40).
   32,817 unique NEW "not researched" DISC names in batch 3 (raw, before matching against later research), 22,492 with no figure;
   CHECKPOINT records about 6,180 register names with a qualifying figure not yet in any queue file. At the observed qualification
   rate of about 30% (launch_log, last ten r/g/e files) the figured part alone holds roughly 1,850 qualifying companies; the
   no-figure part an unknown further number (Route C and funding companies sit here).
3. **Companies below Clay's USD 200M revenue bracket**: Route B revenue (USD 75-150M), Route C, ARR and funding companies (row 15).
   4 of 12,564 Clay rows came from below 200M. Size unknown but large; clay_j01-j08 are the repair (one running, seven pending).
4. **Route B (exceptional) band, all metrics** (rows 28, 30, 31): 2,027 DISC names in a band (1,959 revenue USD 75-150M), plus
   182 audit rows of USD 75M+ dropped by auditq.py. Many are local entities of multinationals (DUPS on research), but the Ecuador
   registry alone showed an 85% miss rate on qualifying names (x01). Probably several hundred qualifying companies.
5. **ARR, EBITDA, acquisition-value and AUM routes as their own discovery channels** (row 31). Before 29 Nov no task searched by
   ARR or EBITDA; acquisition and AUM came only through PE portfolios and asset-manager rankings (ADV Ratings asset managers 17%
   miss, AMICE mutual insurers 38%). y02, y03, y05, y06 pending. Probably hundreds.
6. **Companies whose websites block automated requests** (rows 35-36): 555 "no page" in batch 3 launch notes, 37 in b02, and most
   of mainland China (row 29). Probably a few hundred qualifying; they are never re-queued.
7. **Independently branded subsidiaries of mid-size listed groups** (rows 23, 27, 32): outside the Nikkei 225 / 150-largest lists and
   under 1,000 staff. y11a/b pending. Probably hundreds; no count available.
8. **Funded companies with under 150 staff or 201-500 staff in the US and Western Europe** (rows 20, 21): overlaps group 1;
   listed separately because the Clay repair as written would still miss Atera-sized companies in those markets.
9. **US deep-tech (robotics, space, quantum, autonomy) and venture-backed edtech** (rows 5, 8): small, mostly inside group 1;
   v03 pending.

## 3. Legitimate exclusions under the user's own rules (not blind spots)

These sentences exclude companies on purpose and should stay. They are listed so they are not mistaken for gaps.

| File:line | Words | Rule it applies |
|---|---|---|
| brief_discovery.md:17-26; brief_b02.md:13-16; brief_queue.md:11; brief_assess.md:10-11; brief_b03.md:23 | IN MASTER / ALREADY DELIVERED / POSSIBLE same company: "Leave it out" | Duplicates: only the master (and delivered batches) count (CLAUDE.md, 27 Nov). The older-sheet note "does not exclude it" is kept. |
| brief_discovery.md:19, :38-40; brief_b02.md:39; tasks.md:36, 40, 43, 62, 100, 108, 122, 128, 176, 234; brief_signals.md:38-39; brief_f1_gp_check.md | "F1 PARTNER ... Leave it out" / "check each for a current F1 or Grand Prix deal" / "not Formula 1 itself" | Current F1 championship, team or Grand Prix partners are not prospects. brief_discovery.md:40 correctly keeps companies whose parent or sister sponsors F1. |
| brief_discovery.md:20-21, :37; brief_queue.md:14; brief_clayverify.md:13-14; brief_assess.md:15; prompts s16-s28 ("LISTED: ..."); z01 rules | "companies whose own shares trade" | Listed companies are not eligible; subsidiaries of listed groups are (brief_b03 point 1). |
| brief_discovery.md:38; z01 rule 2; notes_t02 (Russian, Belarusian, Iranian hosts) | "Russian companies; companies under sanctions" | User's rule: no Russian companies; sanctions and serious compliance problems. |
| brief_discovery.md:37 | "closed or in liquidation; passive funds with no operating business; single-project vehicles" | Not operating prospects. |
| brief_b03.md:19-20; brief_queue.md:15-16; tasks.md:52 (u-mode) | "national sales or legal entity of a multinational ('Siemens España'), a plant, a division with no separate identity, holding or finance vehicles" | One company = one prospect (brief_b04 rule 8). Keep, but apply it narrowly: a holding that is itself the brand (a family group) is not a "holding vehicle". |
| queue prompts (r, e, f, g, h files) | "A public body, charity or university with no commercial brand goes to DUPS" | Not a commercial prospect. Caution: t35 (tasks.md:43) asked for tourism boards, investment-promotion agencies and state lotteries; those have commercial mandates (Route A "state backing") and must not be filed under this line. |
| brief_discovery.md:63-67; brief_b04.md:25-26 | "equity is not debt ... never count them as equity funding" | Money rules; they classify figures, they do not drop companies. |
| brief_discovery.md:64 | "Prefer figures from the last three financial years; flag older ones" | Confidence rule; brief_b04 rule 3 confirms old funding lowers priority, not eligibility. |
| brief_discovery.md:106; brief_signals.md:25-30; brief_b03.md:42 | "only events of the past 24 months (since Dec 2024)" | A scoring rule for buying signals, not a discovery filter. |
| brief_b02.md:38 | "Do not lower the thresholds to add names" | User's instruction of 27 Nov (CLAUDE.md). |
| brief_clay.md:10; brief_b04.md:66 | "Do NOT call ... any enrichment tool (they cost credits)" | Cost rule; it limits data per row, not which companies are found. |
| README.md:26-28 | "A company read off a ranking page only ... is not scored or ranked" (to Discovered - To Assess) | Evidence rule; those names were assessed in b02 (a01-a05; 37 of 569 not reached, see group 6). |

One check gap of the opposite kind (it risks delivering an F1 partner, not missing a prospect): brief_f1_gp_check.md:27 ("Be quick
... cover the Gulf and Asian races first") left the Saudi, Qatar, Azerbaijan, Chinese, Las Vegas, São Paulo, Hungarian, Barcelona
and Monaco partner pages unread (b02/gaps.txt, CHECKPOINT:181). Re-read them before the next delivery.

## 4. Corrections in one list

1. Delete the "lean towards venture-backed" framing (brief_discovery.md:3) and the "obvious brands" / "famous names" lines
   (brief_b02.md:7-8, brief_b03.md:21) so no older brief contradicts brief_b04 rule 1.
2. brief_audit.md step 4: use the full route list of brief_b04 rule 2, Route B included; then fix auditq.py:16 to queue "below"
   rows that sit in a Route B band.
3. queue.py: give `sponsorship`, `parent_backing`, `acquisition_value`, staff and sites their own tiers (as discq.py does); run the
   remaining e/g files without `--tier0`, Route B band first, then no-figure names; keep mainland China in the g queue.
4. A retry file for every "not researched: no page" name in NOTES, worked under brief_b04 rule 6.
5. Clay: run clay_j02-j08 and clay_i13-i23; add 201-500 staff to clay_j07 (or a clay_j09); lower clay_j08 to 500 staff or add a
   revenue variant; a no-staff-floor variant of clay_j01-j03 for the funding words.
6. Subsidiaries: one pass over listed groups ranked 151-500 by region (Japan Prime groups outside the Nikkei 225 first); add
   "documented parent backing" to the MODE subsidiaries scale test (tasks.md:52).
7. Run discq.py when the v/y/k21-k28/x09-x14 sweeps finish, and research every tier (it drops none).
8. README.md:60: describe Crunchbase as one extra source, never the owner of a route.
