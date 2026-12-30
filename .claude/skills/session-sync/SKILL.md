---
name: session-sync
description: >
  Explain, check, or manually run the automatic session backup. Use when the
  student says "sync my session", "back up now", "is session-sync working",
  "why didn't my work get backed up", or asks what happens to their work when
  a chat's context window compacts or the chat is closed.
---

# Session sync

This isn't a skill you run step by step, it's mostly automatic. A hook (`.claude/hooks/session-sync.sh`, wired up in `.claude/settings.json`) fires every time a chat starts or resumes. It commits and pushes any uncommitted work to the student's own private GitHub repo (the one `connect-github` set up), so a session's work survives even if its context window compacts or the chat gets closed before they remember to save.

Tell the student this plainly if they ask: it backs up files on disk, not the chat transcript itself. Claude has no way to export the conversation itself, only what got written to files during it. So the real protection is still writing things down (handoff notes, client files, skills) as they go, this just makes sure whatever got written down actually reaches GitHub.

## Rules

1. No em dashes or en dashes.
2. Never claim it backed something up if you haven't actually checked `git log` or the push result.
3. Never push anything that hasn't passed the same safety check `connect-github` installs (`.githooks/pre-commit`). If a student asks you to bypass it, refuse and explain why.
4. It only ever pushes to the repo already connected by `connect-github`, verified private. It will never create a new repo or push anywhere else.

## If they ask "is this set up?"

It needs two things, already in place for anyone who ran `connect-github`:

1. `git remote get-url origin` returns something, i.e. GitHub is connected.
2. The repo is private. The hook checks this itself once (using `gh repo view --json isPrivate`) and caches the result in a local file (`.claude/.session-sync-private-ok`, gitignored, never pushed). If that file is missing, it'll check again on the next session start.

If `gh` isn't installed or they're not signed in (`gh auth status` fails), the hook stays silent and does nothing, on purpose. Never pushes without being able to verify privacy first.

## If they ask "why didn't it back up just now?"

Check these in order:

1. `git status` inside the repo, is there anything to back up at all?
2. Did the safety check block something? Run `python3 -I scripts/precommit_check.py` by hand and read what it says.
3. `git log -1` on the repo, does the last commit say "Auto session backup: ..."? If so it worked, check `git log origin/main -1` (or whichever branch) to see if the push also landed.

## If they want to run it manually right now

```bash
sh .claude/hooks/session-sync.sh
```

It's the exact same script the hook runs automatically, safe to run by hand anytime.

## What it is not

It is not a replacement for `handoff`. Handoff writes a human-readable note about what happened and what's next, this just makes sure files that already exist on disk reach GitHub. Keep doing both.
