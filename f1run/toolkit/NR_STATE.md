# F1-New-Brands-Research-Only-2 (sheet 1qR4zcgmrmQrW8yMAmnmOwb04UNWpSakAhjiopgt_VsU, 30 Nov 2026) - job state
User asked (30 Nov): "create email templates as per the instructions that are assigned, the latest instructions" = same process as the
Final Public Batch: v9 template (Arial 12), research per brand, chance-of-signing score, ONE ranking, batches of up to 40 contacts,
CHECK FIRST folders, TEMPLATE ONLY folder, up to 5 contacts per brand (CEO or senior decision maker plus global marketing).
328 brands on 6 tabs (all marked x or X), 219 private. 58 have an earlier template (rebuild). 50 have saved contacts.
Contacts: user chose "Top up now" (about 1,500 Apollo credits approved, 30 Nov). Account had 226 credits before the top-up.
Company-name searches (/mixed_companies/search) cost about 1 credit each; people search is free; enrichment 1 credit per person.
NEVER copy nr/prior.json or nr/contacts/* to the repo (they hold contact emails).

## Files (scratchpad)
- nr/src/sheet.xlsx (downloaded with curl from the docs.google.com export URL), nr/parse_nr.py -> nr/items_all.json,
  nr/prior_nr.py -> nr/prior.json, nr/make_nr.py -> nr/items.json + nr/chunks/nr_000..032.json, nr_prompt.txt -> nr/prompts/nr_XXX.txt
- rows -> nr/rows/nr_XXX_rows.json. Contacts: nr_contacts.py (search | enrich --max N --min S | final | status | research 3 | extra).
- QC nr/qc_nr.py; audit nr/audit_contacts.py; drop nr/drop_enriched.py; builder nr/make_batch_nr.py -> batch_nr.py ->
  'NEW BRANDS RESEARCH 2 - Complete.zip'; verify: python3.13 -I verify_pkg.py "nr/build/pkg/New Brands Research 2 (best chance first)" <live>
