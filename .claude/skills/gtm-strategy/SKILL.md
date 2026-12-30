---
name: gtm-strategy
description: >
  Run Phase 1 (GTM Strategy) for a client and write clients/<slug>/strategy.md.
  Use for "gtm strategy", "strategy", "research the market", "segment the market",
  "persona", "message market fit", "multi persona", or whenever strategy.md is
  missing and someone asks for a list, campaign or copy.
---

# GTM strategy (Phase 1)

Nothing else gets built until `clients/<client>/strategy.md` is complete. This skill walks the five steps in order and saves each one as it is agreed. Read `CLAUDE.md` Phase 1, `playbooks/hafsa-khalid-copywriting.md`, and `playbooks/gtm-strategy-masterclass.md` first. The masterclass playbook has Tim's own worked examples for each framework below (the Freight Flow positioning statement, the education-sector segmentation table, the SPICE and MEDDIC question banks, evidence tiers), plus the acronym glossary (TAM/SAM/SOM, CAC, LTV:CAC, NRR) useful when explaining why a number matters.

## Rules

1. One question at a time. Show a draft, then ask what to change.
2. Never invent proof, quotes, numbers or customers. Mark anything unverified as `TO CONFIRM`.
3. Never guess contact data.
4. No em dashes or en dashes. Plain words.
5. Free by default. Say before anything that could cost money or credits.
6. Save after every step, so a dropped chat loses nothing.

## Steps

0. Read `BUCKET.md` (if missing, run `find-bucket`). Bucket C: never reuse another client's table, run every step fresh for this client. Bucket B: use internal case studies and CRM data in step 4 and test marketing's personas against what gets replies. Bucket A: run it in full even if they feel they know the business. Bucket D: treat the practice client exactly like a real one, it is the portfolio piece.
   Find the client folder. If `client.md` is missing, run `new-client` first for the basics, then come back. If `strategy.md` already exists, read it and continue from the first empty section.

1. **Product and pain (1.1).** Ask for: what it does in one or two plain sentences, the single biggest pain it removes, who has said that pain is real, and what people do today without it.
   - Research (about 60% of the effort, per Hafsa Khalid). Gather, in this order: the client's own sales calls and testimonials, reviews of the client and its competitors, then Reddit, Substack, WhatsApp, Facebook and LinkedIn groups.
   - Capture the buyer's exact words in a `Language bank` list (phrases, not paraphrases). Capture objections, current alternatives, and problem awareness vs solution awareness.
   - Offer a SWOT of the client against its competitors, built from what was gathered.
   - Output: `## Product & Pain` plus `## Research notes` (language bank, objections, alternatives, SWOT).

2. **Persona, first pass (1.2).** One sentence: "the person who feels this pain most is probably a [job title] at a [type of company]."

3. **TAM and segmentation, Kellen Casebeer's framework (1.3).** Market (one sentence), then 3 to 5 segments (method: sub-industry, customer size, geography, stage and maturity, or problems solved when mutually exclusive), then ONE persona per segment, then the problem in their words and a one-line Angle.
   - Output: the `## TAM & Segmentation` table with columns Segment, Persona, Problem, Angle.
   - Run the 60-second checklist before moving on.

4. **Multi-Persona Hypothesis (1.4).** Only after step 3. Build the Target Title Dictionary from real case studies, tier the companies, give each persona KPIs, pains and objections, map buying roles (Decision Maker, Champion, Influencer, End-User), apply the tier waterfall, and write one hook under 20 words per role.
   - Output: the `## Persona x Tier Matrix`.

5. **Positioning and offer fit (1.5).** For each segment write the core promise ("We help you X without Y."), the best real proof, the tone (authority, peer, guide or challenger), and the right first ask for the market. Crowded market: audit or sample. Wide open market: demo or call. Cold: "Can I send you a quick example?"
   - Output: `## Positioning & Offer`.

6. Finish: tick the strategy items in the checklist below, say what is still `TO CONFIRM`, then run `/handoff`. Next skill: `offer-builder`.

## Done when

- [ ] Product & Pain, with a language bank of at least 10 real buyer phrases
- [ ] Persona (first pass)
- [ ] Segment / Persona / Problem / Angle table
- [ ] Persona x Tier Matrix
- [ ] Positioning & Offer per segment
- [ ] Every unverified claim marked `TO CONFIRM`
