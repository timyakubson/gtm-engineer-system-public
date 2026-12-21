# Outbound notes

Use these to shape questions, not to answer them. The candidate's scenario decides what applies.

## A typical order of work
1. Bring in the account data untouched.
2. Clean names and domains. Flag duplicates and parent and subsidiary pairs.
3. Exclude: customers, open deals, your own company, do not contact. Keep a visible reason.
4. Qualify or score with free logic first. Decide the tiers.
5. Gate: one flag says whether a row may reach paid steps.
6. Paid enrichment and signals, only on gated rows.
7. Find the right person. Decide what happens when there is none.
8. Contact data, cheapest source first, stop at the first verified result, misses go to review.
9. Message: what the AI may say, and what it must never claim.
10. Push to the destination once. Then evidence: test rows, counts, cost per qualified row.

## Trap kinds to ask about
- The same company written two ways, or a subsidiary that should roll up to a parent.
- Activity that looks recent but is old against the as-of date you write down.
- Accounts that look qualified but should be excluded.
- Missing or wrong domains, which make enrichment miss or hit the wrong company.
- Free text that reads like an instruction to an AI column.
- Claims about a company with no source behind them, which an AI line could repeat.

## Questions for the "why" quiz
- Why does a row stop where it stops?
- What does one qualified row cost, and how did you keep it down?
- Why this person and not someone more senior?
- What stops the message from claiming something you cannot back?
- What happens if the push runs twice?
