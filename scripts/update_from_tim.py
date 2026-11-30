#!/usr/bin/env python3
"""Bring Tim's latest system files into YOUR private repo, without touching your own work.

  python3 -I scripts/update_from_tim.py            # check only: a report, nothing changes
  python3 -I scripts/update_from_tim.py --apply    # also copy the SAFE updates in

How it decides (per file):
  up to date   your file is the same as Tim's latest version
  new          Tim added a file you don't have yet                  -> safe, copied with --apply
  safe update  your file is an OLD version of Tim's (you never edited it) -> safe, copied with --apply
  review       you edited the file AND Tim changed it               -> never touched, Claude merges it with you
  removed      Tim deleted a file you never edited                  -> listed only, you decide

It only looks at the shared system files (CLAUDE.md, .claude/, context/, playbooks/, scripts/, the template
and example clients...). It NEVER reads or changes your clients, BUCKET.md, STACK.md, .env, brain notes,
outputs/ or data/.

It downloads Tim's public repo into a temporary folder (needs git and internet), writes a report to
outputs/update-from-tim-report.md, and records what was synced in .unlock-sync.json. It never commits,
pushes or deletes anything.
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

UPSTREAM = "https://github.com/timyakubson/gtm-engineer-system-public.git"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Shared system files: everything Tim ships that is not yours.
SYSTEM_FILES = {"CLAUDE.md", "README.md", "PROMPT.txt", "LICENSE", "THIRD_PARTY_NOTICES.md", ".env.example",
                ".gitignore", "brain/README.md"}
SYSTEM_DIRS = (".claude/", ".githooks/", "scripts/", "context/", "playbooks/", "examples/", "clients/_template/",
               "clients/example-co/", "clients/example-ledger-co/", "clients/wrenfield-search/",
               "clients/brightkiln-systems/", "clients/marlowe-hale-advisory/")
# Never touched, even if they appear under a system folder.
NEVER = (".env", "data/", "outputs/", "BUCKET.md", "STACK.md", ".unlock-sync.json")


def is_system(path):
    if any(path == n or path.startswith(n) for n in NEVER):
        return False
    if "/.obsidian/" in path or path.startswith(".obsidian/") or "/transcripts/" in path:
        return False
    return path in SYSTEM_FILES or path.startswith(SYSTEM_DIRS)


def norm_hash(data):
    """Hash with Windows line endings ignored, so a CRLF checkout still counts as unedited."""
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def git(args, cwd, binary=False):
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode(errors="replace").strip() or "git failed")
    return r.stdout if binary else r.stdout.decode()


def upstream_history(repo):
    """path -> set of content hashes of every version Tim ever shipped; plus HEAD path -> (blob, hash)."""
    blob_hash = {}

    def hashes_for(blobs):
        todo = [b for b in blobs if b not in blob_hash]
        if not todo:
            return
        p = subprocess.Popen(["git", "cat-file", "--batch"], cwd=repo, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        out, _ = p.communicate(("\n".join(todo) + "\n").encode())
        i = 0
        for b in todo:
            nl = out.index(b"\n", i)
            size = int(out[i:nl].split()[2])
            blob_hash[b] = norm_hash(out[nl + 1:nl + 1 + size])
            i = nl + 1 + size + 1

    history = {}
    for commit in git(["rev-list", "HEAD"], repo).split():
        entries = []
        for line in git(["ls-tree", "-r", commit], repo).splitlines():
            meta, path = line.split("\t", 1)
            _, kind, blob = meta.split()
            if kind == "blob" and is_system(path):
                entries.append((path, blob))
        hashes_for([b for _, b in entries])
        for path, blob in entries:
            history.setdefault(path, set()).add(blob_hash[blob])

    head = {}
    for line in git(["ls-tree", "-r", "HEAD"], repo).splitlines():
        meta, path = line.split("\t", 1)
        _, kind, blob = meta.split()
        if kind == "blob" and is_system(path):
            head[path] = blob_hash[blob]
    return history, head


def local_hash(path):
    full = os.path.join(ROOT, path)
    if not os.path.isfile(full):
        return None
    with open(full, "rb") as f:
        return norm_hash(f.read())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="copy the new files and safe updates into this repo")
    ap.add_argument("--upstream", default=UPSTREAM, help=argparse.SUPPRESS)
    a = ap.parse_args()

    if shutil.which("git") is None:
        sys.exit("git is not installed. Install git, then run this again.")

    tmp = tempfile.mkdtemp(prefix="tim-upstream-")
    try:
        try:
            git(["clone", "--quiet", a.upstream, tmp], cwd=ROOT)
        except RuntimeError as e:
            sys.exit(f"Could not download Tim's repo ({e}). Check your internet and try again.")
        sha = git(["rev-parse", "HEAD"], tmp).strip()
        date = git(["log", "-1", "--format=%cs", "HEAD"], tmp).strip()
        history, head = upstream_history(tmp)

        report = {"up_to_date": [], "new": [], "safe": [], "review": [], "removed": []}
        for path, latest in sorted(head.items()):
            mine = local_hash(path)
            if mine is None:
                report["new"].append(path)
            elif mine == latest:
                report["up_to_date"].append(path)
            elif mine in history.get(path, set()):
                report["safe"].append(path)
            else:
                report["review"].append(path)
        for path in sorted(set(history) - set(head)):
            mine = local_hash(path)
            if mine is not None and mine in history[path]:
                report["removed"].append(path)

        applied = []
        if a.apply:
            for path in report["new"] + report["safe"]:
                src, dst = os.path.join(tmp, path), os.path.join(ROOT, path)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(src, dst)
                if os.access(src, os.X_OK):
                    os.chmod(dst, os.stat(dst).st_mode | 0o111)
                applied.append(path)
            with open(os.path.join(ROOT, ".unlock-sync.json"), "w") as f:
                json.dump({"upstream": a.upstream.replace(".git", ""), "commit": sha, "commit_date": date,
                           "synced_at": datetime.date.today().isoformat(), "applied": applied,
                           "needs_review": report["review"]}, f, indent=2)
                f.write("\n")

        # Keep a copy of Tim's version of every review file so Claude can merge without downloading again.
        review_dir = os.path.join(ROOT, "outputs", "update-from-tim", "tims-version")
        shutil.rmtree(review_dir, ignore_errors=True)
        for path in report["review"]:
            dst = os.path.join(review_dir, path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(os.path.join(tmp, path), dst)

        lines = [f"# Update from Tim: {datetime.date.today().isoformat()}", "",
                 f"Tim's repo at commit `{sha[:7]}` ({date}).", "",
                 f"- Up to date: {len(report['up_to_date'])} files",
                 f"- New from Tim: {len(report['new'])}",
                 f"- Safe updates (you never edited them): {len(report['safe'])}",
                 f"- Need review (you edited them, Tim changed them too): {len(report['review'])}",
                 f"- Removed by Tim (you never edited them): {len(report['removed'])}", ""]
        for key, title in (("new", "New from Tim"), ("safe", "Safe updates"), ("review", "Need review"),
                           ("removed", "Removed by Tim")):
            if report[key]:
                lines.append(f"## {title}")
                lines += [f"- `{p}`" for p in report[key]]
                lines.append("")
        if report["review"]:
            lines += ["Tim's version of each review file is in `outputs/update-from-tim/tims-version/`.", ""]
        lines.append("Applied: the new files and safe updates were copied in." if a.apply
                     else "Nothing was changed. Run with --apply to copy the new files and safe updates in.")
        os.makedirs(os.path.join(ROOT, "outputs"), exist_ok=True)
        with open(os.path.join(ROOT, "outputs", "update-from-tim-report.md"), "w") as f:
            f.write("\n".join(lines) + "\n")
        print("\n".join(lines))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
