# GTM Engineer Claude Code System (Unlock GTME)

A starter repo for doing outbound with Claude Code. **Context in, good work out.** You write down who your client is once, and every skill reads it before building a strategy, a list, a campaign or an email. Start every session with `/client` (or `/catch-up` if you run several clients) and end it with `/handoff`, so the next session picks up where you left off.

Built from Louis van Wyk's GTM List Lab, the Obsidian skills pack, the Humanizer skill, Kellen Casebeer's Message-Market Fit framework, the Multi-Persona Hypothesis, Hafsa Khalid's copywriting playbook, and Tim Yakubson's Clay and Claude Code cohort sessions.

- **Claude Code** does the work, using the skills in `.claude/skills/`.
- **GitHub** saves everything so nothing gets lost. Keep the repo **private**: it holds lists, call notes and contact data.
- **Your own tools** (call recorder, data, email verifier, sequencer, and the cohort free tools if you are in the cohort) are recorded in `STACK.md`. Keys live in a local `.env`.
- **Supabase** (optional, worth it at 3+ clients or 50k+ contacts per month reached out to) is the shared database and the engine behind the Loop.

Read `CLAUDE.md` first. It is the operating manual. For the bigger picture of how a cold outbound system fits together, read `context/outbound-system.md`.

## Setup

You received this as a zip in the cohort community. Do not fork or clone a public copy: your lists, call notes and client strategy must live in a **private** repo of your own.

1. Install Claude Code (needs a paid Claude plan). Mac or Linux terminal:
   `curl -fsSL https://claude.ai/install.sh | bash`
   Then run `claude` and sign in. Windows: use WSL.
2. Unzip this folder somewhere you will keep it (for example your Documents folder). Open a terminal in that folder and run `claude`. It must be started **inside** this folder or the skills will not load.
3. Paste the prompt below into Claude Code and follow the questions. Claude asks one at a time and waits for your OK before running any command.

## The paste prompt

```
Read CLAUDE.md, then help me set up. I am a beginner. Run these in order and ask one question at a time, explain each step in plain words, and wait for my OK before running any command: connect-github (make my own PRIVATE repo, never a fork, and turn on the safety check), find-bucket (writes BUCKET.md), setup-stack (writes STACK.md and sets up my local .env, I will paste keys into the file myself, never into the chat), new-client, gtm-strategy (writes strategy.md, do not skip it), offer-builder, then list-builder. Free tools first, paid only with my approval. Never guess or invent emails or phone numbers. Save everything in my client's folder. At the end, run /handoff.
```

(Also in `PROMPT.txt`.)

## The flow

