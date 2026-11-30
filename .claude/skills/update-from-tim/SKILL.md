---
name: update-from-tim
description: >
  Bring Tim's latest skills, commands, context and playbooks into the student's own private repo
  without touching their clients or their own edits. Use when the student says "update from Tim",
  "get the latest", "sync the repo", "pull Tim's changes", types /update-from-tim, or when a
  weekly scheduled task asks for it.
---

# Update from Tim

Tim improves this system after the cohort sessions (new skills, better prompts, new context files). Your repo is your own private copy, so it does not update by itself. This skill brings his changes in safely.

The script `scripts/update_from_tim.py` does the comparing. For every shared system file it decides:

| Result | Meaning | What happens |
|---|---|---|
| up to date | Same as Tim's latest | Nothing |
| new | Tim added it, you don't have it | Copied in |
| safe update | You have an older version and never edited it | Copied in |
| review | You edited it AND Tim changed it | Never overwritten. You merge it with Claude, file by file |
| removed | Tim deleted it and you never edited it | Listed. You decide |

It only touches shared system files: `CLAUDE.md`, `README.md`, `.claude/`, `context/`, `playbooks/`, `scripts/`, `.githooks/`, `examples/`, `clients/_template/` and the example clients. It never reads or changes your real client folders, `BUCKET.md`, `STACK.md`, `.env`, your `brain/` notes, `outputs/` or `data/`.

## Rules

1. Plain words, short lines. No em dashes or en dashes.
2. Never touch the student's client folders, `BUCKET.md`, `STACK.md`, `.env`, `brain/` notes or `data/`.
3. Never overwrite a "review" file without showing the change and getting a yes (interactive mode). In scheduled mode, never change review files at all.
4. Work on a branch, never straight on `main`. Never force push, never use `--no-verify`.
5. Never print keys or tokens. Never read `.env`.
6. If the student added their own personal rules to `CLAUDE.md`, keep every one of them when merging.

## Interactive mode (the student is here)

1. Run `git status`. If there are uncommitted changes, explain and ask whether to commit them first (suggest the message "Save work before updating from Tim"). Do not continue with uncommitted changes.
2. Create a branch: `git switch -c update-from-tim-<YYYY-MM-DD>`.
3. Run `python3 -I scripts/update_from_tim.py` (check only). Read `outputs/update-from-tim-report.md` and explain it in 3 to 6 plain lines: how many new files, safe updates, files to review, and the 2 or 3 most useful new things (read the new or updated files to say what they are, for example "a new skill for X").
4. Ask: "OK to copy in the new files and safe updates?" On yes, run `python3 -I scripts/update_from_tim.py --apply`.
5. For each "review" file, one at a time:
   - Compare the student's file with Tim's version in `outputs/update-from-tim/tims-version/<path>`.
   - Say in plain words what Tim changed and what the student had changed.
   - Propose a merged version that keeps everything the student wrote AND adds Tim's new content. If both changed the same lines, show both and ask which to keep.
   - Write the merged file only after a yes. If the student says skip, leave their file as it is.
6. For each "removed" file, ask whether to delete it. Default is keep.
7. Run `python3 -I scripts/check_repo.py`. Fix anything it flags in the files you changed.
8. Commit: `git add -A` then `git commit -m "Update from Tim (<short commit from .unlock-sync.json>)"`. The pre-commit safety check runs. If it blocks something, stop and explain.
9. Ask before pushing. On yes: `git push -u origin <branch>`, then merge into `main` (open a pull request with `gh pr create` if `gh` is installed, otherwise `git switch main && git merge --no-ff <branch> && git push`). Confirm each step.
10. Finish with what changed in 2 or 3 lines and when to run it again ("next week, or after Tim posts an update").

## Scheduled mode (a weekly scheduled task, nobody is watching)

1. You are on a fresh `claude/` branch made by the scheduled task. Do not ask questions.
2. Run `python3 -I scripts/update_from_tim.py --apply`. This copies in only new files and safe updates.
3. Do NOT change any "review" or "removed" file.
4. Run `python3 -I scripts/check_repo.py`. If it fails, stop and report the failure in the pull request.
5. If nothing changed (no new files and no safe updates), stop and say "Already up to date with Tim's repo, nothing to do." Do not open a pull request.
6. Otherwise commit ("Update from Tim (<short commit>)"), push the branch and open a pull request titled "Weekly update from Tim (<date>)". In the body: what was added or updated (one line each, saying what the file is for), the list of review files ("you edited these and Tim changed them too: open Claude Code in the repo and run /update-from-tim to merge them"), and any removed files.
7. Never merge the pull request. The student reviews and merges it.
