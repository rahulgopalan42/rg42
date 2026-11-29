# Final Batch of Public Companies (sheet 13bqIQ7lhppSd0ExrvZhKlbsJEmEg7OnEjLPc8-iEQq4, 29 Nov 2026) - job state
User wants: everything as usual (v9 template: Arial 12, opener with Mercedes, McLaren, Williams & Audi, short hook), up to 5 contacts per brand
(CEO or senior decision maker plus global marketing), max 40 contacts per batch, ONE ranking across the whole sheet by CHANCE OF SIGNING
(Batch 01 = best chance, last = weakest), check-first brands in their own folder at the end. All 1,055 unique brands (x and X are the same).
User answers 29 Nov: "I will top up credits" (up to 5 per brand, about 4,650 Apollo credits approved), whole-sheet ranking, X = same.
Apollo: REST with a key saved by the user as a network secret on the Default environment (host api.apollo.io, header X-Api-Key). The proxy
injects it; scripts send a placeholder. Never print or store a key. 830 credits on 29 Nov before this job; 138 used so far (fb/contacts/log.json).

## Files (scratchpad; mirrored to f1run/toolkit and f1run/runs/final_public_29nov)
- fb/items.json (1,055 brands), fb/chunks/fb_000..105.json (10 each), fb/prompts/fb_XXX.txt, rows -> fb/rows/fb_XXX_rows.json
- fb_prompt.txt = research prompt (new priority = {affordability 30, fit 30, appetite 25, open_door 15, score, reason})
- fb_contacts.py: `search` (free), `enrich --max N --min S` (credits, best score first), `final`, `status`. fb/tick.sh <max> <min> runs all + git push.
- batch_fb.py (from fb/make_batch_fb.py): builder -> 'FINAL PUBLIC BATCH - Complete.zip' (python3.13 -I batch_fb.py [--dry]); then verify_pkg.py.
- Before building: run calendar_fix.py / oxford_fix.py / and_fix.py on fb/rows/*.json, no_grid_fix (prefix differs: adapt), and a QC like qc13.py.

## Status at about 21:00 UTC 29 Nov: research complete, final build running
All 106 chunks done (000-067 on the main model, 068-105 on opus). 1,055 rows, 9 declined (ZTE, Quectel, Fiberhome, EchoStar, Asiana,
Standard BioTools, Braskem, FACC, Zijin). Getty Images kept as an on-hold build (user asked for it on 3 Nov). Contacts final: 4,109 people,
41 brands with none. Build: python3.13 -I batch_fb.py -> 'FINAL PUBLIC BATCH - Complete.zip'; verify_pkg.py "<pkg root>" 1046.
APOLLO CREDIT LESSON: /mixed_people/api_search is free, but /mixed_companies/search (the company-NAME fallback and the `research` command)
costs about 1 credit per call. This job logged 3,657 enrichment credits, but the account shows about 4,400 used in total (about 740 on
company searches). 226 lead credits were left at 21:00 UTC; the cycle resets 2 Dec 2026 16:31 UTC. Do not run `research` or the name
fallback again without counting those calls as credits and telling the user.
Hand-checked extra domains live in fb/contacts/extra_domains.json (`python3.13 -I fb_contacts.py extra`); wrong-company blocks in
fb/contacts/block.json; reviewed off-domain pairs in fb/contacts/audit_ok.json. Contact files stay out of the repo.

## Status at 18:45 UTC 29 Nov
The account hit the weekly limit for the main model again at about 18:30 UTC (all 20 agents failed, HTTP 429, resets 04:00 UTC 30 Nov).
User said "Run again". Research agents are now launched with model "opus" (Agent tool `model: "opus"`), which has its own allowance,
so the main model's allowance is kept for the build. Chunks 000-067 complete; 068-087 running on opus; 088-105 not started.
If opus agents fail on a limit too, wait for the reset and relaunch (never resume old agents).
User topped up Apollo: 4,385 lead credits at about 17:00 UTC; 2,345 used in this job so far (241 of them before the top-up); cycle ends
2 Dec 2026 16:31 UTC, so finish enrichment before then.

## Status at about 21:30 UTC 29 Nov
User topped up Apollo: 4,385 lead credits were left at 20:40 UTC (cycle ends 2 Dec 2026 16:31 UTC, so finish enrichment before then).
Now enriching every researched brand (`enrich --max N --min 0`), not only score >= 70. Credits used in this job so far: see fb/contacts/log.json.
Research: chunks 000-050 complete; 051-070 running or launched; 071-105 not started. Keep 20 agents running (hard limit), launch the next
chunk each time one finishes, with the standard prompt in this file's "To continue" note.
Loop after each few completions (run the steps as separate commands, never tick.sh):
  python3.13 -I fb_contacts.py search ; python3.13 -I fb_contacts.py enrich --max 400 --min 0 ; python3.13 -I fb_contacts.py final
  python3.13 -I fb_contacts.py research 3   (free: wider company-name search for brands with fewer than 3 contacts; then enrich + final again)
Contact audit (do it again before the final build): list kept people whose employer domain and email domain both differ from the brand
domain, read them, and drop wrong companies with  python3.13 -I fb/drop_enriched.py "<user_name>" "<org fragment | *fb>" "<reason>"
(this also writes fb/contacts/block.json so the picker skips that employer). Wrong companies found so far: K Line Europe GmbH (dental
aligners) for "K" Line; kubotastore.pl and Escorts Kubota for Kubota; MTG (other firms) for MTG Co.; FILA GROUP (Italian stationery) for FILA;
Smiths Detection for Smiths Group; Doosan Bobcat India. Bare "General Manager" titles are no longer picked.
QC: python3.13 -I fb/qc_fb.py [--fix] [--all]. Builder: python3.13 -I fb/make_batch_fb.py (regenerates batch_fb.py), then
python3.13 -I batch_fb.py [--dry]. Hold rule now also catches PENDING TAKEOVER / PENDING MERGER; brands with no contact go to their own
"TEMPLATE ONLY, no contacts" folders at the very end. Do not copy contact files to the repo (classifier denied it); rows and scripts only.
Declined so far: ZTE, Quectel, Fiberhome (US lists), EchoStar and Getty Images (Chapter 11), Asiana.

