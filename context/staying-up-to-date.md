# Staying up to date with Tim's repo

Tim keeps improving this system after the cohort sessions: new skills, better prompts, new context files. Your repo is your own private copy (you got it as a zip), so it does not update by itself. This page shows how to bring his changes in every week without losing any of your own work.

## How it works

The `update-from-tim` skill downloads Tim's public repo and compares it with yours, file by file:

- Files you never edited get updated automatically.
- New files from Tim get added.
- Files you edited that Tim also changed are never overwritten. Claude shows you both and merges them with you.
- Your clients, `BUCKET.md`, `STACK.md`, `.env`, `brain/` notes, `outputs/` and `data/` are never touched.

Everything happens on a branch, so your `main` only changes when you say so.

## First time only (if you don't have /update-from-tim yet)

If your repo came from an older zip, it won't have the skill yet. Open Claude Code inside your repo folder and paste:

```
Download these 3 files from Tim's public repo https://github.com/timyakubson/gtm-engineer-system-public (branch main) and save them at the same paths in this repo: scripts/update_from_tim.py, .claude/skills/update-from-tim/SKILL.md, .claude/commands/update-from-tim.md. Show me what you saved, then run /update-from-tim.
```

## Option 1: Run it yourself every week (2 minutes)

Once a week (Friday is good, after that week's sessions), open Claude Code in your repo and type:

```
/update-from-tim
```

Claude saves your work first, makes a branch, tells you what's new in plain words, copies in the safe updates, walks you through anything you edited, then asks before pushing and merging.

## Option 2: Let a weekly scheduled task do it for you (set up once)

Claude Code can run this every week in the cloud, even with your laptop closed, and send you a pull request to approve. You need a paid Claude plan with Claude Code on the web turned on, and your repo on GitHub.

1. Go to https://claude.ai/code/routines (in the Desktop app: Code tab, then Scheduled) and click New (task or routine).
2. Name: `Weekly update from Tim`.
3. Prompt:
   ```
   Run the update-from-tim skill in scheduled mode. Only copy in new files and safe updates. Never change files I edited, my clients, BUCKET.md, STACK.md, .env or brain notes. If anything changed, open a pull request titled "Weekly update from Tim" that lists what was added or updated and which files need my review. Never merge it.
   ```
4. Repository: pick your own PRIVATE repo. Connect GitHub when it asks.
5. Schedule: weekly, Friday morning (your time).
6. Save, then click Run now once to test it.

Every Friday you'll get a pull request on GitHub if Tim changed anything. Read the summary and click Merge. If it lists files that need your review, open Claude Code in your repo and run `/update-from-tim` to merge those with Claude.

## Good to know

- Want to keep your own version of a Tim file for good? Edit it. Edited files are never overwritten, the skill only offers a merge.
- Added your own rules to `CLAUDE.md`? They are kept. Claude merges Tim's new sections around them.
- `.unlock-sync.json` records which version of Tim's repo you last synced. Keep it in Git.
- Something went wrong? Your previous version is safe in Git. Ask Claude: "undo the last update from Tim".
