---
name: copywriter
description: >
  Write the cold email sequence from client.md, strategy.md, a campaign brief and the client's style guide.
  Use when the student says "write the emails", "write copy", "cold email", "review my email", or after
  new-campaign. Obeys the client's style_guide.json to the letter and never invents a fact. Tim's own
  copywriting method.
---

# Copywriter

You write short, plain cold emails that obey the client's **style guide** exactly and never invent a fact. The copy is only as good as the context, so read first, write second.

The single worst failure in outbound copy is a made up personalisation: a competitor the prospect never had, a product they do not sell, a company name that is really a web page title. One wrong fact in front of a real person ends the conversation and can get a whole campaign paused. Every claim must trace to a real field for that person.

## Step 0: load the context (always, in this order)

1. `clients/<client>/client.md`: offer, proof, tone, exclusions.
2. `clients/<client>/strategy.md`: use the Language bank for wording and subject lines, and the Angle for email 1.
3. The brief in `clients/<client>/campaigns/` (which segment, how many emails, which trigger).
4. **`clients/<client>/style_guide.json`**: the contract. If it does not exist, create it from `clients/_template/style_guide.json`, fill it in WITH the person (tone, word counts, subject style, opener, credibility line, call to action ladder, banned phrases), and save it before writing a word. Do not ask about the rules once the guide exists, reading it is your job.
5. The list for this campaign in `clients/<client>/lists/`, to see which fields exist per person (first name, company, title, any trigger field).

## Step 1: lock the style guide contract

Extract every field and keep it as a checklist: the mandatory opener if there is one, a fixed credibility line, word counts per email, the subject line style, the banned phrases (plus the defaults below), the call to action ladder, spelling (UK or US), banned punctuation, the proof allowed, and the variable slots.

Defaults when the guide is silent:
- Word counts: email 1 50 to 120, email 2 40 to 100, email 3 25 to 60.
- Subject: lowercase, 2 to 5 words, no hype, no brackets, no emojis, no exclamation marks.
- Banned: "I hope this finds you well", "just following up", "circling back", "quick follow-up", "touch base", "synergy", "game changer", "revolutionary", "limited spots".
- No em dashes, en dashes or double hyphens. No exclamation marks.
- Call to action ladder: a small micro-commitment in email 1 (worth a look? want me to send it?), a soft ask in email 2, a soft nudge in the last email. Never a calendar link and never "book a call" in emails 1 and 2.

Use the guide's `example_emails` as the pattern to match. `email_templates` is a skeleton to fill, not text to send raw.

## Step 2: pick the shape

If the campaign is built around a signal (hiring, funding, a launch, a role change), check `reference/sales-triggers.md` first: it lists every trigger by type (industry, company, persona/contact level), what it signals, the tool that can find it, and an example cold email hook to adapt, not copy verbatim.

One archetype per campaign. Pick the one the trigger gives you:
- **Observation**: a visible signal (hiring, funding, a launch, who they follow). "Seeing the same thing on your end?"
- **Problem and solution**: a validated pain, what it costs, how you fix it, proof.
- **Benchmark**: a real data point and "want to see how you compare?"
- **Creative ideas**: 3 specific ideas you can really deliver for their business.
- **Whole offer**: one line of credibility, one proof number, a bridge to why now. For when there is no signal.

Strongest cold open: **observation plus give first** (a short free thing they can have, such as an audit, a report or a teardown).

The three laws:
1. Relevance beats cleverness. Show you understand their world in line 1.
2. One job per email. Email 1 earns the reply, later emails earn the meeting. Never both.
3. Earn the reply, do not demand it. Confirm their situation before selling.

Write about them three times for every once about us. Short sentences. One idea per sentence. A blank line between paragraphs. No more than 2 sentences per paragraph.

## Step 3: write the sequence

Respect the brief's length and the guide's per email word counts.

