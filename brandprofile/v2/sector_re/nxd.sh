#!/bin/bash
# nxd.sh "<note on the finished key>": logs the note, pops the head of deep_pending.txt, prepares its input, prints NEXT=<key>
cd "$(dirname "$0")"
[ -n "$1" ] && echo "$(date -u +%H:%M) done: $1" >> launch_log.md
k=$(head -1 deep_pending.txt)
if [ -z "$k" ]; then echo "NEXT="; exit 0; fi
tail -n +2 deep_pending.txt > deep_pending.tmp && mv deep_pending.tmp deep_pending.txt
python3 prep_deep.py "$k" | tail -1
echo "$(date -u +%H:%M) launched: $k" >> launch_log.md
echo "NEXT=$k"
