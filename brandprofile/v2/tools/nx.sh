#!/bin/bash
# nx.sh "<note on what finished>" : logs it against the key at the top of pending.txt, removes that key, prints it
cd /home/user/rg42/brandprofile/v2/batches/b03 || exit 1
k=$(head -1 pending.txt); [ -z "$k" ] && { echo "PENDING EMPTY"; exit 0; }
[ -f prompts/$k.txt ] || { echo "NO PROMPT FILE for $k"; exit 1; }
sed -i '1d' pending.txt; echo "launched: $k | finished: $1" >> launch_log.md
# one snapshot pass (commit and push the research files that changed); the background loop is limited to two hours
python3 /home/user/rg42/brandprofile/v2/tools/snap.py --once >/dev/null 2>&1
echo "NEXT=$k left=$(grep -c . pending.txt) time=$(date -u +%H:%M)"
