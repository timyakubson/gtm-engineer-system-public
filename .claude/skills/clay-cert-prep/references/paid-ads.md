# Paid ads notes

Use these to shape questions, not to answer them. The candidate's scenario decides what applies.

## A typical order of work
1. Bring in the one real audience, untouched. Decide which use case it is: named accounts, retargeting, an intent audience, or a customer seed for a lookalike.
2. If it is a seed audience, decide and write down which customers belong in it and why, before touching match rate.
3. Save the before: the platform's own finished match result for this audience, with a date and which platform.
4. Clean identifiers. names, emails, domains. A messy value cannot match even when a real one exists for that person.
5. Decide what to exclude. anyone who should not be advertised to, and anything under the platform's own minimum audience size.
6. Fill in whatever the chosen platform matches on. personal email, work email, phone, name and company, or a company domain.
7. Gate. no row reaches a paid lookup unless it already cleared exclusion and belongs to the chosen use case.
8. Enrich the gated rows, cheapest source first, stop at the first verified result per field.
9. Sync once to the platform's own audience object. decide how a re-sync will not double count or duplicate it.
10. Evidence. the after match result, same platform and same date format as the before, the lift in points, and cost per additional matched row.

## Trap kinds to ask about
- A lift that is really just excluding people who did not match, not finding more of them.
- Someone who should not be in the audience at all, reaching it on the way to a higher match rate.
- An email Clay made up or guessed, rather than found and verified.
- The platform's own minimum audience size quietly dropping the sync, so a low number looks like a bug instead of a size problem.
- The same person counted twice because dedupe ran on the wrong field, such as a name instead of a stable ID.
- A seed audience padded with customers who do not actually represent who you want more of.

## Questions for the "why" quiz
- Why does matching more of this audience actually help the business, not only the platform's own number?
- What is the cheapest field you filled in first, and why that order?
- How do you know the lift is not from dropping people, rather than finding them?
- What stops the same person from being synced to the platform twice?
- Why this platform and not another, for this audience and this use case?
