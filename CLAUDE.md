# Project notes

## Non-public company prospecting (Formula 1 sponsorship)

The governing methodology for every non-public company prospecting exercise is
`brandprofile/v2/GOVERNING-METHODOLOGY-NON-PUBLIC.md` (the user's master prompt of 27 Nov 2026, stored verbatim).
Read it before any such work. The working rules built from it are in `brandprofile/v2/README.md`.

Standing points from it:
- Deliver only brands that are absent from the user's master spreadsheet (`PRIVATE NEW- 27_11.xlsx` on their Drive). The user
  clarified on 27 Nov 2026 that ONLY that master counts as a duplicate: the older 48-tab sheet and earlier waves do not exclude.
  Check each name with `brandprofile/v2/check.py` before it goes on a list, and record every delivered name in `v2/delivered/`.
- From batch 2 (user's second instruction of 27 Nov 2026): run Clay, Crunchbase and independent web research as three streams into
  one discovery register; deduplicate against the master and every batch already delivered; record which stream found each company;
  give a coverage summary by stream; research one sector in depth at a time; do not loosen the financial parameters to add names.
  The continuation checkpoint is `brandprofile/v2/CHECKPOINT.md`.
- Financial qualification is OR-based (Routes A, B, C). Missing financial data is not negative evidence.
- Keep the existing spreadsheet format. Rank within each sector and across sectors by the 35/30/25/10 score.
- Deliver new brands as a workbook with one tab per sector in the format of the public-company master
  (`reports/F1-PUBLIC-COMPANIES-MASTER-2026-11-15.xlsx`: 22 columns from Company Name and Headquarters to Priority Score, Geographic
  Reach as its own column, rows by score): `brandprofile/v2/public_format.py <batch> <xlsx>`. The user asked for this on 28 Nov 2026
  after finding the 61-tab batch 2 workbook too complex to open and rejecting a one-sheet version. Keep the full workbook in
  `reports/` as supporting material; do not lead with it.
- Third instruction, 28 Nov 2026 (`brandprofile/v2/INSTRUCTION-COVERAGE-AND-PRIORITISATION.md`, verbatim): go beyond the sector list and
  along each value chain; close the gaps in Japan, China, Korea, India, South-East Asia, the Middle East, Turkey, Africa and Latin
  America with local-language sources; page database searches as far as they go; do not call a batch complete because the researchers
  finished: cross-check against rankings nobody used (`v2/brief_audit.md`, `v2/found.py`) until several of them show few misses.
- The user's go-ahead of 28 Nov 2026: use every resource and research agent; the December Crunchbase allowance may be used (it resets
  on 1 Dec 00:00 UTC); the 5,636 older-sheet brands that are not on the master are re-scored and included (`v2/older.py`); the user
  does not want to be asked again to run another round, so schedule the continuation yourself and report.
- Priority scores: missing information is not negative evidence. Since 28 Nov the rubric scores an unknown at the midpoint, and
  buying intent nobody researched takes the average found among researched companies, never zero; High still needs a confirmed, dated
  signal. Researchers read each company's news page (`v2/brief_b03.md` point 10, `v2/brief_signals.md`). Never raise a score without evidence.
- (Superseded on 29 Nov 2026 by "What the user wants delivered" below.) Until then the lead deliverable was one workbook for every
  new brand: `brandprofile/v2/consolidated.py <xlsx>` (public-company format, a ranked
  tab per sector, the cross-sector ranking, Verification Required, plus Qualification Status, Where It Came From, the user's marking
  and Template Already Built at the right; template rows green).
- Limits met on 28 Nov: 20 subagents at once (hard); the machine has 4 CPUs, so the Workflow tool runs only 2 agents at a time: use
  background agents and the launch list in `brandprofile/v2/batches/b03/launch_log.md`.
- Batch 3 was delivered on 29 Nov 2026 with a cut-off (13,092 brands in `reports/F1-New-Brands-All-Sectors.xlsx`; 11,518 since the
  removal instruction of the same day, below). The run used up the
  account's weekly usage allowance on 28 Nov (about 140 researcher runs of roughly 250k tokens each) and resumed when the user said
  "Try again". What is open and how to continue: `brandprofile/v2/CHECKPOINT.md`; helper scripts: `brandprofile/v2/tools/`. Deliver
  first, then continue: a build takes a minute and can be re-sent, so the user should never wait on research for a file.
- Before any build: duplicate review of name-overlap pairs (`tools/newpairs.py`, reviewer prompts `batches/b03/prompts/d0*`, then
  `dedupe_apply.py b03`) and a fact check of every flagged listing, Russian link and F1 tie on a source page (`prompts/z0*`). The
  29 Nov reviews removed 37 master repeats the exact check had missed.
- Open questions the user has not answered: whether K-OTC (and similar over-the-counter) companies count as non-public; whether an
  F1 Academy deal counts as an F1 partnership; whether to keep subsidiaries whose parent is on the master or holds an F1 deal (they
  are kept and marked).
- Send files with the file card in the conversation. Do not put files in the user's Google Drive: I did so once on 28 Nov 2026 without
  asking and the user said they do not want that.
- File access, open since 27 Nov 2026: four times the user got "a folder" instead of a workbook when downloading an .xlsx card
  (27 Nov 16:25, 28 Nov 06:18 and 06:33, 29 Nov 08:37). The .xlsx files are built the same way as ones the user downloaded, edited
  and sent back earlier in November, so the cause is on the download side and is NOT confirmed (an .xlsx is a zip archive; the
  likely cause is a browser or device unpacking it). On 29 Nov I sent the same workbook as one .xls made with
  `brandprofile/v2/tools/to_xls.py` (check it with `tools/cmp_xls.py`), from a scratchpad folder holding only that file. Until the
  user says an .xlsx opens again, send each workbook as that single .xls card: never two cards for one workbook (that confused the
  user on 27 Nov), never a .zip, never Drive. The .xlsx stays in `reports/` as the record; the .xls is rebuilt from it in seconds.
- List page: on 29 Nov 2026 the user asked to "just create a list with the new brands that were created" (after the file cards
  kept failing). The list is a private page in the Claude app, Artifact "F1 New Brands",
  https://claude.ai/artifact/6BWCeau7Ei2JLUzTYT5Qpq: every qualified brand ranked by score, the verification list as a second
  view, search and filters by sector, priority and source, and a button that copies the company names. Nothing to download.
  After every build: `tools/list_page.py <xlsx> <dir>` (venv python), then publish `<dir>/index.html` with
  `files {"brands.json": "<dir>/brands.json"}` and that `url` so the link stays the same. The user had not asked for a page by
  name and has not yet said whether it is what they wanted: if they say no, delete it and ask what form they want.
- Removal instruction, 29 Nov 2026 (verbatim): "update the latest F1 new brand list by just removing the brands that are there in
  the sheet across these two links". The sheets: `F1-New-Brands-Batch-2-Simple.xlsx` (Drive id 1ua7TwXDKgirNTCjjRn3xuyjpuzEp7Tgc, the
  1,581 batch 2 brands; it is the copy I put on their Drive on 28 Nov and they now use it in Google Sheets) and `NEW PRIVATE COMPANIES
  FILTERED- WAVE 1` (Drive id 1wMjQbJaPtwGi4-4LA1eDyg7Y7eo1SPdYo3G8EPCtlb4, 271 brands on 13 tabs). Their names are in
  `v2/user_sheets.json`; `consolidated.py` takes them off every build, after scoring (`v2/user_removed.py`, applied list in
  `v2/user_removed_applied.json`). Result: 13,092 -> 11,518 qualified (1,573 batch 2 rows plus Banner Batteries, a batch 3 repeat of
  batch 2's Banner Batterien); Verification Required stays 1,707; all 271 Wave 1 names were already on the master, so none was on
  the list. "Just removing" means nothing else changes: the file sent was cut from the workbook the user already had with
  `tools/remove_rows.py`, because a fresh build re-words two text cells on other rows. Before a build run `user_removed.py report`
  and decide its near matches (an alias never removes a row by itself: six of seven alias matches were other companies or parents).
  If the user names more sheets, run `user_removed.py extract` again with every sheet.
- What the user wants delivered, 29 Nov 2026 15:25 UTC (verbatim, after I sent the 11,518-brand file): "What have you done? I've
  asked you to remove the name of the brands that were there in the two sheets that were shared with you. But all you've done is
  you've just given me a sheet with everything marked in green. What I've asked for you to do is just give me the new brands that
  you've generated based on the research agent, uh, and not include the brands from those two sheets." So the lead deliverable is
  now ONLY what the research found, minus the two sheets: `reports/F1-New-Brands-Research-Only.xlsx`, 6,797 qualified brands
  (batch 1 698, batch 3 6,099; High 10, Medium 689, Watchlist 4,833, Low 1,265) on 47 sector tabs plus All New Brands and
  Verification Required (1,707). The 4,721 older-sheet brands are NOT in it (they stay in `reports/F1-New-Brands-All-Sectors.xlsx`,
  which is no longer sent unless the user asks). No colour anywhere except the header: no green rows, no green tabs, no status or
  priority fills. I could not find what was "all green" (the file renders normally; my reading, not confirmed: the green tabs, the
  green template rows and the green High / Confirmed / Fully qualified cells looked like markings), so colour stays off. Build:
  `consolidated.py <xlsx> --research-only --plain`; the 29 Nov file was cut from the delivered workbook with
  `tools/remove_rows.py <in> <out> - --drop-older --plain` so no score moved. The list page shows the same 6,797.
  My mistake to learn from: the user had said "new brands that were created"; I guessed the wider reading and only offered the
  narrow one. When "new brands" is ambiguous, it means the brands the research generated.
- Sort order and summary, 29 Nov 2026 15:40 UTC (verbatim): "I need you to sort the investment category from tier one, and that's
  how you sort the brands tier one, tier two, tier three, tier four, tier five. And I also want you to create a separate tab, just
  telling me a quick summary of how many brands are there across each individual tab." So every tab of the lead workbook is sorted
  by F1 Investment Category, Tier 1 first to Tier 5, then the rows with no tier ("Unverified"); inside a tier the priority score
  decides (this replaces "rows by score" for the lead file). A Summary tab comes first: brands per sector tab with the split by
  tier, a total, then All New Brands and Verification Required on their own lines. Run `tools/tier_sort.py <in.xlsx> <out.xlsx>`
  on the lead workbook after every build, before `to_xls.py` and `list_page.py`; `tools/vcons.py` checks the order and the summary.
  On 29 Nov: Tier 1 154, Tier 2 557, Tier 3 2,125, Tier 4 2,330, Tier 5 561, no tier 1,070 (total 6,797).
  The user also asked me to confirm the file is the new brands under the latest parameters without the brands on the shared
  links; I confirmed that and told them what is still open (Crunchbase not run, the research queue, news read for 4,098 of 6,797)
  and that 698 of the 6,797 come from batch 1 of 27 Nov. If they say batch 1 should go too, remove it.
- FOURTH INSTRUCTION, 29 Nov 2026 16:09 UTC (`brandprofile/v2/INSTRUCTION-NO-CRUNCHBASE-DEPENDENCY.md`, verbatim; read it): the user
  found Atera missing (unlisted, about USD 102M raised, valued about USD 500M). Cause: sector tasks were told to leave venture
  start-ups to the Crunchbase stream, Crunchbase never ran, and the Clay searches asked only for revenue of USD 200M+ (Clay shows
  Atera at revenue "10M-25M", funding "$50M - $100M"; Clay cannot filter on funding). The user's rules now: nothing may depend on
  Crunchbase or on any one database or stream, and research does not wait for 1 Dec; every financial route gets its own discovery
  route; venture-backed discovery through investor portfolios and funding publications in twelve regions, cumulative equity with NO
  date limit (equity only, no double counting); Clay by indicators other than revenue; audit every earlier instruction for
  deferrals; test-case audits by category; finish the ~8,500 backlog AND keep discovering (the 2,500 estimate is not a target);
  measure completeness by sources and miss rates; ten deliverables including a coverage matrix and a blind-spot assessment.
  Working rules: `brandprofile/v2/brief_b04.md` (overrides older briefs). Tasks: "Fourth instruction" section of
  `batches/b03/tasks.md` (56 tasks: v01-v21 investor portfolios, y01-y11 one sweep per route, k21-k28 registries, clay_j01-j08,
  x13-x14 test cases, a01 instruction audit) plus x09-x12. Launch order `batches/b03/pending.txt` with `tools/nx.sh`; sweep
  results are queued for research with `tools/discq.py <next h number>`; log in `launch_log.md`; `tools/snap.py` commits research
  files while agents run. Crunchbase, when available, is only an extra validation source.
  Unresolved wording: this instruction repeats "rank every qualified company within its sector by outreach priority", while the
  user asked the same afternoon for Tier 1 to Tier 5 order. Kept: tier first, priority score inside a tier; the user was told.
- Unverified figures, since 29 Nov 2026 17:40 UTC (the user: "Keep financially unverified companies on a separate research
  watchlist", "Verify Clay's ownership and financial classifications using independent sources"): a figure resting on a database
  row (Clay bracket, ZoomInfo ...), a Failory total or no page counts for nothing (`score.unverified_figure`); the company goes to
  Verification Required unless something else qualifies it. This moves 453 rows of the 6,797 the user has off the ranked tabs and
  leaves 611 ranked on indicators alone with no tier: SAY SO when the next file is sent. They are being re-checked (`tools/verq.py`,
  `brief_verify.md`, `ver_wNN.jsonl`); a page-stated figure puts a company back.
- Interim delivery, 29 Nov 2026 18:50 UTC (after the user's "Try again" / "run from where you left off"): the lead workbook with
  7,472 qualified and 2,217 on Verification Required, and a second workbook for deliverables 5 to 10 of the fourth instruction,
  `reports/F1-Research-Coverage-and-Register.xlsx` (`tools/coverage.py`). Two cards because they are two workbooks; lead first.
  An interim build uses `--hold` (pairs not yet reviewed and `hold_extra.txt` names stay out). The session can stall when every
  researcher finishes at once: the user then has to nudge it, so before ending a turn make sure researchers are running and
  that a check-in is scheduled. State and next steps: top of `brandprofile/v2/CHECKPOINT.md`.
  Latest interim files: 30 Nov 11:17 UTC, 18,684 qualified and 12,006 to verify (sent 11:18, with Operative and 中乔体育 back);
  coverage workbook 11:20 (same counts; register 110,904, not yet researched 61,381).
  The run stopped at 22:08 UTC on 29 Nov on the account's weekly usage limit ("out of usage credits"; the second time) and
  resumed at 04:22 on 30 Nov after the 04:00 reset: at twenty researchers one allowance lasts about six hours, and the user was
  told so and that the run continues at full speed unless they say otherwise. After a stop the old agents cannot be addressed:
  launch the cut-off keys again with a note to keep the lines already written and do only the rest. Researchers also share a cap
  of 200 web searches per turn of this session; when it runs out they read pages only.
  A record whose only sources are ranking pages shared by 15 or more records is a lead, not a list row (`build._discovery_only`:
  about 2,080 "read off a ranking only"); the 284 ranking-only rows that ARE on the list (their page is shared by fewer) are
  getting an owner check (`tools/ownq.py`, `tools/owner_prompt.txt`, `ver_oNN.jsonl`), because a researcher found three of six
  such Chinese companies to be plants of listed groups. Result (30 Nov): of the 284, owner confirmed 123, not a separate company 7,
  closed 1, not found 153; a second pass with a search per company (`tools/ownq2.py`, `ver_pNN.jsonl`) confirmed only 11 of the
  153, because the owners sit on registries that refuse automated requests: do not spend more on them; they stay marked.
  Build rules since 20:10: a company the verification look found listed, or far below the database figure, comes off.
  Since 30 Nov 05:33 UTC a figure a researcher worked out themselves (fin `kind` other than "reported" or "estimated", for
  example "inferred") counts for nothing either (`score.OWN_ESTIMATE`), and a figure read only in a search snippet is re-marked
  the same way: 14 companies on the 05:18 file move to Verification Required (Wealth Enhancement Group, Mariner, Tilt Renewables,
  Oleon, Sofgen Pharma, Nova Biomedical, Fujian Nanping Aluminium, Woori Card, CaratLane, National Grid Corporation of the
  Philippines, Permodalan Nasional Berhad, Apollo Vredestein, Fred. Olsen Cruise Lines, Kylie Cosmetics): SAY SO with the next file.
  They are in the verification queue (w60, w61); `tools/verq.py` now picks such companies up.
- Settled 30 Nov: Matheson Tri-Gas was renamed Nippon Sanso Matheson in April 2026 (one company; the old name is in
  `manual_dups.json`), which ends the score wobble between the two rows.
- Access rule, restated 29 Nov 2026 20:40 UTC after a breach: the sweep k21c_registries_nordics read allabolag.se, proff.no and proff.dk
  with a browser user agent after they answered 403 to the declared one. That works around a refusal. Its 1,407 rows are quarantined
  (`brandprofile/v2/batches/b03/scratch_k21c/QUARANTINED_disc_k21c_registries_nordics.jsonl`): not queued, not researched, not counted,
  and the user was told and decides what happens to the file. The rule was missing from `brief_b04.md` and `brief_discovery.md` (my
  omission; it is there now): every brief and prompt must carry it, and a sweep's report must be read for HOW it got its pages before its
  rows are queued. A refusal (403, bot challenge, pay or login wall, the session's permission check) is final for that site.
  Audit of 29 Nov 21:00 UTC (`batches/b03/scratch_final/access_audit.md`): eleven more helper scripts had sent a browser string; five sites that
  refuse curl's default agent were read that way: icra.in and crisil.com (y03b: about 12,000 rating rationales, 1,109 rows), trucknews.com
  (y08b, 78), apax.com (v17, 50), progressiosgr.it (v19, 16), sun.auto (u09, 1). Their 1,254 discovery rows and 655 queued copies are in
  `scratch_final/QUARANTINED_access_rows.jsonl`; 124 companies already with a researcher are held by the build
  (`batches/b03/access_hold.json`, `build.ACCESS_HOLD`). Five of them are in the 20:31 file the user has: GSP Crop Science, Victora
  Industries, Triumph Auto (CV), GACL-NALCO Alkalies and Chemicals, and Sun Auto Tire & Service on Verification Required: they leave
  the next file. Open with the user: delete or keep the quarantined files; whether a site that serves the ordinary page reader
  (WebFetch) but challenges a scripted request counts as refused (kept as refused: tech.eu Funding Explorer).
  Do not loosen the access rule yourself: at 21:35 UTC the session's permission check refused an edit that would have told researchers a
  page's own list feed is acceptable when nothing refused. The briefs keep the strict wording, a page's data feed stays off limits, and
  33 Korean rows that k27b read through a chamber board's list feed are set aside (`scratch_final/HELD_k27b_korcham_rows.jsonl`) until
  the user decides. The same goes for 71 y15 rows read from the chart embeds of a Supply House Times article
  (`scratch_final/HELD_y15_embedded_table_rows.jsonl`). Whether such feeds may be read is the user's decision, not mine.
  Found 30 Nov 05:40 UTC: the y04 sweep had read the FT / Statista growth rankings from the ranking page's own table feed (206
  rows, `scratch_final/HELD_y04_statista_feed_rows.jsonl`); figures whose source is rankings.statista.com no longer count
  (`score.FEED_HOLD`), which moves 47 companies on the 05:18 file to Verification Required until a page-stated figure is found
  or the user allows such feeds. Kept, with a recommendation to keep and the question put to the user at 05:05: figures from
  the Norwegian register's official open-data accounts service (data.brreg.no: the y12c sweep's 162 rows and Norwegian figures
  in h108-h117, h148, h182, h198).
- FEED AUDIT, 30 Nov 2026 05:50 UTC (`brandprofile/v2/batches/b03/scratch_final/feed_audit.md`, a read of local files only): the
  earlier sweeps had read 50 sources through a data endpoint instead of the page. Acted on with `brandprofile/v2/tools/feedq.py`
  (run it with `--apply` before EVERY build: researchers still running may add to it):
  class C, read by another route AFTER a refusal (Warburg Pincus wp-json, Hurun API in v09 after the permission check refused a bulk
  download, Nikkei data files behind a pay wall, tech.eu Funding Explorer in x10, Inc. 5000 in y09, site maps of H&F, Stone Point,
  Vista, Ardian, Radical, Battery): 1,575 discovery rows in `scratch_final/QUARANTINED_feed_rows.jsonl`, and 179 companies
  researched on such a lead that no other route found are held by the build (`batches/b03/feed_hold.json`, `build.FEED_HOLD`):
  114 of them are on the ranked tabs of the 05:18 file the user has (tech.eu 85, Hurun 26, Nikkei 2, Inc. 1), 22 on
  Verification Required;
  class B, a page's own feed with nothing refused (Fortune Türkiye 500, Hurun China 500 and Unicorn Index, Forbes private
  companies JSON, KKR, Car Dealer and Food Engineering chart embeds, VNR500, several WordPress portfolio lists, BDC, Alteria,
  HongShan, SBI): 3,970 rows in `scratch_final/HELD_feed_rows.jsonl`; companies already researched stay, but a figure whose source
  is a feed address counts for nothing (`score.FEED_HOST`), which moves about 278 companies to Verification Required until a page
  states a figure (verification files w74-w83 queued for 368 of them);
  kept: official open-data services (class A: brreg, IFC, IATI, Estonia, Latvia, datos.gov.co, ATO, the French register, SEC adviser
  search), the Inc42 RSS feed, and the six v02 site maps (their sites answer curl's own agent).
  Said with the 06:24 file (30 Nov), in which 121 ranked companies of the 05:18 file are held and 103 moved to Verification
  Required; verification files w74-w84 had already put most feed-figure companies back on a page-stated figure. The user decides: delete or keep the quarantined rows; whether class B feeds may be read
  (then set `score.FEED_HOLD = False` and put the HELD rows back); whether class A stays. Do not loosen any of it yourself.
  Added 30 Nov 08:10 UTC (the audit had missed it; a researcher flagged it): the Istanbul Chamber of Industry's 500 and Second
  500 tables (iso500.org.tr) were read through the site's list API by k24_registries_mea and y03b. Class B: 756 discovery rows
  held, and a figure citing the two list pages counts for nothing (25 ranked companies of the 07:22 file moved to Verification
  Required; said with the 08:16 file). A figure on a company's own iso500.org.tr page, or in the published first-500 PDF, counts.
  A sweep's notes saying "API", "table service", "GetList" or "feed" are the thing to grep for before its rows are queued.
  Also missed and added 30 Nov 09:05: the Actis portfolio (v15_africa, 58 rows, a WordPress portfolio feed; the row source said so).
  Also: a figure a researcher saw only in a search-result summary is not read on a page: `tools/snip.py` lists such records after
  each wave; re-mark the figure `kind: estimated`, `source: 'search snippet of <url>'`.
- Two build mistakes found on 30 Nov 2026, both fixed, both to watch for:
  (1) a verification patch that carries a page-stated figure AND `void_fin` for the same metric loses the new figure too
  (`build.apply_patch` adds, then voids): write the void on one line and the figure on a later line of the same ver file (see
  Sofgen in `ver_z08.jsonl`), or leave `void_fin` out when the old figure is already marked unverified;
  (2) `dedupe_apply.py` kept an older-sheet row over a researched row when the older row scored higher, which dropped the
  company from the research-only file (five cases: Lalamove, POSCO E&C, Axiom Math, Ambience, Cypress Creek): a researched
  row now always wins. The "master pairs" the reviewers decide include older-sheet names, so a SAME decision there does not
  always mean the company is on the user's master: read `dedupe_decisions.jsonl` before telling the user a repeat was avoided.
- Same-brand subsidiaries (30 Nov 2026): a company wholly owned by a listed parent and trading under the parent's brand is not a
  separate non-public prospect and comes off (`manual_dups.json`, kind "out": Chase UK, BNP Paribas Fortis, Starbucks Coffee Japan,
  DL Construction, then Cognac Rémy Martin, Bandai Namco Filmworks, Nipro Pharma, Hanwha Asset Management, Hanwha Life Financial
  Service, SOMPO Care, HomeGoods). A subsidiary with a brand of its own stays, with the parent marked. This has NOT been applied
  across the whole list (Heineken México, Berkshire Hathaway GUARD and the like are still on it): the user was told on 30 Nov and
  asked whether all such rows should go. Do not run a list-wide removal before they answer.
- A fact checker does not know which sites refused earlier researchers: on 30 Nov the z09 checker read manutan.com with curl
  after two researchers had met a bot check there (the read was thrown away). Every fact-check prompt must say: a site that the
  record's notes name as refused stays off limits.
- An interim build with `--hold` also takes off rows the user already has when new research creates an unreviewed name-overlap
  pair with them (17 rows on 30 Nov 08:15), and a row whose one source is a ranking page drops out once 15 records share that
  page (18 rows). Diff every build against the last file sent (ranked to verification, ranked to gone, with the reason for each)
  and SAY SO: the user must not find rows missing without having been told.
- Before every send: `brandprofile/v2/tools/diffsent.py <new.xlsx>` (venv python, -I). It compares the new workbook with the last one
  sent (the reports/ copy) and gives a reason for every row that left. On 30 Nov 10:15 it showed three rows lost to build errors:
  a new record named "Operative" pulled a ranked row into The Co-operative Group (both names reduce to the key "operative"), and
  every name with no Latin letters shared one empty key. Both are fixed (`build.py` merge step, `consolidated.nkey`); the file
  sent at 10:16 still lacks Operative (formerly SintecMedia) and 中乔体育股份有限公司: the next file must bring them back, and the user
  was told. A "?" line from diffsent.py is an unexplained loss: find it before sending. `tools/cmp_xls.py` needs the venv python.
- Never put `rm` inside a `bash -c` string or a background chain: the session's safety check refuses the whole command (10:12 on
  30 Nov). `to_xls.py` overwrites its output, so no removal is needed. Run long chains with the Bash tool's own background option.
- Access wording added 30 Nov (qh.py and prompts): a failed or rate-limited WebFetch safety check is not a go-ahead to read the
  site with curl; an HTTP 429 is a refusal. A read obtained that way is not used (Yarych Confectionery, h454).
- RESEARCH STOPPED on 30 Nov 2026 at about 10:42 UTC: the account's weekly limit for the Opus model ("You've hit your weekly
  limit · resets Dec 7, 4am (UTC) · out of usage credits"). The allowance that reset at 04:00 that morning lasted under seven hours
  at twenty Opus researchers, and the next reset is a WEEK away. A one-word probe showed the Sonnet model still runs. Continuing
  on Sonnet would draw on the allowance this session itself runs on, so it is the user's decision: asked on 30 Nov 11:25 (continue
  on Sonnet at a lower pace, add credits, or wait for 7 Dec). Until they answer, launch nothing. Cut-off keys h500 to h513 and
  z12_final_checks are at the head of `batches/b03/pending.txt`; check-ins: 1 Dec 00:10 UTC (Crunchbase cross-check from this session
  only) and 7 Dec 04:15 UTC (resume). When research resumes, run FIFTEEN at once, not twenty: with twenty the shared page reader's
  safety check was rate-limited and "no page" rows rose from about 10 to 25-39 a file.
