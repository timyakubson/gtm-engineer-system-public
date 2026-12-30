#!/usr/bin/env python3
"""Turn STACK.md into a single self-contained HTML infographic. Stdlib only, no network, no deps.

  python3 -I render_stack.py                       # reads ./STACK.md, writes ./stack-infographic.html
  python3 -I render_stack.py path/to/STACK.md
  python3 -I render_stack.py STACK.md -o out.html

Groups the student's tools into the 11 categories every GTM engineer eventually needs (see
SKILL.md), marks each one connected or "not yet", and flags the 6 mission-critical categories
separately from the 5 that Clay itself can usually find or replace.

This never calls a network and never reads anything but the one markdown file you point it at.
If a category is not in STACK.md, it renders as "not yet", never a guess.
"""
import argparse
import html
import os
import re
import sys

MISSION_CRITICAL = {
    "claude": "Claude / Claude Code",
    "crm": "CRM",
    "email_automation": "Email automation (sequencer)",
    "domains_mailboxes": "Domains + mailboxes",
    "linkedin_automation": "LinkedIn automation",
    "email_finder": "Email finder",
}

MAILBOX_CALCULATOR_URL = "https://www.unlockgtme.com/free-cold-email-tools/mailbox-calculator"

OTHER = {
    "email_verifier": "Email verifier",
    "catchall_verifier": "Catch-all verifier",
    "clay": "Clay",
    "clay_paid": "Paid Clay subscription",
    "other": "Something else",
}

# STACK.md "Category" column text -> our category key. Matched case-insensitively,
# first match wins. Add rows here if a student's STACK.md uses other wording.
CATEGORY_ALIASES = {
    "crm": "crm",
    "sequencer": "email_automation",
    "domains and mailboxes": "domains_mailboxes",
    "linkedin tool": "linkedin_automation",
    "heyreach": "linkedin_automation",
    "contact data": "email_finder",
    "company and people data": "email_finder",
    "email verification": "email_verifier",
    "catch-all verification": "catchall_verifier",
    "catch-all verifier": "catchall_verifier",
    "clay": "clay",
}


def parse_stack_md(text):
    """Return {category_key: {"tool": str, "status": str}} from the first markdown table
    found that has a 'Category' column. Ignores every other table (the cohort tools table,
    any notes table) on purpose, since setup-stack's template always writes the by-category
    table with that header."""
    rows = {}
    lines = text.splitlines()
    header_idx = None
    col_names = []
    for i, line in enumerate(lines):
        if "|" not in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        lowered = [c.lower() for c in cells]
        if "category" in lowered and header_idx is None:
            header_idx = i
            col_names = lowered
            continue
        if header_idx is not None and i == header_idx + 1:
            # separator row (---|---|---), skip it
            continue
        if header_idx is not None and i > header_idx + 1:
            if not line.strip().startswith("|"):
                break  # table ended
            if len(cells) < 2:
                break
            row = dict(zip(col_names, cells))
            cat_raw = row.get("category", "").strip()
            if not cat_raw:
                continue
            key = CATEGORY_ALIASES.get(cat_raw.lower())
            if not key:
                continue
            tool = row.get("tool", "").strip()
            status = row.get("status (ready, waiting, key added)", row.get("status", "")).strip()
            rows[key] = {"tool": tool, "status": status}
    return rows


def is_connected(entry):
    if not entry:
        return False
    tool = entry.get("tool", "").lower()
    status = entry.get("status", "").lower()
    if not tool or tool in ("none yet", "none", "-", "n/a", "tbd"):
        return False
    if "waiting" in status:
        return False
    return True


def card_html(label, key, entry, critical):
    connected = is_connected(entry)
    tool = html.escape(entry.get("tool", "")) if entry else ""
    cls = "card connected" if connected else ("card missing critical" if critical else "card missing")
    badge = "Connected" if connected else ("Missing" if critical else "Not yet")
    sub = tool if connected else "not set up yet"
    return f"""
    <div class="{cls}">
      <div class="card-top">
        <span class="dot"></span>
        <span class="badge">{badge}</span>
      </div>
      <div class="card-label">{html.escape(label)}</div>
      <div class="card-sub">{html.escape(sub)}</div>
    </div>"""


def with_claude(rows):
    """Claude is always counted as connected: the student is running this skill inside it."""
    rows = dict(rows)
    rows.setdefault("claude", {"tool": "Claude Code", "status": "ready"})
    return rows


