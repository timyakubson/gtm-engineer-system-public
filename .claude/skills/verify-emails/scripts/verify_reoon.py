#!/usr/bin/env python3
"""Verify emails in a CSV with the Reoon Email Verifier API, using YOUR OWN key from .env (REOON_API_KEY).

Safe by default: with no flags it makes NO network calls and spends NO credits.
It only counts rows and prints the estimated cost.

  python3 -I verify_reoon.py contacts.csv                   # dry run, no calls
  python3 -I verify_reoon.py contacts.csv --credits         # check daily and instant credits (free call)
  python3 -I verify_reoon.py contacts.csv --run --limit 10  # verify the first 10 rows, ~10 credits
  python3 -I verify_reoon.py contacts.csv --run             # verify everything, ~1 credit per row

Mode: "power" by default (full SMTP check, slower, the one to trust for a send list). "quick" is faster
but shallower, use it only for a rough first pass. Reoon uses daily credits first (they reset every day),
then instant credits (they do not expire). Big lists: split them across days to stay on daily credits.

Writes a NEW file next to the input (<name>-verified.csv). Never overwrites the input.
Never prints the API key. Written from Reoon's public API docs, check them if a call fails,
endpoints can change: https://emailverifier.reoon.com/

Contributed by Szymon Kądzielawa.
"""
import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://emailverifier.reoon.com/api/v1"

# Reoon status -> our email_status (same mapping as import_reoon.py)
STATUS_MAP = {
    "safe": "verified", "valid": "verified",
    "catch_all": "catch-all", "catch-all": "catch-all",
    "role_account": "risky", "inbox_full": "risky", "unknown": "risky",
    "invalid": "invalid", "disposable": "invalid", "spamtrap": "invalid", "disabled": "invalid",
}