- RESEARCH RESUMED on 7 Dec 2026 04:24 UTC after the weekly reset (the user had not answered the 30 Nov question; the plan given
  to them was to resume after the reset; they were told at once and can say stop). Fifteen at once; state and the cycle to follow:
  top of `brandprofile/v2/CHECKPOINT.md`. The session had slept from 1 Dec 17:46 to 7 Dec 04:15 with a finished real estate file
  unsent: a check-in delivered five days late is possible, so never leave a built file unsent at the end of a step.
- INTERIM FILE OF 7 Dec 2026, sent 05:38 UTC as one .xls (the first since 30 Nov): 19,641 qualified (Tier 1 209, Tier 2 799,
  Tier 3 3,338, Tier 4 6,608, Tier 5 3,650, no tier 5,037), Verification Required 12,828; coverage workbook 05:44 (register
  117,045, not yet researched 64,266; it read four more finished files than the list, and the user was told); list page
  republished (the Artifact tool wants the published `brands.json` READ first: `action read`, `path brands.json`, then publish).
  Changes made that day, all in `batches/b03/launch_log.md`: (1) `score.metrics` takes the LARGEST page-stated equity figure
  (cumulative funding), other metrics still the latest; (2) `tools/sumrounds.py 522 535` before every build (my launch text for
  those files had wrongly told researchers not to add rounds; rule 3 of `brief_b04.md` says add them); (3) `build.pkey`: a patch
  for a name with no Latin letters is filed under the name itself (before, one such patch hit every such record and a 'drop'
  for an Arabic-named company took 中乔体育 off a build; caught by diffsent, never sent); (4) fact checks z12 and z13 applied,
  duplicate reviews d45 to d48 applied. About 45 rows of that file carry a researcher's question not yet checked (fact checks
  z14 and z15 running: apply `scratch_final/decisions_z14.jsonl` and `decisions_z15.jsonl` as `ver_z14.jsonl` / `ver_z15.jsonl`,
  `manual_dups.json` and `hold_extra.txt` before the next file). New compliance holds for the user's decision: OLA Energy,
  Movilnet, Juul Labs, StepFun, Baicells, Mellow.io (origin unconfirmed), Maadiran Group (Iran-based per the researcher; it was
  on the Verification Required tab of the 05:38 file). Launch wording for researchers: the one in `launch_log.md` ("Funding
  follows rule 3 of v2/brief_b04.md ... Registered capital is not equity funding"). A researcher who writes that hosts "must be
  allowed in the network settings" is reporting, not asking: never change settings for that.
- 8 Dec 2026 (session switched by the user to Opus 5.5; the private research stays stopped until 14 Dec unless the user says
  otherwise; the cut-off keys are at the head of `batches/b03/pending.txt` and a check-in is set for 14 Dec 04:15 UTC).
  The user asked "are there any new brands you can generate both private and public that have met my parameters since the last
  list". PRIVATE: sent `reports/F1-New-Brands-Since-7-Dec.xlsx` (only what is new since the 7 Dec file: 154 qualified, 333 to
  verify, plus a "Changes to the 7 Dec File" tab); the full 7 Dec file stays the record diffsent compares with. PUBLIC: the user
  said "Start the public check". Done in `public35/pc/` (brief `brief_pc.md`, lookup `public35/inpool.py`, scoring `pc_build.py`
  with the 19 Nov rules of `np_build.py`): twelve researchers checked the 170 listed companies the private research had set aside
  and that could not be matched to the 24,554-company public pool. Sent `reports/F1-Public-Companies-New-8-Dec.xlsx` as one .xls:
  41 new listed companies that meet the 19 Nov parameters (Large 8, Mid-Level 10, Challenger 7, Emerging 4, Strategic
  Exception 12; High 20, Medium 12, Lower 9), Below Threshold 25, "Now Private - Check" 18 (taken off their exchange or never
  listed: candidates for the private list, not assessed), Checked - Not Added 86 (51 already on the public lists). Lessons:
  the public pool lacks many Taiwanese, Latin American, Romanian, Croatian, Baltic, Moroccan and recent-IPO companies (Asia Vital
  Components, Winbond, Phison, Lenskart, Meesho, Soriana, Safaricom ...); name matching alone both misses and invents matches,
  so the lookup matches by ticker or exact name within the same country (a name-only match had put Poland's STS Holding on a
  German STS); an item read on a pay-walled page (even a headline) is dropped by the build (`pc_build.DROP_HOSTS`).
