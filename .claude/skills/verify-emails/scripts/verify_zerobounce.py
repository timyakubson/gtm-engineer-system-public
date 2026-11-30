#!/usr/bin/env python3
"""Verify emails in a CSV with ZeroBounce, using YOUR OWN API key from .env.

Safe by default: with no flags it makes NO network calls and spends NO credits.
It only counts rows and prints the estimated cost.

  python3 -I verify_zerobounce.py contacts.csv                  # dry run, no calls
  python3 -I verify_zerobounce.py contacts.csv --credits        # check your credit balance (free call)
  python3 -I verify_zerobounce.py contacts.csv --run --limit 10 # verify the first 10 rows, spends ~10 credits
  python3 -I verify_zerobounce.py contacts.csv --run            # verify everything, spends ~1 credit per row

Writes a NEW file next to the input (<name>-verified.csv). Never overwrites the input.
Never prints the API key. Check ZeroBounce's current API docs if a call fails, endpoints can change.

Free testing: ZeroBounce sandbox addresses such as valid@example.com, invalid@example.com or
catch_all@example.com return fixed results and use NO credits (your real key is still needed):
https://www.zerobounce.net/docs/email-validation-api-quickstart/v2-sandbox-mode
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

BASE = "https://api.zerobounce.net/v2"

# ZeroBounce status -> our email_status
STATUS_MAP = {
    "valid": "verified",
    "catch-all": "catch-all",
    "unknown": "risky",
    "invalid": "invalid",
    "spamtrap": "invalid",
    "abuse": "invalid",
    "do_not_mail": "invalid",
}


def load_env_key(env_path):
    """Read ZEROBOUNCE_API_KEY from .env without printing it."""
    if os.environ.get("ZEROBOUNCE_API_KEY"):
        return os.environ["ZEROBOUNCE_API_KEY"].strip()
    if os.path.exists(env_path):
        with open(env_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("ZEROBOUNCE_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


class ZeroBounceError(Exception):
    """A failed call. fatal=True means every following call will fail too (bad key, no credits, SSL),
    so the run must stop instead of going through the whole list."""

    def __init__(self, detail, message, fatal):
        super().__init__(message)
        self.detail, self.message, self.fatal = detail, message, fatal


SSL_HELP = ("Python cannot check HTTPS certificates on this machine (CERTIFICATE_VERIFY_FAILED). "
            "On a Mac with Python from python.org, run 'Install Certificates.command' in your "
            "/Applications/Python 3.x folder, then try again.")


def api_get(path, params):
    """Call ZeroBounce and return the JSON. Raises ZeroBounceError on any failure.
    Checked against the live API: a wrong or missing key gets HTTP 403 with a plain text body from
    their firewall ("error code: 1020"), not JSON. Their docs also describe HTTP 200 with
    {"error": "..."} (for example no credits left), handled the same way."""
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "gtm-engineer-system"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            code, raw = resp.status, resp.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    except urllib.error.URLError as e:
        if "CERTIFICATE_VERIFY_FAILED" in str(e.reason):
            raise ZeroBounceError("ssl_error", SSL_HELP, fatal=True)
        raise ZeroBounceError("network_error", f"Network error: {e.reason}", fatal=False)
    except (TimeoutError, OSError) as e:
        raise ZeroBounceError("timeout" if isinstance(e, TimeoutError) else "network_error",
                              f"Network error: {type(e).__name__}", fatal=False)
    text = raw.decode("utf-8", errors="replace").strip()
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if code < 400 and isinstance(data, dict) and not data.get("error"):
        return data
    reason = str(data.get("error", "")).strip() if isinstance(data, dict) else text[:120]
    if code in (401, 403):
        reason = (reason + ". " if reason else "") + "Usually a wrong or missing ZEROBOUNCE_API_KEY, check .env"
    # A 200 with "error" is never a real verdict on the email: bad key or no credits, stop the run.
    fatal = code in (401, 402, 403, 429) or code < 400 or "credit" in reason.lower()
    detail = (f"zerobounce_error:http_{code}" + (f":{reason}" if reason else "")).replace(",", ";")
    raise ZeroBounceError(detail, f"ZeroBounce error (HTTP {code}): {reason or 'no reason given'}", fatal)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_path")
    ap.add_argument("--email-col", default="email")
    ap.add_argument("--env", default=".env")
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
    print(f"Rows needing verification: {len(todo)} (about {len(todo)} credits, 1 per email, check your plan)")

    if not (args.run or args.credits):
        print("Dry run only. No calls made, no credits spent. Add --credits to check balance or --run to verify.")
        return

    key = load_env_key(args.env)
    if not key:
        sys.exit("ZEROBOUNCE_API_KEY not found in .env or the environment. Add it to .env yourself, never in the chat.")

    if args.credits:
        try:
            data = api_get("getcredits", {"api_key": key})
        except ZeroBounceError as e:
            sys.exit(f"Could not read credits. {e.message}")
        if str(data.get("Credits")) == "-1":
            sys.exit("Could not read credits. ZeroBounce says the API key is invalid (Credits -1), check .env")
        print(f"Credits available: {data.get('Credits')}")
        if not args.run:
            return

    # Check the output path BEFORE spending credits, so results are never thrown away at the end.
    base, ext = os.path.splitext(args.csv_path)
    out_path = f"{base}-verified{ext or '.csv'}"
    if os.path.exists(out_path):
        sys.exit(f"{out_path} already exists. Move or rename it, I will not overwrite.")

    out_rows = rows
    counts = {}
    checked = 0
    stopped = None
    failures_in_a_row = 0
    max_failures_in_a_row = 3
    today = time.strftime("%Y-%m-%d")
    todo_ids = {id(r) for r in todo}
    for r in rows:
        if id(r) not in todo_ids:
            continue
        email = r[args.email_col].strip()
        try:
            data = api_get("validate", {"api_key": key, "email": email, "ip_address": ""})
            status = STATUS_MAP.get(str(data.get("status", "")).lower(), "risky")
            r["email_status"] = status
            r["verified_on"] = today
            r["verifier_detail"] = str(data.get("sub_status", ""))
            failures_in_a_row = 0
        except ZeroBounceError as e:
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
        time.sleep(0.1)

    out_fields = list(fields)
    for extra in ("email_status", "verified_on", "verifier_detail"):
        if extra not in out_fields:
            out_fields.append(extra)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=out_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(out_rows)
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
