# Tech stack guide (free first, paid second)

Read by `setup-stack`, `contact-data`, `list-builder` and `loop-gtm`. Sources: Tim Yakubson's Clay session (10 Nov 2026) and Louis van Wyk's Claude Code session (11 Nov 2026). Prices and plans change, so check each tool's current pricing page before recommending it. Tools marked (partner) are Unlock GTME partners or deal holders, so say so when you recommend them.

## The rule

1. Use what the person already has.
2. Then free sources and free plans.
3. Then paid, and only with approval: say what it costs, test 10 rows first, then scale.

## Orchestration vs execution

- **Orchestration** centralises data and connects providers: Clay, Claude Code.
- **Execution** is the sending side: email and LinkedIn automation. In the Input, Clay Action, Output lens, execution tools are usually the Output.

## Cohort free tools (Unlock GTME members)

Cohort members get access to a set of tools. `setup-stack` asks which ones a person actually has, because access differs and some arrives later.

| Tool | Used for | Notes |
|---|---|---|
| Clay | company and people data, enrichment, tables | Per-student workspace link when provided. Free plan limits apply |
| Cornersight | social signals: tracks LinkedIn engagement (likes, comments) on profiles and keywords to find active leads (from Alfredo Talib's session summary, 12 Nov) | Infer interest, do not say "I saw you liked X". Tim to confirm access and use for students |
| HeyReach (partner) | LinkedIn automation | Key in `.env` |
| Twain | AI copywriting. You have it write copy, then teach AI to reverse engineer how Twain wrote it, so Claude writes copy in that style after Twain. (Tim) | Access is given after the copywriting session, so mark it `waiting` until then. See the optional step in `copywriter` |
| Loopster | data and enrichment lookups | **Access to be confirmed with the FullEnrich team.** Do not assume FullEnrich itself is included in the cohort seat. Key in `.env` |
| Company Enrich | company and contact enrichment | Key in `.env` |
| Cohort databases | free lead databases at https://coach.unlockgtme.com/downloads | Cohort login. Student downloads the file, `cohort-databases` filters it. Never share the files |

Offer the cohort databases to founders (Bucket A) and agencies or freelancers (Bucket C), and to Buckets B and D when they provide lead generation or GTM services.

## By category

### Call recorder
- **Fathom (recommended): free plan.** Use it unless they already have another.
- Others: Fireflies, Granola, Otter. Any tool works if it can export summaries or transcripts.
- Used by `sync-calls`.

### Company and people data (choose the method first, then the tool)

There is no single best source. It depends on where the ICP exists and how easy it is to find (Marco Pereira, List Building 101). `list-builder` walks through it: understand the ICP, pick the method and the tools you already have, then QA a small sample and compare providers before you scale. The six methods and their tools:

| Method | Best when | Tools named in the session |
|---|---|---|
| 1. LinkedIn-based data | big, clear B2B market, the default (about 80 percent of cases) | Prospeo, AI Ark |
| 2. Lookalike tools | niche but fuzzy ICP | Ocean.io, Disco, Company Enrich |
| 3. Google Maps scraping | local and service businesses | Serper, Openmart, Apify |
| 4. Custom scraping | hidden or structured sources: directories, associations, government sites | Cursor or Claude to write scrapers, Instant Data Scraper |
| 5. AI agents, semantic search | ultra niche, unknown TAM | Exa, Parallel, Manus, context.dev |
| 6. Unlimited data tools | high volume, cost matters more than precision | Enrichment API, GetLeads, FullEnrich, LeadOcean, BlitzAPI, Loopster |

Rules that go with it:
- Use what you already have first, then free sources (cohort databases, public research, Clay free plan), then paid with approval.
- Most real ICPs need two or more methods combined.
- A single provider often covers only 50 to 60 percent of a list. A waterfall (several providers in sequence) raises coverage and costs more, so compare on your own sample with `compare_providers.py` before choosing.
- Do not trust public vendor benchmarks, most are written by competitors. Use your own test, and the cohort's tool directory for non-sponsored rankings: https://www.unlockgtme.com/tool-directory
- Build and qualify the list outside Clay, then bring it in. Clay charges data and action credits for everything, so keep credits for enrichment and orchestration. Clay's own Find People, Companies and Jobs is weak (Tim's view), so do not rely on it for large lists.
- The unlimited-data tools consolidate over time as providers acquire or resell each other, so quality and stability can shift. Re-test them on a sample from time to time.