- 14 Dec 2026: research RESUMED at 04:25 UTC after the weekly reset (fifteen cut-off keys, researchers on the model whose allowance
  reset, not the session's Opus 5.5). The session had moved to a new container: the scratchpad venv (openpyxl, xlrd) is GONE, so
  builds, to_xls/cmp_xls and the list page cannot run until it is recreated; the user was asked before reinstalling.
  LESSON (cost the 8 Dec queue edits, log lines and the Baiwang removal): `tools/snap.py` sets git's skip-worktree flag on every
  research file it commits, so a later hand edit of a file under `batches/b03` (pending.txt, launch_log.md, manual_dups.json ...)
  is invisible to `git status` and `git add -u`, and the stop hook does not see it. After such an edit run
  `git update-index --no-skip-worktree <file>`, `git add -f <file>`, commit, and check `git log -1 --stat`.
- DATA LOSS FOUND 14 Dec 2026 04:45 UTC (told to the user at once): because of the skip-worktree flag above, 118 of the 151 research
  files with a reported count (h46 onwards, 28 Nov to 7 Dec) were committed ONCE, early, and never again; their later lines lived
  only on the old container's disk, which is gone. Saved: about 2,628 of 5,240 MAIN lines and 2,054 of 3,937 WATCH lines in those
  151 files; files without a reported count are probably affected too. Old researcher transcripts did not carry over, so the lines
  cannot be recovered from logs. What is intact: every workbook sent to the user (reports/), the CHECKPOINT and CLAUDE notes, the
  verification and decision files committed explicitly. A build from the repository now would drop thousands of rows the user has:
  DO NOT send a fresh build until the user decides between carrying rows over from the last sent workbooks (reports/
  F1-New-Brands-Research-Only.xlsx of 7 Dec plus F1-New-Brands-Since-7-Dec.xlsx) and re-researching. snap.py no longer sets the
  flag (fixed 04:40); an autosave loop commits research files every two minutes while researchers run.
- 14 Dec 2026, second loss found (by the h587 researcher): the quarantine and held files (`scratch_final/QUARANTINED_*`,
  `HELD_*`) were never committed, so the queue lost its filter and today's files h567 onward carried leads from quarantined or
  held sources again. Rebuilt with `tools/feedq.py --apply` plus a hand pass for the access-audit sites, and COMMITTED this time;
  37 such names already handed out are in `hold_extra.txt`, and running researchers h588 to h597 were sent their skip lists.
  Launch wording since 05:05 also tells researchers not to research a lead whose only source is a held one. Rule: any file the
  build or queue depends on must be committed, not left in a scratch folder.
- A merge of two records of one company keeps the pages of both and fills the winner's empty fields from the other (build.py,
  30 Nov 11:13). Side effect to expect and to say: a note only one record had now counts. Axéréal left the 11:17 file that way
  (a 2025 loss and a removed president, in a record that had lost the merge, make it "insufficient capacity"); the user was told.
