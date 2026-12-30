---
name: stack-infographic
description: >
  Visualise the student's current GTM tech stack as a simple HTML infographic, then
  say which tools they are still missing. Use when the student says "visualise my
  tools", "show my tech stack", "what tools am I missing", "stack infographic", "my
  GTM stack", or right after `setup-stack` if they ask to see it laid out. Reads
  `STACK.md`; if it does not exist yet, run `setup-stack` first.
---

# Stack infographic

Turns `STACK.md` (from `setup-stack`) into a one-page HTML infographic the student can open in a
browser, grouped into the 11 categories every GTM engineer eventually needs. It marks each one
connected or missing, and calls out the 6 that are mission-critical, so the student knows exactly
what to go set up next.

## The 11 categories

| # | Category | Mission-critical? | STACK.md row it reads |
|---|---|---|---|
| 1 | Claude / Claude Code | **Yes** | always counted as connected, they are running this skill inside it |
| 2 | CRM | **Yes** | `CRM` |
| 3 | Email automation (sequencer) | **Yes** | `Sequencer` |
| 4 | Domains + mailboxes | **Yes** | `Domains and mailboxes` |
| 5 | LinkedIn automation (e.g. HeyReach) | **Yes** | `LinkedIn tool`, or `HeyReach` in the cohort table |
| 6 | Email finder | **Yes** | `Contact data (emails, mobiles)` |
| 7 | Email verifier | No | `Email verification` |
| 8 | Catch-all verifier | No | its own row if the student named one, otherwise read from notes |
| 9 | Clay | No | `Clay`, or the cohort table |
| 10 | Paid Clay subscription | No | the `Plan` column on the `Clay` row |
| 11 | Something else | No | anything in `STACK.md`'s Notes that does not fit 1-10 |

**The rule Tim set:** categories 1-6 are mission-critical, the student needs all six working
before they can run a real campaign. Categories 7-11 are not blockers for launching, because
**Clay itself can find or substitute most of them** (a Clay table can find emails, verify them,
including catch-alls, and route to a CRM). Say that plainly when you report the missing ones.

**Clay-sourced counts as connected.** If the student's `STACK.md` names Clay as the tool for a
mission-critical row (for example "Email finder | Clay free plan"), that category is
**connected**, not missing. Do not require a separate dedicated tool on top of Clay. This applies
to any of the 6 mission-critical categories except Claude itself and Domains + mailboxes (Clay
cannot buy domains or mailboxes for you).

**Domains + mailboxes is independent of the sequencer.** A student can have a working sequencer
(Smartlead, Instantly, PlusVibe) with no domains or mailboxes bought yet, and the two render as
separate cards: email automation connected, domains + mailboxes missing. If domains + mailboxes is
missing, always point them to the sending volume calculator (free, no signup) before anything else:
[unlockgtme.com/free-cold-email-tools/mailbox-calculator](https://www.unlockgtme.com/free-cold-email-tools/mailbox-calculator).
It tells them how many domains and mailboxes they actually need before they buy anything.

## Steps

1. If `STACK.md` does not exist, say so and run `setup-stack` first. Do not guess the student's
   stack.
2. Read `STACK.md`. Also ask one quick question: "Have you connected everything in your MCP
   connector list that you actually use day to day, or is anything still sitting unconnected?"
   This catches tools they have an account for but never wired into Claude. If they are not sure
   how to check, tell them: in the Claude Code VS Code extension or claude.ai, open the connector
   settings; in a terminal session, `claude mcp list` shows what is configured there.
3. Update `STACK.md` first if anything changed (`setup-stack`'s job, hand off to it if the gaps
   are more than a quick fix).
4. Run the renderer:
   ```bash
   python3 -I .claude/skills/stack-infographic/scripts/render_stack.py
   ```
   It reads `STACK.md` from the current folder and writes `stack-infographic.html` next to it. Pass
   a path if `STACK.md` lives elsewhere: `render_stack.py path/to/STACK.md -o out.html`.
5. Open it for them: `open stack-infographic.html` (Mac), or tell Windows/Linux students to
   double-click the file. If this session has an artifact-publishing tool available (for example
   on claude.ai), you may publish the same HTML as an artifact instead and share that link, but the
   local file always works and needs nothing extra installed.
6. In chat, summarise plainly:
   - Which of the 6 mission-critical categories are connected, and which are still missing. Name
     the missing ones explicitly, do not just say "some are missing".
   - If domains + mailboxes is one of the missing ones, send the mailbox calculator link
     (above) before anything else in that line.
   - Which of the other 5 are missing, and remind them those can usually be found or replaced
     inside Clay itself, so they are not a blocker.
   - Point them to two places to close the gaps: the free tools page
     [cohort.unlockgtme.com/tools](https://cohort.unlockgtme.com/tools) for anything they have not
     connected yet, and their own MCP connector list for anything they have access to but never
     wired in.
7. Offer to save `stack-infographic.html` to GitHub alongside `STACK.md` if they want a record of
   it (never commit `.env`).

## The copy-paste prompt (used on the cohort roadmaps)

This is the exact prompt students paste into Claude Code to trigger this skill from a roadmap
checklist item. Keep it in sync if the categories above change.

> Run the stack-infographic skill: read my STACK.md (set one up with setup-stack first if I don't
> have one yet), check whether I've connected everything in my MCP connector list that I actually
> use, then show me an HTML infographic of my GTM tech stack. Tell me plainly which of the 6
> mission-critical tools (Claude, CRM, email automation, domains and mailboxes, LinkedIn
> automation, email finder) I'm still missing, and which of the nice-to-have ones (email verifier,
> catch-all verifier, Clay, paid Clay, anything else) I haven't set up yet. If domains and
> mailboxes is missing, send me the sending volume calculator link first.

## Rules

- No em dashes or en dashes.
- Never invent a tool the student did not confirm. An empty or unsure category renders as
  "not yet", not a guess at what they probably have.
- Never say a missing mission-critical tool is optional. Flag it clearly every time.
- Free first, as in `setup-stack`: when recommending what to add, say the free option before any
  paid one, and say the cost before recommending anything paid.
