#!/bin/bash
# Routine step: search new brands (free), enrich the top-scoring ones, save research rows and scripts to the repo.
# Contact data (names and emails) is NOT pushed to the repo; it stays in the scratchpad and goes to the user in the zip. Usage: bash fb/tick.sh <max_credits> <min_score>
S=/tmp/claude-0/-home-user-rg42/bea3638a-9cd1-5978-aed5-ea75f3313425/scratchpad; cd $S
timeout 500 python3.13 -I fb_contacts.py search 2>&1 | tail -1
if [ "${1:-0}" -gt 0 ]; then python3.13 -I fb_contacts.py enrich --max $1 --min ${2:-70} 2>&1 | tail -2; fi
python3.13 -I fb_contacts.py final | tail -1
python3.13 -I - <<'PY'
import json,glob,os
done=sorted(int(os.path.basename(f)[3:6]) for f in glob.glob('fb/rows/fb_*_rows.json'))
full=[]; part=[]
for i in done:
    try: n=len(json.load(open(f'fb/rows/fb_{i:03d}_rows.json')))
    except Exception: n=-1
    m=len(json.load(open(f'fb/chunks/fb_{i:03d}.json')))
    (full if n>=m else part).append(i)
print('chunks complete',len(full),'| partial or running',part,'| next unstarted candidates: highest file index',max(done) if done else None)
PY
cd /home/user/rg42 && cp $S/fb/rows/*.json f1run/runs/final_public_29nov/rows/ && cp $S/fb_contacts.py $S/batch_fb.py $S/fb/make_batch_fb.py $S/fb/tick.sh f1run/toolkit/ && git add -A f1run && git commit -q -m "Final public batch: research and contact progress (work in progress)

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QxiGiYZoWrs63N5DrrSBU6" && git push -q -u origin claude/f1-sponsorship-email-s5c362 2>&1 | tail -1; echo saved