- Crunchbase cross-check, 1 Dec 2026 (the trigger I had set; validation only, the fourth instruction stands: nothing depends on it).
  Four searches, 10,683 rows in `brandprofile/v2/discovery/crunchbase/cb_*.jsonl` (`tools/cbsave.py`, `cbcheck.py`, `cblead.py`);
  428,610 of the month's 500,000 data tokens used, 71,390 left until 1 Jan 2027 for spot checks. Of 8,323 private, active
  companies with cumulative equity of USD 100M+: 2,209 on the master, delivered, F1 or listed; of the other 6,114 the research's
  own streams had reached 2,229 (36%), 2,520 were known only from the user's older sheet (itself built from Crunchbase searches at
  USD 150M+), 189 only from set-aside leads, 1,176 (19%) were in no file, 1,022 of them between USD 100M and 150M (39% of that
  band). The revenue search (USD 10bn+, 2,190 rows) is not a usable measure: Crunchbase puts a group's revenue on its units.
  The rows are leads in the register (stream "Crunchbase") and `queue.py` reads them (streams cb_new and cb_older); none is
  researched and nothing was queued, because research is stopped. A Crunchbase figure is a database row: it counts for nothing
  until a page states it; researchers do not fetch crunchbase.com. The prospect list did not change (diffsent: no row moved), so
  only the coverage workbook was re-sent (register 116,846, not yet researched 66,531, new tab "Crunchbase Cross-Check").
  66 of the 196 feed-held companies are also in Crunchbase: told to the user; they stay held until the user decides.
