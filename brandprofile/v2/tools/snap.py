#!/usr/bin/env python3
"""Commits and pushes the research files while researchers write them, and keeps `git status` clean in between.
Since 14 Dec 2026 it no longer sets skip-worktree (that flag hid later changes and lost most research lines when the container
was replaced); changed files are simply committed."""
import os, subprocess, sys, time
SP = os.path.dirname(os.path.abspath(__file__)); REPO = '/home/user/rg42'; BR = 'claude/f1-sponsorship-prospects-3esslw'
PATHS = ['brandprofile/v2/batches/b03', 'brandprofile/v2/discovery/clay', 'brandprofile/v2/discovery/crunchbase', 'brandprofile/v2/sector_re', 'brandprofile/v2/sector_net', 'brandprofile/v2/sector_mkt']      # sector_re: the luxury real estate list of 1 Dec 2026
MSG = "Batch 3 research snapshot\n\nCo-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01TE8a9ptd2NGPUtY6iZfzkb"
def git(*a, inp=None): return subprocess.run(['git', '-C', REPO] + list(a), input=inp, capture_output=True, text=True)
def scan():
    out = {}
    for p in PATHS:
        d = os.path.join(REPO, p)                              # top-level research files only: researchers' scratch folders and saved pages stay local
        for f in os.listdir(d):
            fp = os.path.join(d, f)
            if os.path.isfile(fp) and f.endswith(('.jsonl', '.txt', '.md', '.json')):
                st = os.stat(fp); out[os.path.relpath(fp, REPO)] = (st.st_mtime_ns, st.st_size)
    return out
stop = os.path.join(SP, 'snap.stop')
if os.path.exists(stop): os.remove(stop)
seen = {}                                                  # first cycle treats everything as changed, which also picks up anything missed
ONCE = '--once' in sys.argv                                # one pass and exit (the background loop is limited to two hours): state kept in snap.state
STATE = os.path.join(SP, 'snap.state')
if ONCE and os.path.exists(STATE):
    import json
    seen = {k: tuple(v) for k, v in json.load(open(STATE)).items()}
while not os.path.exists(stop):
    now = scan(); changed = [p for p, v in now.items() if seen.get(p) != v]
    if changed and not os.path.exists(os.path.join(REPO, '.git', 'index.lock')):
        z = '\0'.join(changed)
        git('update-index', '--no-skip-worktree', '-z', '--stdin', inp=z)          # untracked paths are ignored with an error line; fine
        git('add', '-f', '--pathspec-from-file=-', '--pathspec-file-nul', inp=z)
        if git('diff', '--cached', '--quiet').returncode != 0:
            git('commit', '-q', '-m', MSG, '--pathspec-from-file=-', '--pathspec-file-nul', inp=z)
        # 14 Dec 2026: the skip-worktree flag that was set here hid every later change to a committed research file from git, so
        # 118 research files kept only their first lines in the repository; files are no longer hidden
        for d in (2, 4, 8, 16):
            if git('push', '-q', 'origin', BR).returncode == 0: break
            time.sleep(d)
        seen = now
    open(os.path.join(SP, 'snap.last'), 'w').write(time.strftime('%H:%M:%S', time.gmtime()) + f' changed {len(changed)}\n')
    if ONCE:
        import json
        json.dump(seen if changed else {k: list(v) for k, v in seen.items()}, open(STATE, 'w')); print('snapshot pass: changed', len(changed)); sys.exit(0)
    for _ in range(36):
        if os.path.exists(stop): break
        time.sleep(5)
print('stopped')
