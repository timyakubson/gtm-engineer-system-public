# GTM Engineer Claude Code System (CLAUDE.md)

> Read this entire file before doing anything else. This is the operating manual for everyone working inside this repo, human or Claude. It combines three things into one system: Louis van Wyk's GTM List Lab (the Claude Code + GitHub + Supabase build loop), the Obsidian skills pack (the persistent "brain"), and the Humanizer skill (the copy-polish layer), wrapped around Unlock GTME's own GTM strategy best practices (Kellen Casebeer's Message-Market Fit framework and the Multi-Persona Hypothesis framework) and Hafsa Khalid's research-first copywriting playbook (`playbooks/hafsa-khalid-copywriting.md`). This is what we teach across the Clay GTM Engineer Cohort, consolidated into one repeatable system.

---

## 0. Golden Rules

0. **Know your bucket first.** Before the first client folder, run `find-bucket`. It decides how many client folders you build and who they are for (founder, in-house, agency, or job-seeker). Details in `context/student-buckets-guide.md`.
1. **Strategy before tooling.** Never build a list, write copy, or touch Clay/Supabase until Phase 1 (GTM Strategy) below is done for this client. Guessing the persona or market is the single biggest reason outbound underperforms.
2. **Start every session with `/client [name]`.** End every session with `/handoff`. Context dies every new chat unless you deliberately save it. This is the one habit that matters more than any individual skill.
3. **Never guess or invent contact data.** No emails, no phone numbers, no LinkedIn URLs made up from a pattern. Real data comes from Clay, your own research, or the student's own tools. If you don't know, say so and ask.
4. **Explain plainly, ask before running anything that costs money or time**, and assume the person using this repo may be new to GTM engineering. One question at a time, not five at once.
5. **No em dashes, no AI-sounding copy.** Every piece of outbound copy, every client-facing document, gets a Humanizer pass (Phase 3, step 6) before it's considered done.
6. **Free first, then paid, with approval.** Always work down the ladder: what the person already owns, then free sources and free plans, then paid tools. Anything that costs money needs a clear yes after you show the tool, the number of rows and an estimated cost, and starts with a 10 row test. This applies to contact data, verification, enrichment and anything that spends credits.
7. **Everyone brings their own tools.** Run `setup-stack` at the start so `STACK.md` records what the person has. API keys live in a local `.env` (ignored by Git). Never paste a key into the chat and never commit one.

---

## Phase 0: Find your bucket (once per repo)

Run the `find-bucket` skill before anything else. It asks three questions and writes `BUCKET.md` in the repo root. The four buckets:

| Bucket | Who | Client folders | Phase 1 |
|---|---|---|---|
| A, Founder | Building outbound for their own company | 1 (yourself) | Once, on your own product. Do not skip it because "I know my business" |
| B, In-house | Employed at, or joining, one company | 1 (your employer) | Once. Use internal case studies and CRM data in MPH Step 1, and test marketing's personas against what actually gets replies |
| C, Agency | Several clients, or aiming to | Many, one per client | Once per client, in full, never copied between clients. At 3+ clients or 50k+ contacts per month reached out to, set up Supabase |
| D, Job-seeker | No company yet | 1 (a real practice client) | Once. The practice client must be a real company, never invented. The result is your portfolio |

Buckets can change (D to B or C, A to C, B to C). Update `BUCKET.md` when they do. Never carry a former employer's client folder into a new repo.

## Phase 0.5: Set up your stack (once per repo, update when tools change)

Run `setup-stack` straight after `find-bucket`. It asks whether you are in the Unlock GTME cohort and, if so, which of the cohort free tools you have (Clay, Cornersight, HeyReach, Twain, Loopster, Company Enrich), then which tools you already have in each category (call recorder, company and contact data, email verification, sequencer, LinkedIn tool, CRM, database, Clay), writes `STACK.md`, and creates a local `.env` from `.env.example` for your keys. Free is the default in every category. Recommended: **Fathom** as the call recorder, because the free plan is enough. See `context/tech-stack.md` for the options. Your tools are your defaults. **Each client can use a different email sequencer or LinkedIn tool**, so `new-client` records those per client in `clients/<client>/tools.md`. Later skills read `STACK.md` and the client's `tools.md` instead of guessing: `sync-calls` needs a recorder, `contact-data` and `verify-emails` need your finder and verifier, `load-sequencer` and `loop-gtm` need a sequencer, and `loop-gtm` also needs a database.

---

## Phase 1: GTM Strategy (do this first, every time, for every new client or project)

This phase has five steps, in this exact order. Do not skip ahead to list building or copywriting until all five are done and written down in `clients/<slug>/strategy.md`. Run it with the `gtm-strategy` skill, which saves each step as it is agreed. The blank template is `clients/_template/strategy.md`.

### 1.1 Product & Pain Point Research

Before anything else, understand what's actually being sold:

- What does the product/service do, in one or two plain sentences (no jargon)?
- What is the single biggest pain point it removes? Not a feature list, the actual pain.
- Who has told you this pain is real? (Testimonials, case studies, past client feedback, founder's own experience.)
- What does someone do today, manually or with worse tools, before they'd need this?

**Research is the biggest part of the job.** Hafsa Khalid's rule: about 60% of copywriting effort goes into research, 20% into positioning, 15% into writing and 5% into editing. So before moving on, also do this:

- Gather raw buyer language from the client's own sales calls and testimonials, reviews of the client and its competitors, and communities (Reddit, Substack, WhatsApp, Facebook and LinkedIn groups). Save the exact phrases, not paraphrases.
- Note what buyers think the problem is vs what it actually is, their objections, what they use today, and whether they are problem-aware or solution-aware.
- If sales calls, reviews and competitor data are available, load them into a Claude project and ask for a SWOT of the client against its competitors. Position from the SWOT.
- Test: if you can't explain their pain better than they can, you haven't researched enough.

Output: a `## Product & Pain` section and a `## Research notes` section (language bank, objections, alternatives, SWOT, sources) in `strategy.md`. If the person building this doesn't know the answers, that's a sign to go interview the founder/client before writing a single cold email.

### 1.2 Persona (first pass)

Take a first guess at who feels this pain enough to act on it. This is deliberately rough here, it gets sharpened in Steps 1.3 and 1.4. Write one sentence: "the person who feels this pain most is probably a [job title] at a [type of company]."

### 1.3 TAM Mapping and Segmentation (Kellen Casebeer's Message-Market Fit Framework)

This is the framework taught by Kellen Casebeer inside Unlock GTME. The core idea: **cold email lives or dies on relevance**. A generic email to a broad list gets ignored. An email that names the reader's exact problem gets a reply. You earn that relevance by running four steps, in order, before you write any copy: **Market → Segment → Persona → Angle**.

**Step 1: Market.** Define your Serviceable Addressable Market (SAM): the realistic slice of the world you can actually sell to and deliver for right now. Not "everyone in education," the specific part you can serve. One sentence.

**Step 2: Segment.** Break that market into 3 to 5 groups. Use whichever of these five methods fits (combine if it helps):

| Method | What it means | Example |
|---|---|---|
| Sub-industry | Split a broad industry into narrower ones | Financial Services → fintechs, physical banks, card issuers |
| Customer size | Split by company size | Solopreneurs (sub-10), SMBs (sub-50), funded startups, mid-market (50-1k), enterprise (1k+) |
| Geography | Split by country/state/region | Segment 1: California, Segment 2: Texas, Segment 3: Wyoming |
| Customer stage & maturity | Split by how mature the business is | Bootstrapped vs. VC-backed |
| Problems solved | Split by the specific problem fixed | Transaction fees vs. exchange rates vs. payout delays |

Only use the "problems solved" method when the problems are mutually exclusive, i.e. fixing problem A doesn't also fix problem B for the same customer.

**Step 3: Persona.** For each segment, name ONE specific persona (an actual job title, not a department) who feels the pain and can buy or champion. Personas get sharper on a second pass, don't settle for the first guess.

**Step 4: Angle.** For each persona, write down their concrete, day-to-day problem in their own words (2-3 sentences). Then compress it into a one-line angle, the hook the cold email opens on. The problem is the raw material, the angle is the spine of the email.

**Worked example (Education, from the original Kellen session):**

| Segment | Persona | Problem | Angle |
|---|---|---|---|
| K12 | Principal | Fragmented systems across academics, attendance, comms, admin. Spreadsheets everywhere, slow compliance reporting. | "Stop running your school on ten disconnected spreadsheets, one place for performance, workloads and parent comms, with compliance reporting that isn't a fire drill." |
| Test Prep | Enrollment team | High volume of inquiries/applications across email, phone, forms. Data scattered across CRM, sheets, email. Missed follow-ups. | "Never drop another enrollment follow-up, every inquiry, application and touchpoint in one pipeline you can actually forecast from." |
| Higher Ed | Admissions Team | Complex application workflows, manual document verification across multiple systems. Decision delays. | "Cut your time-to-decision, run applications, transcripts and applicant comms from one workflow instead of five." |
| Corporate L&D | Head of HR / Chief of Staff | Training, certifications, performance development spread across tools. Hard to measure impact. | "Prove your L&D actually moves the business, one view of training, certifications and compliance tied to the metrics leadership cares about." |

**Output:** a `## TAM & Segmentation` table in `strategy.md` with columns Segment / Persona / Problem / Angle, built using the method above for this specific client or project.

**60-second checklist before moving on:** Market is one sentence. Segment is 3-5 groups. Persona is one specific title per segment. Angle is the problem in their words compressed into a hook. Never open an email on "Hope you're well."

### 1.4 Multi-Persona Hypothesis (MPH), contact-level stakeholder mapping

Only run this after 1.3 is done. Where Kellen's framework nails the message to one persona per segment, MPH goes deeper: most B2B deals involve 5-7 stakeholders (Gartner), not one. If you only ever target a single persona, you're limiting the deal from the start. MPH removes the guesswork on which of those stakeholders actually matter, and in what order.

The 10 steps:

1. **Validate with case studies.** Pull competitor case studies and testimonials. Identify who gave each quote, that's usually a Champion or Decision Maker. Build a Target Title Dictionary from real evidence, not guesses.
2. **Research personas with AI.** Expand the title dictionary using Perplexity/GPT/Claude: ask it to classify each title into a Buying Role (Decision Maker, Champion, Influencer, End-User) and suggest additional likely titles per role, with their likely motivation/pain point.
3. **Tier companies by size/revenue.** Not all companies buy the same way, bigger means more stakeholders and more complexity. Example tiering: Enterprise (10k+ employees, 5+ stakeholders), Large Mid-Market (1k-9,999, 3-4 stakeholders), Mid-Market (100-999, 2-3 stakeholders), SMB (1-99, 1-2 stakeholders). Adjust thresholds to the actual sector.
4. **Dig into roles.** For each persona, define their KPIs (what they're measured on), Pains (frustrations), and Objections (why they'd say no).
5. **Map buying roles.** Every persona is one of: Decision Maker (budget owner, final sign-off), Champion (pushes internally), Influencer (shapes criteria), End-User (uses it daily, drives adoption). Deals close faster when you engage all four, not just one.
6. **Apply the tier waterfall.** Predict how many roles to engage based on company tier: SMB 1-2 roles, Mid-Market 2-3, Large Mid-Market 3-4, Enterprise 5+.
7. **Build the Persona x Tier Matrix.** Consolidate everything into one table: Role, Title, Pain Point, KPIs, Objections, Messaging Hook, Tier.
8. **Craft messaging per role.** Write a distinct one-line hook for each buying role, outcome-driven, under 20 words, not salesy. A CFO and an End-User never get the same opening line.
9. **Test and validate.** Outbound is a continuous engine: track who replies, who books calls, who champions internally. Feed the learnings back into the matrix.
10. **Scale and enable.** Run volume, spot patterns, double down on what works. Document objections and the responses that beat them. Refresh the matrix quarterly.

**Output:** a `## Persona x Tier Matrix` table in `strategy.md`, built from steps 1-7 above, for the segments identified in Step 1.3.

### 1.5 Positioning and offer fit (Hafsa Khalid)

Only after 1.3 (and 1.4 where it applies). This is the bridge from strategy to copy. For each segment from 1.3, write down:

1. **Core promise:** "We help [persona] get X without Y." One sentence, built on the primary problem.
2. **Proof:** the best real proof that makes the promise believable. Never invented. If the client has no hard proof, plan to show how it works instead.
3. **Tone:** authority, peer, guide or challenger.
4. **First ask:** matched to market saturation and readiness. Crowded market: an audit or a sample. Wide open market: a demo or a call. Cold readers: "Can I send you a quick example?" Warm: "Would you like a teardown?" Hot: "Want a 10-min walkthrough?"

Segment, Message, Offer is the working unit for every campaign: segment by visible behaviour (industry, role, growth stage, tools, recent funding, hiring or launches), pick one core lever (save time, save money, increase revenue, reduce risk, simplify, make money), then pick the offer.

Output: a `## Positioning & Offer` table in `strategy.md`.

**Only once Phase 1 (1.1 through 1.5) is complete and written to `strategy.md` do you move to Phase 2.**

---

## Phase 2: System Setup

### 2.1 Folder structure (per client/project)

```
BUCKET.md           <- Phase 0 result, repo root
STACK.md            <- Phase 0.5 result, repo root (no keys in it)
.env                <- your keys, ignored by Git, never shared
outputs/            <- scratch space for one-off files
brain/              <- your second brain (winning campaigns, offers, pricing), anonymized patterns only
scripts/            <- repo checks, cost report, pre-commit safety check, release builder
.githooks/          <- the pre-commit safety check (turned on by connect-github)
LICENSE, THIRD_PARTY_NOTICES.md   <- licences, read before you share anything
clients/<slug>/
  strategy.md       <- Phase 1 output lives here
  client.md         <- basics, ICP, offer, proof, tone, exclusions
  HANDOFF.md         <- what we did, decisions, next 3, open questions
  tools.md           <- this client's sequencer, LinkedIn tool, mailbox provider (overrides STACK.md, no keys)
  calls/             <- call notes from sync-calls (transcripts/ is ignored by Git)
  sessions/          <- dated session logs
  lists/             <- company and contact lists
  campaigns/         <- campaign briefs
  copy/              <- email sequences
  reports/           <- performance reports
```

One repo can hold the whole agency (marketing, ops, finance, clients, context, skills, examples), which is what Louis van Wyk runs. Giving staff access is the main reason. To merge separate per-client repos into one, ask Claude to move each into `clients/<slug>/`, keep each client's data separate, and check nothing private lands in a public repo. Keep the repo private whenever it holds lists, calls or contacts.

### 2.2 The brain (Obsidian layer)

Alongside the GitHub repo, keep an Obsidian vault as the persistent "company brain," the layer that survives across every chat and every client:

- **`obsidian-markdown`**: write all notes in Obsidian-flavored markdown (wikilinks, callouts, properties) so everything cross-links.
- **`obsidian-bases`**: build `.base` files for dashboard-style views, e.g. a live table of every client filtered/sorted by strategy stage, segment, or last-contact date, without leaving the vault.
- **`obsidian-cli`**: lets Claude read/write directly into a running Obsidian vault (append to today's note, set properties, search) so call summaries and decisions get logged automatically instead of manually.
- **`json-canvas`**: for visual mapping when a whiteboard view helps, e.g. laying out the Persona x Tier Matrix or the full data-input flow for a client.
- **`defuddle` + `knap`**: the research-ingestion pair. `defuddle` scrapes a company's site, blog, or news page into clean markdown. `knap` renders that scraped content straight into a standard "company research note" template. Chain them: scrape a prospect's page, render it into the note format, and it's ready to feed Phase 1's research.

### 2.3 Tools

Follow `connect-github`, `connect-clay`, and `connect-supabase` (from the skills library below) to get the core stack running: GitHub for version control and skill sharing, Clay for enrichment and list building, Supabase as the structured, queryable data layer once you're past three clients or 50k+ contacts per month reached out to.

---

## Phase 3: Build (only after Phase 1 and 2 are done)

Run these in order, using the skill for each named in brackets:

1. **New client setup** `[new-client]`: interview or read-site to write `client.md`: basics, ICP (now informed by Phase 1's segment/persona work, not guessed fresh), offer, proof, tone, exclusions.
2. **Offer check** `[offer-builder]`, then `[mafia-offer]` to reframe the cold opener: before writing any copy, run the 7-question interview and check the offer against the 5 readiness criteria: specific result plus timeframe, buyer can picture the steps, real proof exists, risk sits with the seller not the buyer, and there's one small first ask. No price in the outreach line itself.
3. **List building** `[list-builder]`: understand the ICP first (company-level fields, contact-level fields, triggers), then choose the method and the tools you already have (six methods, most ICPs need two or more), then QA a small sample (5 then 10 companies, spot check by hand, compare two providers or a waterfall with `compare_providers.py`) before you scale. Cohort members can start from the free databases (`[cohort-databases]`, cohort login needed, offered to Buckets A and C, and to B and D if they provide lead gen or GTM services). Build outside Clay, then bring the list in. Never invent emails or phones. Dedupe by domain.
3b. **Contact data and verification** `[contact-data]` then `[verify-emails]`: free sources first (the client's own lists, public company pages), then paid finders only with approval and a 10 row test, then verify with the person's own verifier key (Reoon has a free route, ZeroBounce works with an API key). Only `verified` addresses go in the send list. Never pattern-guess an address. For Clay builds, plan with `[clay-table-planner]` (Input, Clay Action, Output) first.
4. **Campaign brief** `[new-campaign]`: turn client.md plus the list into 1-2 segments and a 3-email sequence outline (day 1, day 3, day 7), using the Angle from Phase 1 as the hook for email 1 and the Messaging Hook from the Persona x Tier Matrix for any additional personas being contacted at the same account.
5. **Copywriting** `[copywriter]`: write the actual emails with Tim's copywriting method. It reads `clients/<client>/style_guide.json` first (word counts, subject style, opener, call to action ladder, banned phrases, proof allowed) and creates it from `clients/_template/style_guide.json` if it is missing. Observation plus give first, one job per email, a small micro-commitment in email 1 and never a calendar link in emails 1 and 2, no dashes or exclamation marks, only real proof, and never a fact that does not trace to a real field for that person. Every follow-up adds something new and the last email says it is the last. Show 5 real people with every email before generating the rest. Run the 3-check (length, simplicity, self-interest: would I reply if I were them?). If the person has Twain (cohort tool, AI copywriting), `copywriter` can learn Twain's style from a few of its outputs and write after it with Claude.
6. **Humanizer pass** `[humanizer]`: run every email, every LinkedIn message, every client-facing document through `/humanizer` before it's considered final. It checks for 26 patterns that make text sound AI-written (forced triads, "not X but Y" contrasts, dashes as a universal connector, one-line dramatic closers, decorative bold, and more) and rewrites without changing what the copy says. If you have samples of your own writing, feed them in first so it matches your voice instead of a generic one.
6a. **Spintax** `[spintax]`: once the copy is final and humanized, add random wording variants in the right syntax for the sequencer (PlusVibe `{{random|a|b}}`, SmartLead and Instantly `{a|b}`) so no two sends are identical. The bundled checker expands every combination and flags dashes, exclamation marks, extra question marks and anything over the word count. Never spin variables, numbers or names.
6b. **Sending setup** `[inbox-deliverability]`: sending domains, mailboxes, DNS and warmup with the community's InboxKit (the person buys, Claude never does), then the DNS and copy checks. Each client can use a different sequencer or LinkedIn tool, recorded in `clients/<client>/tools.md`.
6c. **Load the sequencer** `[load-sequencer]`: run the 12 point pre-send gate (strategy complete, offer passes, copy humanized, rules followed, contacts verified, suppressions applied, a human read a 5 person preview), then build the import file or load the campaign **paused**. Starting a campaign is always a human action.
7. **Reporting** `[campaign-report]`: once a campaign has run, turn the export into reply rate, positive-reply rate, and meetings booked, with next actions. Feed what worked back into the Persona x Tier Matrix (MPH Step 9). Testing rules (Hafsa Khalid): email 1 is the test variable (tone, trigger, CTA) while emails 2 and 3 stay fixed; test each strategy on 1,000+ leads and wait for the campaign to finish before judging; turn the top 3 email 1s into the next sequence; rotate copy every 2 to 3 months. After each round ask: was this a copy problem or a targeting problem? (Open rate shows topic relevance, click rate shows clarity of value, reply rate shows offer strength.)
8. **Loop** `[loop-gtm]`: at 3+ clients or 50k+ contacts per month reached out to, run the Loop GTM motion with the bundled script (local database, PlusVibe and Instantly pulls, SmartLead from an export). Suppress unsubscribes, stop replies, recipient bounces and plain "not interested" first and permanently, park non-responders for 14 to 30 days, return them to the eligible pool (3 attempts maximum, new copy every pass), and let positive replies leave the loop for a human. Dry run for the first week, and a human loads and starts every campaign.

---

## Session Discipline (every single session, no exceptions)

- Running more than one client, or been away? Start the day with **`/catch-up`**. It ranks what needs you across every client, then you pick one.
- After a client call, run **`sync-calls`** to turn it into notes in `clients/<slug>/calls/` and proposed updates to `client.md` and `strategy.md`.
- Start with **`/client [name]`** to load full context: client.md, strategy.md, last handoff, file inventory.
- Do the one thing you came to do.
- End with **`/handoff`**: write what was done, decisions made, the next 3 things to do, and any open questions, into `HANDOFF.md` plus a dated entry in `sessions/`.
- Use **`/init`** the first time you open any new or unfamiliar repo, it digests what's inside before you touch anything.
- Once a week, run **`/update-from-tim`** (or let the weekly scheduled task do it) to bring in Tim's latest skills and context. It never touches your clients or files you edited without asking. See `context/staying-up-to-date.md`.
- Use **`/find-skills`** when you need a capability this repo doesn't have yet. It searches GitHub, shows the top 3 public options by stars, and only installs one after you approve it.
- Every new or resumed chat auto-backs up your uncommitted work to your private GitHub repo in the background (`session-sync`), so a compacted context window never loses what's already on disk. It never replaces `/handoff`, still write that at the end of a session.

---

Something not working? Read `context/troubleshooting.md` before asking for help. Working with other people in one repo? Read `context/shared-repo-workflow.md`. Want to see everything Louis showed, in order? `context/replay-louis-session.md`.

## Full Skill and Command Reference

| Name | Source | What it does |
|---|---|---|
| `client.md` / `/client` | GTM List Lab | Loads a client's full context at session start (including `strategy.md`) |
| `find-bucket` | Unlock GTME | Phase 0: identifies the bucket (A to D) and writes `BUCKET.md` |
| `gtm-strategy` | Unlock GTME | Runs Phase 1 and writes `strategy.md` (research, segments, personas, positioning). Source material: `playbooks/gtm-strategy-masterclass.md` (Tim's full B2B GTM Strategy Masterclass, with worked examples for every framework used in Phase 1) |
| `setup-stack` | Unlock GTME | Phase 0.5: records your tools (including the cohort free tools Clay, Cornersight, HeyReach, Twain, Loopster, Company Enrich) in `STACK.md` and sets up `.env` for keys |
| `stack-infographic` | Unlock GTME | Turns `STACK.md` into an HTML infographic: 6 mission-critical categories (Claude, CRM, email automation, domains + mailboxes, LinkedIn automation, email finder) plus 5 Clay can usually find or replace (verifier, catch-all verifier, Clay, paid Clay, other), flags what's still missing; roadmap pages link a copy-paste prompt that runs it |
| `inbox-deliverability` | Unlock GTME (checker by Andrew Luxem, MIT) | Domains, mailboxes and warmup with the community's InboxKit, then DNS, copy, bounce and blocklist checks |
| `mafia-offer` | Louis van Wyk (MIT) | Reframes the cold opener so the buyer feels chosen, runs before copy |
| `cohort-databases` | Unlock GTME | Filters the free cohort databases (coach.unlockgtme.com/downloads) to your ICP |
| `playbooks/hormozi-wiki/` | cdeistopened | Offer, lead gen and sales frameworks as reading material. No licence file; included by Tim's decision, see `THIRD_PARTY_NOTICES.md` |
| `contact-data` | Unlock GTME | Free-first path to real emails and phones, paid only with approval |
| `verify-emails` | Unlock GTME (Reoon API route by Szymon Kądzielawa) | Verifies emails (free route with Reoon, Reoon API with your own key, or your own ZeroBounce key), builds the verified send list |
| `clay-table-planner` | Tim Yakubson | Plans a Clay table with Input, Clay Action, Output before building |
| `load-sequencer` | Unlock GTME | 12 point pre-send gate, import file or paused campaign, never starts sending |
| `sync-calls` | Unlock GTME | Call recorder (Fathom recommended) to `clients/<slug>/calls/` and proposed `client.md` updates |
| `loop-gtm` | Louis van Wyk | Re-engagement loop: suppress first, 14 to 30 day timer, eligible pool, 3 attempts |
| `process-to-skill` | Louis van Wyk's workflow | Map a process, `grill-me`, spec, `to-tickets`, build one ticket per fresh chat with `implement`, then package it as a skill |
| `grill-me`, `grilling` | Matt Pocock (MIT, adapted) | One question at a time interview to sharpen a plan or process |
| `to-tickets`, `implement` | Matt Pocock (MIT, adapted for GTM) | Break a process into tickets (local files by default), do one ticket per fresh chat |
| `setup-obsidian` | Unlock GTME | Install Obsidian and open `brain/` as your second brain |
| `skill-audit` | Unlock GTME | Quarterly skill review: duplicates, unused, stale, risky |
| `/catch-up` | Unlock GTME | Morning command: ranks what needs you across all clients |
| `update-from-tim` / `/update-from-tim` | Unlock GTME | Weekly: brings Tim's new and updated system files into your private repo, merges files you edited with you, never touches your clients |
| `playbooks/hafsa-khalid-copywriting.md` | Hafsa Khalid | Reading material: research-first copywriting, Segment/Message/Offer and testing rules. Feeds strategy and reporting. The `copywriter` skill follows Tim's method, not this playbook |
| `new-client` | GTM List Lab | Interviews you or reads a site to build client.md |
| `offer-builder` / `/offer` | GTM List Lab | Forces the offer into a cold-email-ready, risk-reversed shape |
| `list-builder` | GTM List Lab | Builds scored company/contact lists via Clay or free research |
| `new-campaign` | GTM List Lab | Turns client.md + list into a segment and 3-email sequence brief |
| `copywriter` | Tim Yakubson | Writes the email sequence from the client's style guide, never invents a fact, 5 person preview first |
| `spintax` | Tim, adapted from growthenginenowoslawski/coldoutboundskills (MIT) | Adds wording variants for deliverability and checks every combination |
| `campaign-report` / `/report` | GTM List Lab | Turns a campaign export into reply/meeting numbers plus next actions |
| `handoff` / `/handoff` | GTM List Lab | Saves session context so nothing is lost between chats |
| `session-sync` | Unlock GTME | Auto-backs up uncommitted work to your private GitHub repo on every chat start/resume, so a compacted context window never loses what's on disk |
| `find-skills` / `/find-skills` | GTM List Lab | Finds and installs new public skills from GitHub, with your approval |
| `connect-github` | GTM List Lab | Walks a beginner through Git/GitHub setup |
| `connect-clay` | GTM List Lab | Installs and authenticates the Clay CLI |
| `connect-supabase` | GTM List Lab | Sets up Supabase as the company/contact data brain |
| `obsidian-markdown` | Obsidian skills | Reference for wikilinks, callouts, properties, embeds |
| `obsidian-bases` | Obsidian skills | Builds database-style dashboard views over your notes |
| `obsidian-cli` | Obsidian skills | Reads/writes directly into a running Obsidian vault |
| `obsidian-headless` | Obsidian skills | Runs Obsidian Sync/Publish without the desktop app (advanced/optional) |
| `json-canvas` | Obsidian skills | Builds visual canvas/whiteboard layouts |
| `defuddle` | Obsidian skills | Scrapes a web page into clean markdown |
| `knap` | Obsidian skills | Renders scraped/structured data into a markdown note template |
| `humanizer` / `/humanizer` | Humanizer | Rewrites AI-sounding copy to read like a human wrote it, without changing the meaning |

---

## Homework / Checklist for Students

Before you're allowed to call a GTM project "set up," you should have:

- [ ] `STACK.md` written (setup-stack) and keys added to a local `.env`
- [ ] `BUCKET.md` written (find-bucket), and a client folder that matches the bucket (a real practice client if you are Bucket D)
- [ ] `strategy.md` with Product & Pain plus research notes (language bank, objections, SWOT), Persona (first pass), the Market/Segment/Persona/Angle table, the Persona x Tier Matrix, and Positioning & Offer
- [ ] `client.md` filled in, informed by the strategy work above (not guessed independently)
- [ ] An offer that passes all 5 offer-builder criteria
- [ ] A scored list of 10-20 companies for your first segment, built with the method plan from `list-builder` (at least 2 of the 6 methods where your ICP needs it) and the sample QA numbers
- [ ] `costs.csv` for the client, and you can say what one month costs to run (`scripts/cost_report.py`)
- [ ] A 3-email sequence brief and the actual copy, Humanizer-passed
- [ ] A working `/client` → `/handoff` habit, checked by having a teammate or instructor open your repo cold and understand where things stand from `HANDOFF.md` alone

---

*This system is taught across the Clay GTM Engineer Cohort (Unlock GTME). Built from Louis van Wyk's GTM List Lab, the official `obsidianmd/obsidian-skills` pack, the `blader/humanizer` skill, Kellen Casebeer's Message-Market Fit framework, the Multi-Persona Hypothesis framework, and Hafsa Khalid's Complete Copywriting Playbook. Give this file away freely, it's meant to be forked.*

---

## House rules that override the source material

Where the playbooks disagree with how we work, these win:

- **No em dashes or en dashes, ever, and no dashes as connectors.** Hafsa's guide suggests a "regular dash" and dashes for imperfection. We use commas, full stops and brackets instead. For the "light imperfection" she wants, use a sentence starter like "And" or one bracketed thought.
- **Word counts come from the client's `style_guide.json`.** If it is silent: email 1 50 to 120 words, email 2 40 to 100, email 3 25 to 60.
- **Reading level:** plain words, aim for a 12-year-old. Her sources say 10-year-old, 12-year-old and 10th grade, so this is the middle one.
- **Free first.** Free sources and free plans before paid tools, paid only with approval and a 10 row test.
- **Recontact window:** 14 to 30 days between touches to the same person, 3 attempts maximum, never recontact an unsubscribe, a stop reply, a hard bounce or a plain "not interested".
- **Placeholders:** her "no fill-the-gap templates" rule is kept as a process, not a ban. Write 3 hand-made versions for one real prospect first, then add variables.
