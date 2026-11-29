#!/bin/bash
# nx.sh "<note on what finished>" : logs it against the key at the top of pending.txt, removes that key, prints it
cd /home/user/rg42/brandprofile/v2/batches/b03 || exit 1
k=$(head -1 pending.txt); [ -z "$k" ] && { echo "PENDING EMPTY"; exit 0; }
[ -f prompts/$k.txt ] || { echo "NO PROMPT FILE for $k"; exit 1; }
sed -i '1d' pending.txt; echo "launched: $k | finished: $1" >> launch_log.md
echo "NEXT=$k left=$(grep -c . pending.txt) time=$(date -u +%H:%M)"
