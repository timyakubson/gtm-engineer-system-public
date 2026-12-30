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
browser, grouped into the 10 categories every GTM engineer eventually needs. It marks each one
connected or missing, and calls out the 5 that are mission-critical, so the student knows exactly
what to go set up next.

## The 10 categories

| # | Category | Mission-critical? | STACK.md row it reads |
|---|---|---|---|
| 1 | Claude / Claude Code | **Yes** | always counted as connected, they are running this skill inside it |
| 2 | CRM | **Yes** | `CRM` |
| 3 | Email automation (sequencer) | **Yes** | `Sequencer` |
| 4 | LinkedIn automation (e.g. HeyReach) | **Yes** | `LinkedIn tool`, or `HeyReach` in the cohort table |
| 5 | Email finder | **Yes** | `Contact data (emails, mobiles)` |
| 6 | Email verifier | No | `Email verification` |
| 7 | Catch-all verifier | No | same row as #6, flagged separately only if their notes mention one |
| 8 | Clay | No | `Clay`, or the cohort table |
| 9 | Paid Clay subscription | No | the `Plan` column on the `Clay` row |
| 10 | Something else | No | anything in `STACK.md`'s Notes that does not fit 1-9 |

**The rule Tim set:** categories 1-5 are mission-critical, the student needs all five working
before they can run a real campaign. Categories 6-10 are not blockers for launching, because
**Clay itself can find or substitute most of them** (a Clay table can verify emails, catch-alls,
and route to a CRM). Say that plainly when you report the missing ones.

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
   - Which of the 5 mission-critical categories are connected, and which are still missing. Name
     the missing ones explicitly, do not just say "some are missing".
   - Which of the other 5 are missing, and remind them those can usually be found or replaced
     inside Clay itself, so they are not a blocker.
   - Point them to two places to close the gaps: the free tools page
     [cohort.unlockgtme.com/tools](https://cohort.unlockgtme.com/tools) for anything they have not
     connected yet, and their own MCP connector list for anything they have access to but never
     wired in.
7. Offer to save `stack-infographic.html` to GitHub alongside `STACK.md` if they want a record of
   it (never commit `.env`).

## Rules

- No em dashes or en dashes.
- Never invent a tool the student did not confirm. An empty or unsure category renders as
  "not yet", not a guess at what they probably have.
- Never say a missing mission-critical tool is optional. Flag it clearly every time.
- Free first, as in `setup-stack`: when recommending what to add, say the free option before any
  paid one, and say the cost before recommending anything paid.
