#!/bin/sh
# Auto session backup. Fires on SessionStart (new chat or resumed chat), wired up
# in .claude/settings.json. Commits and pushes any uncommitted work to the
# student's own private GitHub repo (the one connect-github set up), so a chat's
# work survives even if its context window compacts or the chat is closed.
#
# Silent no-op whenever it can't do this safely: no repo, no remote, no gh,
# not signed in, or the repo isn't verified private. Never pushes to a repo it
# hasn't confirmed is private.

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0
cd "$ROOT" || exit 0

MARKER=".claude/.session-sync-private-ok"

# Needs a remote, i.e. connect-github has already run.
git remote get-url origin >/dev/null 2>&1 || exit 0

# Verify (once) that the repo is private, then cache that locally. Re-checked
# only if the marker is ever missing, so this adds no delay on normal startups.
if [ ! -f "$MARKER" ]; then
  if ! command -v gh >/dev/null 2>&1 || ! gh auth status >/dev/null 2>&1; then
    exit 0
  fi
  PRIVATE="$(gh repo view --json isPrivate -q .isPrivate 2>/dev/null)"
  if [ "$PRIVATE" != "true" ]; then
    exit 0
  fi
  touch "$MARKER"
fi

# Nothing uncommitted, nothing to do.
if git diff --quiet 2>/dev/null && git diff --cached --quiet 2>/dev/null \
  && [ -z "$(git ls-files --others --exclude-standard)" ]; then
  exit 0
fi

git add -A >/dev/null 2>&1

# Run the same safety check connect-github installs (.githooks/pre-commit), so
# this automatic path can never push secrets, transcripts or personal data,
# even though nobody is watching it run.
if command -v python3 >/dev/null 2>&1; then
  CHECK_OUT="$(python3 -I "$ROOT/scripts/precommit_check.py" 2>&1)"
  CHECK_STATUS=$?
elif command -v python >/dev/null 2>&1; then
  CHECK_OUT="$(python -I "$ROOT/scripts/precommit_check.py" 2>&1)"
  CHECK_STATUS=$?
else
  echo "session-sync: skipped, Python 3 is needed for the safety check." >&2
  git reset >/dev/null 2>&1
  exit 0
fi

if [ "$CHECK_STATUS" -ne 0 ]; then
  echo "session-sync: skipped this backup, the safety check blocked something:" >&2
  echo "$CHECK_OUT" >&2
  git reset >/dev/null 2>&1
  exit 0
fi

git commit -q -m "Auto session backup: $(date '+%Y-%m-%d %H:%M')" >/dev/null 2>&1 || exit 0

if git push -q origin HEAD >/dev/null 2>&1; then
  echo "session-sync: backed up this session's work to your private GitHub repo."
else
  echo "session-sync: committed locally, but the push to GitHub failed (check your connection)."
fi
