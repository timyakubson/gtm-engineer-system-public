# Inbound notes

Use these to shape questions, not to answer them. The candidate's scenario decides what applies.

## A typical order of work
1. Receive the submission (a webhook or form). Decide how you know it is genuine.
2. Validate: broken or incomplete submissions, junk, personal email addresses, missing company.
3. Dedupe repeat submissions from the same person or company.
4. Match against the CRM: existing customer, open deal, owned account.
5. Qualify or score with free logic first. Decide what goes to a person to review.
6. Gate: one flag says whether a row may reach paid steps.
7. Paid enrichment, only on gated rows.
8. Route: segment, territory, owner, and a fallback when the owner is missing or away.
9. Push to the destination once, with a way to retry a failed push.
10. Evidence: timestamps for speed to owner, test rows for each branch, counts.

## Trap kinds to ask about
- A field type that silently blanks a bad value, so the bad row looks clean.
- The same person submitting twice within seconds, or from two addresses.
- A request that is support or a customer question, not a new lead.
- A lead that belongs to an account someone already owns.
- An owner who cannot take the lead right now.

## Questions for the "why" quiz
- What happens to a submission you cannot trust?
- Why does this lead go to this owner?
- What reaches a person to review, and why not automatic routing?
- How do you know a push landed once?
- How fast does a good lead reach its owner, and how did you measure it?