### Contact data (emails, mobiles)
- Free first: the client's own CRM and lists, public company contact pages, general company addresses (info@, hello@) for the company-address tactic in `offer-builder`.
- Never guess or pattern-match an address.
- Paid, with approval: FullEnrich, Prospeo, AI Ark. One provider at a time. Waterfalls (several providers tried in order) are expensive and create many columns, so test small.
- Email or personal address: recruiters usually need personal emails, most others want work emails.
- Mobiles: one provider is enough to start.

### Email verification
- Free start: Reoon (https://www.reoon.com/email-verifier/, up to 600 free verifications a month, bulk CSV upload; lifetime deal at https://appsumo.com/products/reoon-email-verifier/). Use `import_reoon.py` in `verify-emails` to bring its results back in, or, with an API key (paid plan or the AppSumo deal), `verify_reoon.py` with `REOON_API_KEY` in `.env`. Also use a catch-all verifier for catch-all rows.
- Or buy directly (for example ZeroBounce) and connect it with your own API key. Tim's point: verifying inside Clay costs roughly 3 to 4 times the direct price.
- No verified status, no send. Catch-all handling belongs to the deliverability session.

### Domains and mailboxes
- Buy sending domains and mailboxes outside Clay, never send from the client's main website domain.
- The community's white-labelled **InboxKit** is the recommended route. Links and videos are in `.claude/skills/inbox-deliverability/references/inboxkit-setup.md`, and `inbox-deliverability` walks through setup and checks. Third-party sources say InboxKit automates domain registration, DNS and Google or Microsoft mailbox setup, but confirm what the white-label version does from the community videos.
- Check DNS (SPF, DKIM, DMARC), copy and blocklists with the free open source checker `deliv` before the first send.

### Sequencer (the Output for email)
- **Each client can use a different sequencer, so the choice is made per client** and recorded in `clients/<client>/tools.md`.
- Use a specialist tool: SmartLead, Instantly, PlusVibe, or EmailBison (advanced).
- Avoid HubSpot, Apollo or Outreach sequences for cold email. Tim and Louis both said they are poor at it.
- Domains and mailboxes are bought outside Clay, with warmup, and covered in the deliverability sessions.

### LinkedIn
- Sales Navigator or Recruiter for finding people, and an automation tool such as HeyReach (partner) or Swarm Hit for sending. LinkedIn is capped at roughly 25 connection requests a day per account, so it does not scale like email.
- Multichannel: Lemlist (deal holder), Growth Machine, Swarm Hit.

### CRM
- A spreadsheet is fine at the start. Attio and HubSpot are the usual next steps.

### Database
- Supabase. Louis's figures: about a $25 a month plan, 7 clients, roughly 50 to 70k companies and 150 to 200k prospects per client project. Skip it for a first client. Worth it once there are 3+ clients or 50k+ contacts per month reached out to, because it stops you paying to re-find and re-verify the same people. It also feeds `loop-gtm`.
- Do not make a client sign up for their own free account just to hold your data.

### Clay
- Free plan on their own account first. If you use a client's account they see the cost, and if you use your own you carry the credit risk. Louis noted you may not need Clay for a first client at all, because the Clay CLI is the real value.
- Cohort students: use the per-student workspace link when Unlock GTME provides it. If a signup link fails, ask in the Circle community.
- Own Anthropic key on Claygent makes the AI step almost free (you still pay the action credit). Leave the model on Auto.

## Where each tool sits in the Input, Clay Action, Output lens

| Input | Clay or Claude Code action | Output |
|---|---|---|
| Company list, people list, job data | Enrich, qualify, personalize | Sequencer, LinkedIn tool, call script or battle card, CRM record or task |