- LUXURY REAL ESTATE DEVELOPERS, 1 Dec 2026 (a separate sector list, not part of the new-brands run). The user, verbatim: "You can
  do it after Dubai. Draft at least the top 75 luxury real estate developers, residential and commercial, each uh, across different
  markets, public and private. Because and yeah, do a very deep research and give me the most qualified prospects that would be a
  good fit for Formula One based on the parameters that were shared, and of course for real estate." My reading, told to the user and
  NOT yet confirmed: Dubai and the UAE first, then every other market; at least 75 in total; listed and unlisted, residential and
  commercial; developers already on their sheets ARE included (sector view) with a column saying so; current F1 partners on their
  own tab. Everything is in `brandprofile/v2/sector_re/` (`launch_log.md` is the record): `seeds.py` (828 names, leads only),
  `brief_deep.md`, `prep_deep.py`, `nxd.sh`, `prep_check.py`, `review.json` (MY reading of distress and compliance notes, units,
  holds, listing corrections, names kept off the Top 75 tab), `build_re.py <xlsx>` (venv python, -I). Sent 12:57 UTC as one .xls:
  `reports/F1-Luxury-Real-Estate-Developers.xlsx`, 258 ranked on 14 market tabs (public 124, private or state 134; 137 on none of
  their sheets), a "Top 75 Prospects" tab (the 75 highest scores among records researched in depth), Verification Required 13,
  Current F1 Partners 4, Looked At - Left Out 95, Named - Not Yet Researched 210. Tabs are tier-first like the lead workbook.
  Lessons: (1) researchers ran on Sonnet (Opus allowance used up until 7 Dec) and a Sonnet agent stops after three to five
  minutes: give each SEVEN named companies and an a-to-f checklist, never a whole market; (2) the session's 200 web searches ran
  out at about 12:50, so the markets researched last have no sponsorship search; (3) an independent check of the top 44 rows
  found about a third of the claims unsupported on the cited page: check the top rows before every send; (4) "none found" in
  `distress` or `compliance` is not a finding: `review.json` decides, and the build prints UNREVIEWED lines to read; (5) researchers
  wrote "subsidiary of listed group" for companies that are listed themselves and "state-owned" for pension-fund owners: compare
  the Public or Private column with the ticker column before sending (I sent a first card at 12:54 with six such errors and a
  corrected one three minutes later). Open with the user: whether the reading above is right; Pafilia (sales office in Russia) and
  The Trump Organization (political exposure, civil fraud judgment as reported) are held for their decision; Witkoff and Kushner are
  ranked with a political-exposure note; whether Société des Bains de Mer (Monaco GP, through the organiser) and Fontainebleau
  (Las Vegas GP event partner 2024) count as current F1 partners (not confirmed on a partner page; DAMAC with Red Bull Racing and
  Aldar with the Abu Dhabi GP are).
  TOP-UP, started 1 Dec 17:30 UTC, sent 7 Dec 04:19 UTC (the session went idle for five days with the file built and unsent: when
  a file is ready, SEND it before any further polishing). Corrected copy, same file name in `reports/`: 259 ranked, Verification
  Required 12, Top 75 with seven names changed (out: Crescent Real Estate, Prestige Estates, Crown Resorts, Azizi, Lamda, Al Habtoor,
  Keystone / Rustomjee; in: Sekisui House, Dubai Holding Real Estate, SM Prime, Grupo Puntacana, Scentre Group, BIM Group,
  Consultatio). What was done: a search pass for 13 assignments (`brief_topup.md`, `prep_topup.py`, records `t_d_*.jsonl`), a second
  F1 partner check (`z_re_f1b.jsonl`: DAMAC and Aldar current; SBM only an institutional partner of the Monaco organiser; nothing
  for Fontainebleau after 2024; ROSHN, NEOM, Related, Landsec not current F1 deals), a second independent check of 41 top rows
  (`prep_check2.py`, `prep_correct2.py`, records `u_re_*.jsonl`; 72 of the Top 75 are now checked), and my review keys `fin_cut`,
  `fin_usd`, `fin_src`, `signals_unread`, `spons_past`, `spons_minor` (see `review.json` `_about`). Build rules added: a sponsorship
  whose only source is a search summary does not count; `spons_minor` stops one word (title, Olympic, World Cup) making a small deal
  "top-tier"; later record files win (t_ over c_, u_ over t_). Open with the user: Crown Resorts is off the Top 75 because two
  searches call Crown Melbourne an Event Supporter of the 2026 Australian Grand Prix and neither page would open (404): if they
  confirm it, it moves to the F1 partner tab. Still not done: the 210 named developers not researched, the 16 first-pass rows, a
  check of the ranked rows below the top 80, the `spons_minor` review of the networking and marketing lists (not run there).
