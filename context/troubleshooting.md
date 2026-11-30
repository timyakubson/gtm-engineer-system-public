# Troubleshooting

Start here when something does not work. Find the symptom, try the fix, and if it still fails ask in the cohort Circle community with the exact error text. Never paste an API key, a password or a cohort download into the community.

## Claude Code and the repo

**A slash command does nothing, or Claude says it does not exist.**
- You may have typed it in an empty or cleared session. Run `/init` first, then try again.
- Claude Code reads skills and commands from the `.claude` folder of the folder you opened. Make sure you started `claude` **inside this repo's folder**, not your home folder or Downloads.
- Check the file exists: `ls .claude/commands` for commands, `ls .claude/skills` for skills.
- If you added a skill or command while Claude was open, quit and start `claude` again.
- If you have an older copy of the repo, pull the latest. An early public version was missing `/client`.

**Claude keeps asking permission.** That is on purpose. It asks before commands that change files or spend credits. Read what it is about to run before you say yes.

**You do not know which skill to use.** Open `context/skill-routing.md`. It lists one go-to skill per job.

**Claude forgot what you did yesterday.** Context does not carry over between chats. End every session with `/handoff` and start with `/client` or `/catch-up`.

**Install problems.** Claude Code needs a paid Claude plan. On Windows use WSL (Ubuntu) and run everything inside it. If `claude` is "not found" after installing, close and reopen the terminal.

## Git and GitHub

- Use the `connect-github` skill. It walks through Git, signing in and cloning.
- Keep the repo **private**. It holds lists, call notes and contact data.
- Before you commit, check keys are ignored: `git check-ignore .env` should print `.env`.
- Never commit `.env`, a downloaded cohort database (the `data/` folder is ignored on purpose), or call transcripts.

## API keys and `.env`

- Keys go in a file called `.env` in the repo folder. `.env.example` shows the names. Paste each key after the equals sign, with no quotes and no spaces around the `=`.
- Never paste a key in the chat. If you did, ignore it, revoke it in the tool, and make a new one.
- Claude can check that a variable is filled in without reading the value. Ask it to.
- Working on several clients with the same tool? Add the client name to the variable (for example `SMARTLEAD_API_KEY_BRIGHTLEDGER`) and record it in `clients/<client>/tools.md`.
- A skill says a key is "not found": check the variable name matches `.env.example` exactly, that the line is not commented out with `#`, and that you saved the file.

## Clay

