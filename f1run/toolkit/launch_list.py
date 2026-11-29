# Prints the agent prompt for a chunk id (keeps prompts identical). Usage: python3.13 -I fb/launch_list.py 10 19
import sys
S='/tmp/claude-0/-home-user-rg42/bea3638a-9cd1-5978-aed5-ea75f3313425/scratchpad'
for i in range(int(sys.argv[1]), int(sys.argv[2])+1):
    c=f'fb_{i:03d}'
    print(f"Your full task instructions are in the file {S}/fb/prompts/{c}.txt . Read that file first and follow it exactly. It points to the brief, the grid roster and your list of 10 brands (fb/chunks/{c}.json in the same scratchpad), and names the output file (fb/rows/{c}_rows.json). This is research and writing of Formula 1 sponsorship outreach email fields for 10 listed companies, plus a chance-of-signing score for each. Privacy: never put any personal detail about the user into a web request. Save progress after every 3 brands and return a one-line summary, not the JSON.")