- COMPUTER NETWORKING PRODUCTS, 1 Dec 2026 (a second sector list, same pattern as the real estate one). The user, verbatim, 13:20
  UTC: "COMPUTER NETWORKING PRODUCTS TOP 100", then "ACROSS ALL TYPES OF COMPANIES". My reading, told to the user and NOT yet
  confirmed: the 100 best Formula 1 prospects among companies whose business is networking products, of every kind (equipment,
  security, chips, optical, cabling, broadband equipment, wireless, software, test, distribution, contract makers) and every
  ownership (listed, private, state, subsidiaries with their own brand); companies already on their sheets are included with a
  column saying so; current F1 partners on their own tab. Everything is in `brandprofile/v2/sector_net/` (`launch_log.md` is the
  record): `tasks.py` (34 assignments of seven named companies), `brief_net.md`, `prep_net.py`, `nx.sh`, `prep_check.py`,
  `prep_correct.py`, `review.json` (MY reading: distress and compliance notes, holds, units, listing and ownership corrections,
  parent figures dropped, names kept off the Top 100 tab, product evidence I added), `later.jsonl`, `build_net.py <xlsx>`
  (venv python, -I). Sent 13:51 UTC as one .xls: `reports/F1-Computer-Networking-Products.xlsx`, 179 ranked on 13 type-of-company
  tabs (public 103, private 65, subsidiaries 11; 49 on none of their sheets), a "Top 100 Prospects" tab, Verification Required 16,
  Current F1 Partners 7 (Cisco, HPE with Aruba and Juniper, Extreme, Zscaler, Cato, Belden through Ruckus, Amphenol through
  CommScope), Looked At - Left Out 36, Named - Not Yet Researched 36. The whole run took 30 minutes: 34 Sonnet researchers (six
  searches each, fifteen at once), then an independent check of the top 126 rows (about two thirds of claims confirmed) and
  correctors, with the checkers started while the last researchers were still running.
  What worked and should be repeated: (1) one agent reads the F1 and team partner pages and the checkers compare against that
  file (`f1_team_partners.jsonl`), instead of a search per company; (2) one agent checks the official US lists and I hold the
  named companies for the user's decision; (3) `review.json` keys `fin_drop` (a parent group's figure must not set a subsidiary's
  tier), `not_top` (a diversified group in which networking is a small or unstated part stays off the Top 100 tab, with a note
  on its row), `listing_fix` with `pp` (an owner not confirmed on a page is labelled so), `researched_as` (a company renamed since
  the seed list). Mistakes of mine to avoid: seed hints were out of date for a sector with many deals in 2025-26 (CommScope became
  Vistance and sold Ruckus to Belden; Spirent, Kentik, Celestial AI, LANCOM were absorbed; Hughes and Cambium went bankrupt): the
  brief told researchers to confirm name, owner and status first, and that caught them; three attached November records were
  other companies (STL, ITI, NEC): the prompt says to check it is the same company.
  Open with the user: whether the reading is right; six companies held for their decision because of a United States government
  designation (Huawei, Quectel and Baicells on the Defense Department 1260H list of 7 Jan 2025, read in full; TP-Link Technologies
  and Zhongji InnoLight on the 10 June 2026 version as read through the page reader; Suzhou Centec on the Commerce Entity List per
  a Federal Register notice); the Entity List and the FCC Covered List themselves REFUSED automated access, so ZTE, FiberHome and
  the other Chinese companies carry a note that those lists were not read; Teltonika is ranked with a note on a Russia-diversion
  report; McLaren, Ferrari and Cadillac partner pages could not be read (the November roster covers them). Not done: sponsorship
  searches for some assignments (the 200-search allowance was spent on research), a check of the 53 ranked rows below the top
  126, the 36 named companies not researched.
