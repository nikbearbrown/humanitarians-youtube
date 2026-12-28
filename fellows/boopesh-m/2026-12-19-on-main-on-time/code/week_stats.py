#!/usr/bin/env python3
"""week_stats.py -- "On Main, On Time" (Boopesh M., week 10 progress, week covered 13-19 Dec 2026,
built 18-19 Dec 2026).

The week is not over when this runs, so every count is "so far": from Sun 13 Dec 2026 00:00 to
AS_OF (Fri 18 Dec 2026 21:23 New York time), the moment main was fetched for this build.

Inputs (all saved in this folder; the script itself makes no network call):
  * the local humanitarians-youtube clone (read-only: git rev-parse / cat-file / ls-tree /
    merge-base / show / log -1 only), pinned at REF;
  * main_activity.json  -- GitHub's record of every update to main (pushes and PR merges, with the
    commit main pointed to after each), saved from `gh api repos/.../activity?ref=refs/heads/main`;
  * github_prs.json     -- GitHub's record of pull requests merged into main in the window,
    saved from `gh api repos/.../pulls?state=closed&base=main`;
  * pr605.json, pr650.json -- the two pull requests of Boopesh's this script reports on.

Why GitHub's activity record and not main's first-parent line: on 16 Dec a local
"Merge branch 'main'" commit (824cd3c0 / 974f0f94) rewired main's first-parent line, so walking
it skips 7-16 Dec. The activity record says exactly which commit main pointed to at any moment.

Definitions:
  * Window: Sun 13 Dec 2026 00:00:00 America/New_York to AS_OF.
  * Snapshot at T: the commit main pointed to after the last activity row with timestamp <= T.
  * Merged PR: a pull request with base main whose merged_at is inside the window (GitHub's
    record). Squash merge: its merge_commit_sha has one parent (two parents = merge commit).
    Cross-check: pr_merge rows in the activity record (a push can carry several PRs at once).
  * New folder: fellows/<fellow>/<folder>/ present at the end snapshot, absent at the start.
    New work folder: a new folder whose name carries a date (YYYY-MM-DD, YYYY_MM_DD, MM-DD-YYYY
    or MMDDYYYY). Weekly-report folder (by name): a new folder with a word starting with "week"
    or "report" in its name and no word "hours" (a name rule, not a reading).
  * slides.html: a file named exactly slides.html (any case) under fellows/, present at the
    end snapshot and absent at the start.

Usage: python3 week_stats.py [--repo PATH]
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parents[3]                       # .../humanitarians-youtube
REF = "ef1e7c9117dee84c165fe9b9fa743d76640300d6"      # origin/main fetched 2026-12-19 02:23 UTC (PR #650)
WEEK0, WEEK1 = date(2026, 12, 13), date(2026, 12, 19)
AS_OF = datetime(2026, 12, 18, 21, 23, 0, tzinfo=NY)
ME = "fellows/boopesh-m"
REPORT_9 = ME + "/2026-12-12-weekly-report"
REPORT_10 = ME + "/2026-12-19-weekly-report"

DATED = re.compile(r"(20\d\d)[-_](\d\d)[-_](\d\d)|(\d\d)-(\d\d)-(20\d\d)|(0[1-9]|1[0-2])(\d\d)(20\d\d)")
LOG = []


def log(msg=""):
    LOG.append(msg)
    print(msg)


def git(repo, *args):
    out = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
    return out.stdout.decode("utf-8", "surrogateescape")


def utc(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def nyt(dt):
    return dt.astimezone(NY).strftime("%a %Y-%m-%d %H:%M %Z")


def name_date(name):
    m = DATED.search(name)
    if not m:
        return None
    g = m.groups()
    try:
        if g[0]:
            return date(int(g[0]), int(g[1]), int(g[2]))
        if g[3]:
            return date(int(g[5]), int(g[3]), int(g[4]))
        return date(int(g[8]), int(g[6]), int(g[7]))
    except ValueError:
        return None


def words(name):
    return [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w]


def is_weekly_report(name):
    w = words(name)
    return any(x.startswith(("week", "report")) for x in w) and "hours" not in w


def is_slides(path):
    return path.rsplit("/", 1)[-1].lower() == "slides.html"


def tree(repo, sha):
    raw = git(repo, "ls-tree", "-r", "-z", "--name-only", sha, "--", "fellows/")
    return {p for p in raw.split("\0") if p}


def folders(files):
    return {"/".join(p.split("/")[:3]) for p in files if p.count("/") >= 3}


def is_ancestor(repo, a, b):
    return subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", a, b]).returncode == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    a = ap.parse_args()
    repo = a.repo
    ref = git(repo, "rev-parse", REF).strip()
    t0 = datetime(WEEK0.year, WEEK0.month, WEEK0.day, tzinfo=NY)
    log(f"ref {ref} (origin/main as fetched 2026-12-19 02:23 UTC)")
    log(f"window {t0.isoformat()} .. as of {AS_OF.isoformat()} (the week ends Sat 19 Dec 23:59:59)")

    # ── main's history, from GitHub's activity record ─────────────────────────
    act = sorted(json.loads((HERE / "main_activity.json").read_text())["rows"], key=lambda r: r["timestamp"])
    pre = [r for r in act if utc(r["timestamp"]) < t0]
    win = [r for r in act if t0 <= utc(r["timestamp"]) <= AS_OF]
    assert pre, "activity record must reach back before the window"
    start, end = pre[-1]["after"], win[-1]["after"]
    assert end == ref, ("the last update to main in the window is not REF", end)
    for r in act:
        git(repo, "cat-file", "-e", r["after"] + "^{commit}")
    kinds = {}
    for r in win:
        kinds[r["activity_type"]] = kinds.get(r["activity_type"], 0) + 1
    log(f"updates to main in the window: {len(win)} {dict(sorted(kinds.items()))}")
    log(f"snapshots: start {start[:8]} (main after {nyt(utc(pre[-1]['timestamp']))}), "
        f"end {end[:8]} (main after {nyt(utc(win[-1]['timestamp']))})")

    # ── merged PRs (GitHub's record) ──────────────────────────────────────────
    prs = json.loads((HERE / "github_prs.json").read_text())["prs"]
    prs = [p for p in prs if t0 <= utc(p["merged_at"]) <= AS_OF]
    squash, merge_c, by_day = [], [], {}
    for p in sorted(prs, key=lambda p: (p["merged_at"], p["number"])):
        parents = git(repo, "log", "-1", "--format=%P", p["merge_commit_sha"]).split()
        k = "squash/rebase" if len(parents) == 1 else "merge commit"
        (squash if len(parents) == 1 else merge_c).append(p["number"])
        on_main = is_ancestor(repo, p["merge_commit_sha"], ref)
        d = utc(p["merged_at"]).astimezone(NY).strftime("%a %m-%d")
        by_day[d] = by_day.get(d, 0) + 1
        log(f"  PR #{p['number']:<4} {nyt(utc(p['merged_at']))}  {p['merge_commit_sha'][:8]}  {k:<13} "
            f"on main: {on_main}")
        assert on_main, p["number"]
    log(f"merged PRs: {len(prs)} (merge commits {len(merge_c)}, squash/rebase {len(squash)} {sorted(squash)}); "
        f"pr_merge rows in the activity record: {kinds.get('pr_merge', 0)}")
    log(f"merged PRs by day (New York): {dict(sorted(by_day.items(), key=lambda kv: kv[0][4:]))}")

    # ── folders and slides ────────────────────────────────────────────────────
    F0, F1 = tree(repo, start), tree(repo, end)
    new_dirs = sorted(folders(F1) - folders(F0))
    removed = sorted(folders(F0) - folders(F1))
    work = []
    for d in new_dirs:
        nd = name_date(d.split("/")[2])
        if nd:
            when = "in week" if WEEK0 <= nd <= WEEK1 else ("before week" if nd < WEEK0 else "after week")
            work.append({"folder": d, "fellow": d.split("/")[1], "date": nd.isoformat(), "when": when})
    undated = [d for d in new_dirs if not name_date(d.split("/")[2])]
    by_when = {k: sum(1 for w in work if w["when"] == k) for k in ("in week", "before week", "after week")}
    fellows_work = sorted({w["fellow"] for w in work})
    log(f"new folders: {len(new_dirs)}; dated work folders: {len(work)} from {len(fellows_work)} fellows; "
        f"undated: {len(undated)}; removed: {len(removed)}")
    log(f"work folders by the date in their name: {by_when}")
    for d in undated:
        log(f"  undated (not a work folder): {d}")
    weekly = [d for d in new_dirs if is_weekly_report(d.split("/")[2])]
    weekly_fellows = sorted({d.split("/")[1] for d in weekly})
    log(f"weekly-report folders (by name): {len(weekly)} from {len(weekly_fellows)} fellows")
    for d in weekly:
        log(f"  {d}")
    sl0 = {p for p in F0 if is_slides(p)}
    sl_new = sorted(p for p in F1 if is_slides(p) and p not in sl0)
    slide_fellows = sorted({p.split("/")[1] for p in sl_new})
    log(f"slides.html on main: {len(sl0)} at the start, {len(sl_new)} new in the window, "
        f"from {len(slide_fellows)} fellows")
    for p in sl_new:
        log(f"  {p}")

    # ── Boopesh's own record ──────────────────────────────────────────────────
    me = {}
    for n in (605, 650):
        p = json.loads((HERE / f"pr{n}.json").read_text())
        assert p["base"] == "main" and p["merged_at"], n
        assert is_ancestor(repo, p["merge_commit_sha"], ref), n
        o, m = utc(p["created_at"]), utc(p["merged_at"])
        me[str(n)] = {"title": p["title"], "head": p["head"], "opened_ny": nyt(o), "merged_ny": nyt(m),
                      "merged_utc": m.strftime("%Y-%m-%d %H:%M:%S UTC"), "days_open": round((m - o).total_seconds() / 86400, 2),
                      "merge_commit": p["merge_commit_sha"], "commits": p["commits"],
                      "changed_files": p["changed_files"], "merged_in_window": t0 <= m <= AS_OF}
        log(f"my PR #{n}: opened {nyt(o)}, merged {nyt(m)} ({me[str(n)]['days_open']} days open), "
            f"{p['commits']} commits, {p['changed_files']} files; merge commit {p['merge_commit_sha'][:8]} on main")
    rep9 = git(repo, "show", f"{ref}:{REPORT_9}/README.md")
    fr9 = git(repo, "show", f"{ref}:{REPORT_9}/FRICTIONAL.md")
    rep10 = git(repo, "show", f"{ref}:{REPORT_10}/README.md")
    me["report_6_12_title"] = rep9.split("\n", 1)[0]
    me["report_6_12_marked_backfill"] = "(backfill)" in me["report_6_12_title"]
    me["check_reads_main_quote"] = "it was not on main, where the weekly check reads"
    me["check_reads_main_in_record"] = me["check_reads_main_quote"] in " ".join(fr9.split())
    me["report_13_19_title"] = rep10.split("\n", 1)[0]
    me["report_13_19_on_main"] = True
    me["report_13_19_written_line"] = next(l for l in rep10.splitlines() if l.startswith("**Written:**")).strip()
    assert me["report_6_12_marked_backfill"] and me["check_reads_main_in_record"]
    log(f"6-12 Dec report on main, title: {me['report_6_12_title']}")
    log(f"6-12 Dec FRICTIONAL on main says: '{me['check_reads_main_quote']}': {me['check_reads_main_in_record']}")
    log(f"13-19 Dec report on main (via #650), title: {me['report_13_19_title']}")
    mine_new = [w["folder"] for w in work if w["fellow"] == "boopesh-m"]
    log(f"my new dated folders on main in the window: {mine_new}")

    results = {
        "generated_by": "code/week_stats.py",
        "ref": ref, "timezone": "America/New_York",
        "window_start": t0.isoformat(), "as_of": AS_OF.isoformat(), "as_of_label": "Fri 18 Dec 2026, 9:23 pm New York time",
        "snapshots": {"start": start, "end": end},
        "main_updates_in_window": len(win), "main_updates_by_kind": dict(sorted(kinds.items())),
        "merged_prs": len(prs), "merge_commit_prs": len(merge_c), "squash_merges": len(squash),
        "squash_pr_numbers": sorted(squash), "pr_numbers": sorted(p["number"] for p in prs),
        "prs_by_day": dict(sorted(by_day.items(), key=lambda kv: kv[0][4:])),
        "new_folders": len(new_dirs), "removed_folders": len(removed), "undated_folders": undated,
        "new_work_folders": len(work), "work_by_date": by_when, "fellows_with_work": len(fellows_work),
        "work_folders": work,
        "weekly_report_folders": len(weekly), "weekly_report_fellows": len(weekly_fellows),
        "weekly_report_list": weekly,
        "slides_at_start": len(sl0), "slides_new": len(sl_new), "slides_new_fellows": len(slide_fellows),
        "slides_list": sl_new,
        "me": me, "my_new_work_folders": mine_new,
    }
    blob = json.dumps(results, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