def build_html(rows, student_name=""):
    rows = with_claude(rows)

    mission_cards = "".join(
        card_html(label, key, rows.get(key), critical=True) for key, label in MISSION_CRITICAL.items()
    )
    other_cards = "".join(
        card_html(label, key, rows.get(key), critical=False) for key, label in OTHER.items()
    )

    missing_critical = [label for key, label in MISSION_CRITICAL.items() if not is_connected(rows.get(key))]
    missing_other = [label for key, label in OTHER.items() if not is_connected(rows.get(key))]

    if missing_critical:
        gap_line = (
            "Still missing, mission-critical: " + ", ".join(html.escape(x) for x in missing_critical) + "."
        )
        if not is_connected(rows.get("domains_mailboxes")):
            gap_line += (
                ' Start with domains + mailboxes: use the free '
                f'<a href="{MAILBOX_CALCULATOR_URL}">sending volume calculator</a> to work out how many '
                "you actually need before buying any."
            )
    else:
        gap_line = "All 6 mission-critical tools are connected."

    if missing_other:
        extra_line = (
            "Not set up yet (not a blocker, Clay can usually find or replace these): "
            + ", ".join(html.escape(x) for x in missing_other) + "."
        )
    else:
        extra_line = "Everything else is set up too."

    title = f"{html.escape(student_name)}'s GTM tech stack" if student_name else "My GTM tech stack"

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>GTM tech stack</title>
<style>
  :root {{ color-scheme: light; }}
  body {{ margin:0; padding:40px 24px; background:#fdfcfc; color:#2f3033;
         font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }}
  .wrap {{ max-width:960px; margin:0 auto; }}
  h1 {{ font-size:28px; margin:0 0 4px; }}
  .eyebrow {{ color:#1a73e8; font-weight:600; letter-spacing:.02em; text-transform:uppercase; font-size:12px; margin-bottom:8px; }}
  .section-label {{ margin:36px 0 14px; font-size:13px; font-weight:700; text-transform:uppercase; letter-spacing:.04em; color:#555; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:14px; }}
  @media (max-width:800px) {{ .grid {{ grid-template-columns:repeat(2,1fr); }} }}
  .card {{ border-radius:14px; padding:16px; border:2px solid #e3e1dc; background:#fff; }}
  .card.connected {{ border-color:#b7e3c5; background:#f3fbf5; }}
  .card.missing.critical {{ border-color:#f3b9a6; background:#fff4f0; }}
  .card.missing {{ border-style:dashed; }}
  .card-top {{ display:flex; align-items:center; gap:6px; margin-bottom:10px; }}
  .dot {{ width:8px; height:8px; border-radius:50%; background:#b7e3c5; }}
  .connected .dot {{ background:#2fa05c; }}
  .missing.critical .dot {{ background:#e0572f; }}
  .missing .dot {{ background:#c7c3ba; }}
  .badge {{ font-size:11px; text-transform:uppercase; letter-spacing:.03em; color:#777; }}
  .connected .badge {{ color:#1f7a42; font-weight:700; }}
  .missing.critical .badge {{ color:#c23f1a; font-weight:700; }}
  .card-label {{ font-weight:700; font-size:14px; margin-bottom:4px; }}
  .card-sub {{ font-size:12.5px; color:#666; }}
  .summary {{ margin-top:32px; padding:16px 18px; border-radius:12px; background:#f7f5f0; font-size:14px; line-height:1.6; }}
  .summary b {{ color:#c23f1a; }}
  .summary a {{ color:#1a73e8; }}
  footer {{ margin-top:36px; font-size:12.5px; color:#888; }}
  footer a {{ color:#1a73e8; }}
</style>
</head>
<body>
  <div class="wrap">
    <div class="eyebrow">Unlock GTME | GTM Engineer Cohort</div>
    <h1>{title}</h1>

    <div class="section-label">Mission-critical (need all 6 before a real campaign)</div>
    <div class="grid">{mission_cards}</div>

    <div class="section-label">Everything else (Clay can usually find or replace these)</div>
    <div class="grid">{other_cards}</div>

    <div class="summary">
      <div><b>{gap_line}</b></div>
      <div>{extra_line}</div>
    </div>

    <footer>
      Connect what is missing at <a href="https://cohort.unlockgtme.com/tools">cohort.unlockgtme.com/tools</a>,
      and check your own MCP connector list for anything you already have access to but never wired in.
      Generated by the <code>stack-infographic</code> skill from <code>STACK.md</code>.
    </footer>
  </div>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stack_md", nargs="?", default="STACK.md", help="path to STACK.md (default: ./STACK.md)")
    ap.add_argument("-o", "--out", default=None, help="output HTML path (default: next to STACK.md)")
    ap.add_argument("--name", default="", help="student's name, for the title (optional)")
    args = ap.parse_args()

    if not os.path.isfile(args.stack_md):
        print(f"Could not find {args.stack_md}. Run the setup-stack skill first to create it.", file=sys.stderr)
        sys.exit(1)

    with open(args.stack_md, "r", encoding="utf-8") as f:
        text = f.read()

    rows = parse_stack_md(text)
    out_path = args.out or os.path.join(os.path.dirname(os.path.abspath(args.stack_md)), "stack-infographic.html")
    doc = build_html(rows, student_name=args.name)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(doc)

    print(f"Wrote {out_path}")
    rows = with_claude(rows)
    missing_critical = [label for key, label in MISSION_CRITICAL.items() if not is_connected(rows.get(key))]
    if missing_critical:
        print("Missing, mission-critical: " + ", ".join(missing_critical))
        if not is_connected(rows.get("domains_mailboxes")):
            print(f"Domains + mailboxes missing: use the calculator at {MAILBOX_CALCULATOR_URL}")
    else:
        print("All 6 mission-critical categories are connected.")


if __name__ == "__main__":
    main()