- **No workspace, viewer-only, trial expired, or credits missing.** This happened at the start of the cohort. Use your per-student workspace link when the team gives it to you. If your signup link fails or says page not found, ask in Circle. Do not make a new account just to get around it.
- **Free plan limits.** About 50 results per search and about 100 per 30 days (check Clay's current limits). Keep test searches small.
- **Claygent returns empty or the wrong person.** Read `.claude/skills/clay-table-planner/references/claygent-prompts.md`. Add a second input (company domain or LinkedIn URL), leave the model on Auto, test one row then three.
- **"Unable to parse the output schema."** Open the Configure tab and paste the prompt manually, or duplicate the column and wipe the prompt.
- **Output column missing.** Click the output and use "Add to column".
- **Over 100 columns.** Remove waterfall steps or split the table.
- **Costs more than expected.** Waterfalls and in-Clay verification are the expensive parts. Plan with `clay-table-planner` first.

## Cohort free databases

- You need your cohort login. Open https://coach.unlockgtme.com/downloads in your browser. If the page is blank, reload it or try another browser.
- Download the file yourself and save it into `data/cohort-databases/`. Claude cannot log in for you and should never ask for your password.
- These files are for cohort members only. Do not share them or commit them.

## Contact data and verification

- `ZEROBOUNCE_API_KEY not found`: see the `.env` section above.
- The verify script says the output file already exists: it never overwrites. Move or rename the old `-verified.csv`.
- The verify script did nothing: with no flags it is a dry run on purpose. Claude will tell you the cost and ask before running it for real.
- The verify script says `CERTIFICATE_VERIFY_FAILED` (or an old version just says `URLError`): Python on your machine cannot check HTTPS certificates. This happens with Python installed from python.org on a Mac. Open your `/Applications/Python 3.x` folder and double-click `Install Certificates.command`, then run the script again. Nothing was spent, no call got through.
- The verify script says `STOPPED EARLY`: it hit an error that would repeat on every row (wrong API key, no credits left) or 3 failed calls in a row. It still saved the rows it checked. Fix the reason it printed, then run it again on the `-verified.csv` file, it only checks the rows that are left.
- ZeroBounce answers `HTTP 403` with `error code: 1020`: that is their firewall, and it usually means a wrong or missing `ZEROBOUNCE_API_KEY`. Copy the key again from the ZeroBounce dashboard into `.env`.
- A verifier says "catch-all": keep it out of the first send.
- No emails found: that is normal for some companies. Do not guess an address. Try the company contact page, a different source, or skip the person.

## Call notes (`sync-calls`)

- No calls found: calls are matched on the client's company and attendee email domains in `client.md`. Add the client's email domain there.
- The recorder's API or connector fails: export the summary or transcript to a file and give Claude the path, or paste it. Fathom is the recommended free recorder.
- Never commit full transcripts. They go in `calls/transcripts/`, which Git ignores.

## Supabase and the Loop

- Read `.claude/skills/connect-supabase/references/loop-schema.sql` before running it. Run it only after the two base tables from `connect-supabase` exist. If you see "already exists" it is safe to skip that part.
- Keep the secret key in `.env`, never in a browser or a public repo.
- The loop does nothing until the first-week dry run is clean. That is on purpose.

## Sending and deliverability

- **The campaign is loaded but nothing sends.** `load-sequencer` leaves campaigns paused on purpose. Open your sequencer and start it yourself, after the mailboxes are warmed.
- **Emails land in spam, or bounces are high.** Pause sending, then run the checks in `inbox-deliverability`. The pause thresholds are a bounce rate over 1 percent or complaints over 0.1 percent.
- **`deliv` will not install.** It is optional. Do the checks by hand with free web tools (MXToolbox, Spamhaus) and ask the cohort team.
- **A domain or mailbox purchase failed.** Claude cannot buy for you. Check the cohort videos and ask in Circle.

## The pre-commit safety check blocked my commit

Read the message, it names the file and why. Common cases: `.env` or a key (move keys into `.env`, which is ignored), `data/` (cohort downloads never go in Git), a transcript or a local database (ignored on purpose), or a client list going into a public repo (make the repo private first). Do not use `--no-verify`, it is denied on purpose. If the check says it needs Python, install Python 3.

## GitHub and privacy

- Is my repo private? On the repo page the label next to the name says Private. Or run `gh repo view --json isPrivate -q .isPrivate`, it must print `true`.
- I made it public by mistake: Settings, Danger zone, change visibility to private, then rotate any keys that might have been in it, and tell Claude what was committed.
- Never fork the public version of this repo for your own work.

## The Loop script (`loop_gtm.py`)

- Start with the tests: `python3 -I .claude/skills/loop-gtm/scripts/test_loop_gtm.py` should end with `OK`.
- "No database": run `init --db <path>` first.
- "recontact-days must be between 14 and 30": that is a rule, not a bug.
- `pull-plusvibe` says a key is missing: add `PLUSVIBE_API_KEY_<CLIENT>` (client slug in capitals, hyphens as underscores) and `PLUSVIBE_WORKSPACE_ID_<CLIENT>` to `.env`. PlusVibe's docs say the API key needs the Business plan, check yours. It is a read-only call.
- HTTP 401 or 403 from PlusVibe: wrong key or workspace id. 429: too many requests, wait a minute.
- Nothing changed after `step`: it is a dry run until you add `--apply`.
- A reply is stuck in `needs_review`: read it, then `resolve --email ... --as ...`.
- Instantly: `pull-instantly` needs `INSTANTLY_API_KEY_<CLIENT>` (client slug in capitals, hyphens as underscores) in `.env`, with the `leads:read` scope. HTTP 401 or 403 means a wrong key or missing scope, 429 means slow down.
- SmartLead: no direct pull yet. Export the leads and use `ingest --source smartlead --map map.json`. If many rows land in needs_review, check the column names in your map.

## Supabase from Claude

- `claude mcp add` is run in a normal terminal, not inside Claude. Then `/mcp` and Authenticate.
- Claude says it cannot change data: that is the read-only setting working. Changes go through the loop script or the dashboard.
- Count looks wrong: ask Claude to run `select count(*) from eligible_pool where client = '<client>'` and show you the SQL.

## Obsidian

See the troubleshooting list in the `setup-obsidian` skill. The short version: open `brain/` with "Open folder as vault", and the command line tool is optional.

## Still stuck

Copy the exact error message, say which skill you were running, and ask in Circle. Remove any keys, emails or private details first.