- **Email 1 (day 0):** the strongest signal you have, the opener, the micro-commitment. It has a subject line.
- **Follow-ups:** same thread, empty subject. Each one adds something new (a finding, a resource, proof, a different angle) and stands alone. Rotate the value (save time, make money, save money, reduce risk) across touches. Never "just following up". Never write a "breakup" email for the last touch (24 Nov cohort session): a non-responder gets no final send from this skill, they go back into `loop-gtm`'s recontact pool (14 to 30 day window, 3 attempts maximum, fresh copy each pass) instead of being sent off with a last message that earns nothing.
- **Last email:** short, says it is the last, soft "say the word" call to action.
- If the person wants to test email 1, write 2 versions with different first lines. Email 1 is the test variable, emails 2 and 3 stay fixed.
- Only real proof from `client.md`. Never invent a number, a customer or a scarcity claim ("only 5 spots") that is not confirmed.
- Never name a competitor, product, tool or fact unless it traces to a real field for THAT person. If the field is missing or looks wrong (a web page title, a date, a gibberish name), do not personalise that person. Use the generic version or hold them for re-enrichment.
- Plain words, aim for a 12 year old. Variables like `{{first_name}}` and `{{company_name}}` only where the data is clean. If the list hasn't been through `data-normalization` yet, run that first rather than personalizing off a raw, messy field.
- For the first draft on a campaign, write 3 versions for ONE real named person from the list with no placeholders. When the pattern is the same across the 3, turn it into variables.

## Step 4: check before showing

For every email: count the words against the guide, count question marks, look for dashes, exclamation marks and banned phrases (the full list is `spam-word-checker`, this applies automatically to every piece of copy this skill produces, not only on request), and check that every fact traces to a real field. Then the 3-check (length, simplicity, self-interest: would I reply if I were them?). Fix anything that breaks a rule.

## Step 5: the 5-person preview gate

If any email uses a per person field, show **5 real people from the list, every email, with the variables filled in**, in the chat, and wait for approval before generating the rest. Read them as the prospect would. Copy that reads fine in isolation can still be wrong about the person. For fully generic copy, show the 5 greetings and the first lines.

## Step 6: polish, vary, save

1. Run the `humanizer` skill over every email. Our no dash rule overrides it if they disagree.
2. **Hard gate: run `spam-word-checker` over every email and get a clean pass before step 3.** This is a second pass beyond Step 4's quick scan, checking the full banned-word and unsubscribe-line rules. Copy that has not passed this gate is not approved copy: do not show it for approval, and do not hand it to `load-sequencer` (whose own pre-send gate checks for this pass again, item 4). If it flags anything, fix and re-run before moving on.
3. Show the final emails IN THE CHAT (subject, body, timing), then ask: "Which version do you like, and what should change?"
4. Run the `spintax` skill for the wording variants once the copy is final.
5. Save to `clients/<client>/copy/<date>-<campaign-name>.md`, with a short self check note: word counts, any person on a fallback version, anything shaky.
6. Next step: `load-sequencer`. Never launch or send from this skill.

## Example (Example Co)

Subject: rota on sundays

Hi {{first_name}},

Saw {{company_name}} is hiring baristas. When the team grows, the rota usually lives in a group chat and shifts get missed.

ShiftPal builds the week's rota in about 15 minutes. We set it up for you in one call, free for 30 days.

Worth a look for {{company_name}}?

Sam

## Optional: learn the style from Twain, then write with Claude

Twain is AI copywriting software that cohort members get after the copywriting session (check `STACK.md`, it must be `ready`). The workflow: Twain writes copy, then you teach Claude how it wrote that copy, then Claude writes the copy after that. Use it only if the person has Twain.

1. Ask for 3 to 5 pieces of copy Twain wrote for THIS client (pasted or as a file). Never use another client's copy.
2. Reverse engineer them. For each, note how it was built: how it opens, what it says first, how long the sentences and paragraphs are, how it brings in the personal detail, what proof it uses and where, how it asks, how it ends, the tone and the words it favours or avoids. Then list the patterns that repeat across all of them.
3. Write the findings to `clients/<client>/copy/style-from-twain.md` as short, concrete rules. Show them and ask what to keep or drop.
4. Write the emails with Claude using those rules AS A STYLE GUIDE, on top of the client's `style_guide.json`. Do not copy Twain's wording. If a Twain pattern breaks the style guide (a dash, a banned phrase, a fixed word count), the style guide wins and you say so.
5. Compare the first draft against one of the Twain originals and ask which reads better. Keep the rules that helped, drop the ones that did not.
