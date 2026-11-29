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

## Research status at 16:45 UTC 29 Nov (paused: account hit its usage limit, resets Mon 30 Nov 04:00 UTC)
Complete chunks: 000-023, 027, 028, 029, 032. Partial (rows saved / 10): 024 (6), 026 (3), 030 (6), 031 (3), 033 (3), 034 (9), 037 (3), 038 (6), 039 (3).
Not started: 025, 035, 036, 040, 041, 042-105.
To continue: launch general-purpose background agents, max 20 at once (hard limit), one per chunk, with the standard prompt
("Your full task instructions are in the file <scratchpad>/fb/prompts/fb_XXX.txt ..."). For a PARTIAL chunk add: "The output file already holds
some finished brands from an earlier run that was cut off. Read it first, keep those rows exactly as they are, and build only the brands from
your chunk file that are missing from it." Do not resume the old agents (their context is large and no longer cached).
Each agent uses about 350k tokens and 25 minutes. After each wave run `bash fb/tick.sh 200 70` (search all new brands, enrich score >= 70).
When all research is done: enrich everything in rank order as far as credits allow (`enrich --max <balance> --min 0`), then build, verify, send.
Declined so far: ZTE, Quectel, Fiberhome (US lists), EchoStar (Chapter 11).