def load_env_key(env_path):
    """Read REOON_API_KEY from .env without printing it."""
    if os.environ.get("REOON_API_KEY"):
        return os.environ["REOON_API_KEY"].strip()
    if os.path.exists(env_path):
        with open(env_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("REOON_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


class ReoonError(Exception):
    """A failed call. fatal=True means every following call will fail too (bad key, no credits, SSL),
    so the run must stop instead of burning through the list."""

    def __init__(self, detail, message, fatal):
        super().__init__(message)
        self.detail, self.message, self.fatal = detail, message, fatal


SSL_HELP = ("Python cannot check HTTPS certificates on this machine (CERTIFICATE_VERIFY_FAILED). "
            "On a Mac with Python from python.org, run 'Install Certificates.command' in your "
            "/Applications/Python 3.x folder, then try again.")


def api_get(path, params, timeout):
    """Call Reoon and return the JSON. Raises ReoonError with Reoon's own reason on any failure.
    Reoon answers errors as {"status": "error", "reason": "..."}, e.g. HTTP 401 "Invalid API key."."""
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "gtm-engineer-system"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code, raw = resp.status, resp.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    except urllib.error.URLError as e:
        if "CERTIFICATE_VERIFY_FAILED" in str(e.reason):
            raise ReoonError("ssl_error", SSL_HELP, fatal=True)
        raise ReoonError("network_error", f"Network error: {e.reason}", fatal=False)
    except (TimeoutError, OSError) as e:
        raise ReoonError("timeout" if isinstance(e, TimeoutError) else "network_error",
                         f"Network error: {type(e).__name__}", fatal=False)
    try:
        data = json.loads(raw.decode("utf-8"))
    except ValueError:
        data = None
    reason = str(data.get("reason", "")).strip() if isinstance(data, dict) else ""
    is_error = not isinstance(data, dict) or code >= 400 or str(data.get("status", "")).lower() == "error"
    if not is_error:
        return data
    # Errors that will repeat on every call: wrong key, no credits, blocked or rate limited account.
    # A 200 with status "error" is treated as fatal too, it is never a real verdict on the email.
    fatal = code in (401, 402, 403, 429) or (code < 400 and isinstance(data, dict)) or "credit" in reason.lower()
    detail = f"reoon_error:http_{code}" + (f":{reason}" if reason else "")
    msg = f"Reoon error (HTTP {code}): {reason or 'no reason given'}"
    raise ReoonError(detail.replace(",", ";"), msg, fatal)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_path")
    ap.add_argument("--email-col", default="email")
    ap.add_argument("--env", default=".env")
    ap.add_argument("--mode", choices=("power", "quick"), default="power")
    ap.add_argument("--credits", action="store_true", help="check credit balance (free call)")
    ap.add_argument("--run", action="store_true", help="actually verify (spends credits)")
    ap.add_argument("--limit", type=int, default=0, help="only the first N rows that need checking")
    args = ap.parse_args()

    with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys()) if rows else []
    if args.email_col not in fields:
        sys.exit(f"No '{args.email_col}' column. Columns found: {fields}")

    todo = [r for r in rows if r.get(args.email_col, "").strip() and r.get("email_status", "unverified") in ("", "unverified")]
    if args.limit:
        todo = todo[: args.limit]
    print(f"Rows in file: {len(rows)}")
    print(f"Rows needing verification: {len(todo)} (about {len(todo)} credits, 1 per email, mode {args.mode})")

    if not (args.run or args.credits):
        print("Dry run only. No calls made, no credits spent. Add --credits to check balance or --run to verify.")
        return

    key = load_env_key(args.env)
    if not key:
        sys.exit("REOON_API_KEY not found in .env or the environment. Add it to .env yourself, never in the chat.")

    if args.credits:
        try:
            data = api_get("check-account-balance/", {"key": key}, 30)
        except ReoonError as e:
            sys.exit(f"Could not read credits. {e.message}")
        print(f"API status: {data.get('api_status')}")
        print(f"Daily credits left: {data.get('remaining_daily_credits')}")
        print(f"Instant credits left: {data.get('remaining_instant_credits')}")
        if not args.run:
            return

    base, ext = os.path.splitext(args.csv_path)
    out_path = f"{base}-verified{ext or '.csv'}"
    if os.path.exists(out_path):
        sys.exit(f"{out_path} already exists. Move or rename it, I will not overwrite.")

    counts, seen = {}, {}
    checked = 0
    stopped = None
    failures_in_a_row = 0
    max_failures_in_a_row = 3
    today = time.strftime("%Y-%m-%d")
    todo_ids = {id(r) for r in todo}
    timeout = 90 if args.mode == "power" else 30
    for r in rows:
        if id(r) not in todo_ids:
            continue
        email = r[args.email_col].strip()
        try:
            data = api_get("verify", {"email": email, "key": key, "mode": args.mode}, timeout)
            raw = str(data.get("status", "")).lower()
            seen[raw] = seen.get(raw, 0) + 1
            r["email_status"] = STATUS_MAP.get(raw, "risky")
            r["verified_on"] = today
            r["verifier_detail"] = f"reoon_{args.mode}:{raw}"
            failures_in_a_row = 0
        except ReoonError as e:
            r["email_status"] = "unverified"
            r["verifier_detail"] = e.detail
            failures_in_a_row += 1
            if e.fatal:
                stopped = e.message
            elif failures_in_a_row >= max_failures_in_a_row:
                stopped = f"{max_failures_in_a_row} failed calls in a row, last one: {e.message}"
        counts[r["email_status"]] = counts.get(r["email_status"], 0) + 1
        checked += 1
        if stopped:
            break
        time.sleep(0.2)

    out_fields = list(fields)
    for extra in ("email_status", "verified_on", "verifier_detail"):
        if extra not in out_fields:
            out_fields.append(extra)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=out_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print("Reoon statuses seen:", ", ".join(f"{k or '(blank)'}={v}" for k, v in sorted(seen.items())) or "none")
    print(f"Checked {checked} rows. Results: {counts}")
    print(f"Wrote {out_path}")
    if stopped:
        left = len(todo) - checked
        print(f"STOPPED EARLY: {stopped}")
        print(f"{left} rows were not checked and stay unverified. Fix the problem, then run the script on "
              f"{out_path} to verify only what is left (rows already checked are skipped).")
        sys.exit(2)
    print("Send list = rows with email_status 'verified' only. Keep catch-all and risky out of the first send.")


if __name__ == "__main__":
    main()