- MARKETING AND CLOUD COMMUNICATIONS, 1 Dec 2026 (a third sector list, same pattern). The user, verbatim, 15:10 UTC: "TOP 100
  MARKETING RELATED COMPANIES (CLOUD COMM, CPASS, ETC) DONT INCLUDE NAMES FROM THE LAST LIST SHARED". My reading, told to the user
  and NOT yet confirmed: the 100 best Formula 1 prospects among marketing and customer-communication technology companies (CPaaS
  and messaging, cloud phone and contact centre, customer engagement and marketing automation, CRM and customer data, ad tech, ad
  measurement, social and content, conversational AI and customer service, loyalty and reviews, sales engagement, events and
  video), every ownership; agencies are not in scope; "the last list shared" is the computer networking workbook sent at 13:51
  (all 274 names on any of its tabs are kept out: `sector_mkt/exclude_names.json`, enforced in `prep_mkt.py` and `build_mkt.py`);
  companies on their other sheets ARE included, with a column saying so; current F1 partners on their own tab. Everything is in
  `brandprofile/v2/sector_mkt/` (`launch_log.md` is the record): `tasks.py` (32 assignments of seven names), `brief_mkt.md`,
  `prep_mkt.py`, `nx.sh`, `prep_check.py`, `prep_correct.py`, `review.json` (MY reading), `build_mkt.py <xlsx>` (venv python, -I).
  Sent 15:40 UTC as one .xls: `reports/F1-Marketing-and-Cloud-Communications.xlsx`, 190 ranked on 10 type-of-company tabs
  (public 43, private 131, subsidiaries 16; 81 on none of their sheets), a "Top 100 Prospects" tab (public 37, private 58,
  subsidiaries 5; only 21 on none of their sheets), Verification Required 5, Current F1 Partners 9 (Infobip with Haas, Tata
  Communications, Genesys with Ferrari, Freshworks and Medallia with McLaren, Klaviyo with Williams from 2027, SAP with Mercedes,
  Rokt and its unit mParticle with Red Bull Racing), Looked At - Left Out 23. The run took 35 minutes: 32 Sonnet researchers,
  three check rounds covering 131 companies and every Top 100 row (about 883 claims, about 680 confirmed), ten correctors.
  New review keys, to reuse: `fin_cut` (one figure that is not a year's result or not the company's own size: a quarter, nine
  months, guidance, the price of a company it BOUGHT), `fin_ok` (ZoomInfo: the scorer's database filter matched the company's own
  name), `spons_note`, and `not_f1` now rewords the on-sheet cell. LESSON: `score.metrics` takes the LATEST figure per metric, so a
  quarter or a nine-month figure beats the last full year and a purchase the company made beats its own valuation: before every
  sector build, list part-year figures and deal values among the counted figures (the scan is in `sector_mkt/launch_log.md`,
  script `brandprofile/v2/tools/scan_fin.py <sector folder> <globs>`) and decide each in `review.json`. Run on the networking list
  the same hour: a corrected copy went out at 15:42 UTC (AudioCodes: full-year revenue instead of nine months, Tier 5 to 4;
  Forcepoint: the price of the government business it SOLD had counted as its size, now no tier; a wrong "older than three
  financial years" note reworded on 12 rows; same 179 companies). Run on the real estate list and applied in the corrected copy of 7 Dec (nine rows: a planned investment, one purchase,
  cumulative investments, contracts awarded or one quarter had counted as the developer's size). Also: a figure taken from the user's November public workbook has
  no web address and the scorer then says "older than three financial years": `build_mkt.assess` corrects that wording.
  Decisions of mine the user may overturn: Fin (formerly Intercom), Contentful (both Salesforce) and Semrush (Adobe) are left out
  as units of current F1 partners; Braze and Cresta (Salesforce has signed to buy both, not closed) are ranked but kept off the
  Top 100, as are Comarch (loyalty is one line of a wider software group), DoubleVerify (Nielsen bought it on 30 Nov 2026), ON24
  (Cvent) and Adjust (AppLovin); CM.com is ranked as a prospect because its Dutch Grand Prix deal ended with the last race in 2026.
  Open with the user: whether the reading is right (the other reading of "the last list shared" would be their own sheets: the
  "Already on Your Sheets?" column filters to the 81); whether a driver deal counts as an F1 partnership (SurveyMonkey sponsors
  Alex Albon and is ranked); Nielsen's revenue is FY2021 (no later figure on a page). Not done: 60 ranked rows below the Top 100
  have no independent check; McLaren, Ferrari and Cadillac partner pages could not be read (Rakuten's reported Ferrari deal from
  2027 is unverified; Rakuten Advertising is left out); a researcher fetched crunchbase.com/robots.txt once (nothing used).
- RESEARCH STOPPED again on 14 Dec 2026 at about 05:45 UTC: the researchers' model hit its weekly limit ("resets Dec 21, 4am
  (UTC)"), after 89 files in about 80 minutes at fifteen at once. Cut-off keys at the head of `batches/b03/pending.txt`; the
  check-in is set for 21 Dec 04:15 UTC; the state is at the top of `brandprofile/v2/CHECKPOINT.md`. Continuing earlier on another
  model draws on this session's own allowance: the user's decision (asked 14 Dec 05:50). Also learned that morning: the k27b
  korcham hold had been lost with the old container (restored and committed); a researcher launched before a wording change acts
  on the old wording (cnpp.cn leads set aside as held: re-queued); three researchers re-requested a site once after its refusal
  (nothing read): the launch wording now says "not even once to re-check" and asks for a running list of refused hosts.
- RESEARCH RESUMED on 21 Dec 2026 04:15 UTC after the weekly reset (no message from the user since 8 Dec): the 15 cut-off keys
  relaunched, fifteen at once on the researchers' model, autosave loop running, check-ins re-armed with send_later. Still no build
  or send until the user answers carry-over and venv. State: top of `brandprofile/v2/CHECKPOINT.md`.
- RESEARCH STOPPED on 21 Dec 2026 at about 05:37 UTC on the researchers' weekly limit ("resets Dec 28, 4am (UTC)"), after 102
  files in about 80 minutes. Cut-off keys h733, h736 to h749 at the head of `batches/b03/pending.txt`; autosave stopped; check-in
  28 Dec 04:15 UTC. The do-not-request list of the launch wording grew to altor.com, vanparys.be and portugalventures.pt.
- 28 Dec 2026: research resumed 04:15 and STOPPED at about 07:12 UTC on the researchers' weekly limit ("resets Jan 4, 2027, 4am
  (UTC)"), after h733 and h736 to h948 (about 200 files in three hours). Twelve cut-off keys at the head of `batches/b03/pending.txt`;
  check-in 4 Jan 04:15 UTC (`trig_01P2vyggaYyrnzKW5m944xTa`). The register's tier 0 and tier 1 leads are used up: from h949 the
  queue holds leads with no figure or source (`tools/qh.py <n> <files> --all [--min-like N]`). The commit and push were refused
  by the session's auto-mode check from 06:16 (35f3ccd3) until the stop (then pushed, 91e97d1d); never worked around: never use `nx.sh` or the autosave loop for
  it (both commit). The launch wording grew (all in `launch_log.md`): one page of a new site first, every company of the same
  group and the owner's site after a refusal, secondary shares are not new equity, a figure's months, AUM alone is not MAIN,
  operating profit is not EBITDA, Beauhurst and TipRanks are database rows, a redirect is not proof of a takeover. Asked the
  user: MasOrange (batch 2) is now Orange Espana, wholly owned by Orange: remove it? Mercuryo is held (owner and origin unknown).
- Compliance holds are the user's decision, not mine (hold_extra.txt, lines marked [USER DECISION]): SPI Group (Stoli), DST Global
  (founder Yuri Milner; Cayman-based), Citgo (still owned by PDVSA, under US sanctions), Khortytsia (Ukrainian-owned; the owner's past
  Russian business). They stay off every file until the user says; told on 30 Nov 09:10.
- Never invent figures, owners, signals or sources. Say what was and was not completed.
