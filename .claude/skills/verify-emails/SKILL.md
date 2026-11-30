---
name: verify-emails
description: >
  Verify the emails in a contacts CSV with the person's own verifier account
  (ZeroBounce by default), add an email_status column, and produce a send list of
  verified addresses only. Use after contact-data, or when someone says "verify
  my emails", "clean my list", "check bounces", "is this list safe to send". Uses
  a bundled script that does nothing unless told to.
---

# Verify emails

No verified status, no send. Verification is cheaper bought directly with the person's own API key than done inside Clay (Tim's session: roughly 3 to 4 times cheaper). This skill checks the list, marks each address, and builds the send list.

## Rules

1. Read `clients/<client>/tools.md` and `STACK.md` for the verifier (the client file wins). Default is ZeroBounce, key `ZEROBOUNCE_API_KEY` in `.env`. Reoon with an API key uses `verify_reoon.py` and `REOON_API_KEY` (see "Reoon API route"). If the person uses another verifier, export the CSV from it and use Step 6 instead.
2. **The key goes in `.env`, never in the chat.** If it is missing, tell them how to add it and stop.
3. **Approval gate.** Verification spends credits. Show: rows to check, estimated credits (about 1 per email, check their plan), and the balance if they are happy for the free balance call. Ask for a clear yes. Test on 10 rows first, show the result mix, ask again, then run the rest.
4. Never overwrite the input file. The script writes `<name>-verified.csv`.
5. Do not send, upload or load anything from this skill. It only produces files.
6. Never touch the script's safe defaults: with no flags it makes no calls.
7. Contact data is personal data. Keep files inside the client folder in a private repo.
8. No em dashes or en dashes.

## Free route: Reoon (no API key, no script spend)

Tim's recommendation in the walkthrough video: start with **Reoon** (https://www.reoon.com/email-verifier/). Its page offers up to 600 free verifications a month (20 a day plus 100 credits at sign-up, no card), a CSV upload for bulk checks, and a one-time credit pack if you outgrow it. For a lifetime deal see https://appsumo.com/products/reoon-email-verifier/ (check the price and terms on the page before buying, they change).

1. Student: open Reoon, upload `clients/<client>/lists/<date>-contacts.csv`, download the results CSV.
2. Run `python3 -I .claude/skills/verify-emails/scripts/import_reoon.py <contacts.csv> <reoon-results.csv>`. It adds `email_status` and writes `<name>-verified.csv`. It prints every Reoon status it saw, so check the mapping against what Reoon shows you. It was tested on invented files only.
3. Continue from the send list step below. Only `verified` goes out.

## Reoon API route (paid plan or AppSumo deal, key `REOON_API_KEY`)

If `STACK.md` or `tools.md` says Reoon with an API key, use the bundled script instead of the CSV upload. Same safe defaults and same steps as below, only the script name changes:

- Dry run: `python3 -I .claude/skills/verify-emails/scripts/verify_reoon.py <file>`
- Balance (free call): add `--credits`. It shows daily credits (reset every day) and instant credits (do not expire). Reoon spends daily credits first.
- 10 row test: `--run --limit 10`, then `--run` for the rest, each only after a clear yes.
- Mode is `power` by default (full SMTP check). `--mode quick` is shallower, never build a send list from it alone.
- If a list is bigger than the daily credits left, offer to split it across days so instant credits are kept as a reserve.

Also run a **catch-all verifier** on the `catch-all` rows if you want to send to them later. Catch-alls accept any address, so an ordinary verifier cannot tell if the person exists. Keep them out of the first send either way.

## Steps

1. Pick the file, normally `clients/<client>/lists/<date>-contacts.csv` from `contact-data`. It needs an `email` column.
2. Dry run (no calls, no cost):
   `python3 -I .claude/skills/verify-emails/scripts/verify_zerobounce.py <file>`
   Show the row count and estimated credits.
3. Ask whether to check the balance, then run `--credits` if yes (a free call).
   To test that the key and script work without spending anything, use ZeroBounce's sandbox addresses (`valid@example.com`, `invalid@example.com`, `catch_all@example.com` and others in their sandbox docs). They return fixed results and use no credits.
4. Ask for approval, then verify 10 rows: add `--run --limit 10`. Show the mix of verified, catch-all, risky and invalid. If the script prints `STOPPED EARLY`, show the person the reason (usually a wrong key or no credits), fix it, then rerun on the `-verified.csv` file it wrote (only the unchecked rows are sent).
5. If the mix looks sane, ask for approval for the rest and run `--run`.
6. Statuses written to `email_status`: `verified`, `catch-all`, `risky`, `invalid`, `unverified` (a call failed, retry later). Do-not-mail, abuse and spamtrap results are saved as `invalid` and must never be sent to or re-added.
7. Build the send list: only rows with `email_status = verified`. Save it as `clients/<client>/lists/<date>-send-list.csv`. Catch-all and risky stay out of the first send. Report the counts and the share removed.
8. Add every `invalid` address to the suppression list (database `suppressions` table if `loop-gtm` is set up, otherwise `clients/<client>/lists/suppressions.csv`).
9. After a paid run, offer to log the spend in `clients/<client>/costs.csv` (category `verification`, about 1 credit per email), only what the person confirms.
10. Next step: `load-sequencer`.