| Phase | Skill or command | What you get |
|---|---|---|
| 0 | `find-bucket` | `BUCKET.md`: founder, in-house, agency or job-seeker, and how many client folders you need |
| 0.5 | `setup-stack` | `STACK.md` and a local `.env` for your keys. Fathom is the recommended free call recorder |
| 1 | `new-client`, then `gtm-strategy` | `client.md`, `tools.md` (this client's sequencer and LinkedIn tool, they can differ per client) and `strategy.md` |
| 3 | `offer-builder`, then `mafia-offer` | A tight, cold-email-safe offer and a reframed opener |
| 3 | `list-builder` (`cohort-databases` for cohort members, `clay-table-planner` if you use Clay) | 10 to 20 scored companies, up to 2 people each |
| 3 | `contact-data`, then `verify-emails` | Real emails, free sources first, paid with approval, verified only in the send list |
| 3 | `new-campaign`, then `copywriter`, then `spintax` | A campaign brief, humanized emails and checked wording variants |
| 3 | `inbox-deliverability` | Sending domains, mailboxes, DNS and warmup with the community's InboxKit, then free checks |
| 3 | `load-sequencer` | A 12 point pre-send gate and a paused campaign or import file |
| 3 | `campaign-report` | Reply rate, positive replies, meetings, next actions |
| 3 | `loop-gtm` | The Loop: a tested script that suppresses first, parks non-responders for 14 to 30 days, and returns them to the eligible pool (3+ clients or 50k+ contacts per month reached out to) |
| Any time | `sync-calls` | Call notes in `clients/<slug>/calls/` and proposed updates to `client.md` |
| Any time | `process-to-skill` | Map a process, `grill-me`, tickets, build it one ticket per fresh chat, package it as a skill |
| Any time | `setup-obsidian` | Your second brain in `brain/` |
| Any time | `skill-audit` | Quarterly cleanup of your skills |

Every week: `/update-from-tim` brings Tim's latest skills and context into your repo without touching your clients or your own edits (or set it up as a weekly scheduled task, see `context/staying-up-to-date.md`).

Every session: `/catch-up` or `/client` to start, `/handoff` to end. Use `context/skill-routing.md` when you are unsure which skill to run, and `context/troubleshooting.md` when something does not work.

Each client can use a different email sequencer or LinkedIn tool. You choose per client when you run `new-client`, and it is recorded in `clients/<client>/tools.md`.

## What is inside

```
CLAUDE.md                     the operating manual (Claude reads this first)
BUCKET.md                     your bucket (written by find-bucket)
STACK.md                      your tools, no keys (written by setup-stack)
.env.example                  names of the keys each tool needs, copy to .env
context/
  outbound-system.md          how a cold outbound system fits together, Levels 1 to 4
  student-buckets-guide.md    the four buckets in full
  tech-stack.md               tool options, free first, paid second
  skill-routing.md            which skill for which job, and skill hygiene
  troubleshooting.md          what to do when something does not work
  replay-louis-session.md     do everything Louis showed, in order, with checks
  shared-repo-workflow.md     working with other people in one repo
  staying-up-to-date.md       get Tim's weekly updates into your repo (/update-from-tim or a scheduled task)
  cost-table.md               what tools cost, and the per-client cost ledger
  whimsical-process-map-homework.md   the process-map homework
  recommended-skills.md       outside skills mentioned in the sessions, not installed
playbooks/
  hafsa-khalid-copywriting.md research-first copywriting, reading material
  hormozi-wiki/               offer and sales frameworks, reading material (see its NOTICE.md)
clients/
  _template/                  blank client.md, strategy.md and tools.md
  example-co/                 a made up, finished example (strategy, handoff, call note, tools)
  example-ledger-co/          a second made up example, partly done, with different tools
  wrenfield-search/ brightkiln-systems/ marlowe-hale-advisory/   three anonymized examples based on real engagements, with different tools
.claude/commands/             /client /catch-up /handoff /offer /report /find-skills /update-from-tim
.claude/skills/               one folder per skill (plus the Obsidian pack and Humanizer)
examples/ outputs/            sample CSVs and scratch space
```

## Ground rules

- Strategy before tooling. No lists or copy until `strategy.md` is complete.
- Free first, then paid, and paid only with your approval after a cost estimate and a 10 row test.
- Never guess or pattern-match an email or phone number. No verified status, no send.
- Never commit API keys. Keys go in `.env`. Never paste a key into the chat.
- Never start a campaign from Claude. Load it paused and start it yourself.
- Never recontact an unsubscribe, a stop reply, a hard bounce or a plain "not interested". Recontact window for everyone else is 14 to 30 days, 3 attempts maximum.
- No em dashes or en dashes. Humanize every email.
- Keep the repo private. It holds personal data. The pre-commit safety check blocks keys, `data/`, transcripts and databases, and contact lists going into a public repo.
- Read `THIRD_PARTY_NOTICES.md` and `LICENSE` before you share any of this with anyone.

## Your homework

Run the paste prompt for a real client (or your own business, or a real practice client if you are a job-seeker). Finish with `BUCKET.md`, `STACK.md`, a completed `strategy.md`, a tight offer, one list, a campaign brief, humanized emails and a `/handoff`, pushed to your own private GitHub.
