#!/bin/bash
# nx.sh "<note on the finished key>": logs the note, pops the head of pending.txt, prints NEXT=<key> (its input and prompt are already written by prep_net.py)
cd "$(dirname "$0")"
[ -n "$1" ] && echo "$(date -u +%H:%M) done: $1" >> launch_log.md
k=$(head -1 pending.txt)
if [ -z "$k" ]; then echo "NEXT="; exit 0; fi
tail -n +2 pending.txt > pending.tmp && mv pending.tmp pending.txt
echo "$(date -u +%H:%M) launched: $k" >> launch_log.md
echo "NEXT=$k"
