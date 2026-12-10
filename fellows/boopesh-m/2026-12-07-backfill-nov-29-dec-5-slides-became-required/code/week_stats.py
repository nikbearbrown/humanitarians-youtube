#!/usr/bin/env python3
"""week_stats.py -- "The Week Slides Became Required" (Boopesh M.; backfill for the week of
29 Nov - 5 Dec 2026, made on 7 Dec 2026).

Reads the humanitarians-youtube git history (commit metadata and trees only, never file
contents) and writes results.json + run.log next to this script. Read-only: it runs
`git log`, `git ls-tree` and `git rev-parse` and nothing else.

Definitions:
  * Week window: Sun 29 Nov 2026 00:00:00 to Sat 5 Dec 2026 23:59:59, America/New_York
    (zoneinfo, DST-aware). The slide rule starts Tue 1 Dec 2026 00:00:00 New York time.
  * Snapshot at time T: the newest commit on main's FIRST-PARENT line with committer
    time <= T (what main looked like at T).
  * Merged PR: a first-parent commit in the window that is
      - a "Merge pull request #N" merge commit, or
      - a commit whose subject ends with "(#N)": a squash merge (one parent) or a PR
        merged with a custom title (two parents).
    De-duplicated by N. Other merges on the first-parent line are listed, not counted.
  * New folder: a directory fellows/<fellow>/<folder>/ present in the end-of-week snapshot
    and absent from the start-of-week snapshot.
  * New work folder: a new folder whose name carries a date (YYYY-MM-DD, MM-DD-YYYY or
    MMDDYYYY), the fellows README rule "one dated folder per piece of work" (same rule as
    the 22 Nov progress video). Its date is read from the name.
  * Weekly-report folder (by name): a new folder whose name has a word starting with
    "week" (week, weekly, week1 ...) or "report", and no word "hours" (hours logs are not
    reports). Dated or undated. This is a name rule: it can include a folder that only
    mentions a week. Every match is listed in run.log.
  * slides.html: a file whose name is exactly slides.html (any case), anywhere under
    fellows/. "After the rule" = present at the end-of-week snapshot and absent from the
    snapshot at 1 Dec 00:00 New York time.

Usage: python3 week_stats.py [--repo PATH] [--ref SHA]
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parents[3]          # .../humanitarians-youtube
DEFAULT_REF = "489092519e3ffc58123456d7a62a28800aee2ecc"   # origin/main fetched 2026-12-07 (PR #543)

WEEK = (date(2026, 11, 29), date(2026, 12, 5))
RULE_START = date(2026, 12, 1)
RULE_FILE = "fellows/README.md"
RULE_TEXT = "Starting December 1, 2026"

DATED = re.compile(r"(20\d\d)-(\d\d)-(\d\d)|(\d\d)-(\d\d)-(20\d\d)|(0[1-9]|1[0-2])(\d\d)(20\d\d)")

LOG = []


def log(msg=""):
    LOG.append(msg)
    print(msg)


def git(repo, *args):
    out = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
    return out.stdout.decode("utf-8", "surrogateescape")


def ny(d, end=False):
    t = datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=NY) if end else \
        datetime(d.year, d.month, d.day, 0, 0, 0, tzinfo=NY)
    return int(t.timestamp()), t.isoformat()


def nytime(ct):
    return datetime.fromtimestamp(ct, NY).strftime("%a %Y-%m-%d %H:%M %Z")


def first_parent(repo, ref):
    rows = []
    raw = git(repo, "log", "--first-parent", "--format=%H%x1f%ct%x1f%P%x1f%s%x1e", ref)
    for rec in raw.split("\x1e"):
        rec = rec.strip("\n")
        if rec:
            h, ct, parents, subj = rec.split("\x1f", 3)
            rows.append({"sha": h, "ct": int(ct), "parents": parents.split(), "subject": subj})
    return rows  # newest first


def snapshot(fp, t):
    for r in fp:
        if r["ct"] <= t:
            return r
    raise SystemExit(f"history too shallow: no first-parent commit before {t}; "
                     "run git fetch --depth=400 origin main")


def tree(repo, sha):
    raw = git(repo, "ls-tree", "-r", "-z", "--name-only", sha, "--", "fellows/")
    return {p for p in raw.split("\0") if p}


def folders(files):
    return {"/".join(p.split("/")[:3]) for p in files if p.count("/") >= 3}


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    ap.add_argument("--ref", default=DEFAULT_REF)
    a = ap.parse_args()
    ref = git(a.repo, "rev-parse", a.ref).strip()
    log(f"ref {ref} (main as fetched for this backfill on 2026-12-07)")
    fp = first_parent(a.repo, ref)
    nonmono = sum(1 for x, y in zip(fp, fp[1:]) if x["ct"] < y["ct"])
    log(f"first-parent commits: {len(fp)}; oldest {nytime(fp[-1]['ct'])}; "
        f"non-monotonic committer times: {nonmono}")

    t0, iso0 = ny(WEEK[0])
    t1, iso1 = ny(WEEK[1], end=True)
    tr, isor = ny(RULE_START)
    log(f"week window {iso0} .. {iso1}; slide rule from {isor}")
    if fp[-1]["ct"] >= t0:
        raise SystemExit("history too shallow for the window")

    # ── the rule itself: the commit on main that added it ─────────────────────
    raw = git(a.repo, "log", "--first-parent", "--format=%H%x1f%ct%x1f%s", f"-S{RULE_TEXT}",
              ref, "--", RULE_FILE).strip().splitlines()
    rule_rows = [r.split("\x1f") for r in raw]
    rh, rct, rsub = rule_rows[-1]                       # the oldest = where it was added
    log(f"rule added to {RULE_FILE} in {rh[:8]} at {nytime(int(rct))}: {rsub[:90]}")

    # ── merged PRs ────────────────────────────────────────────────────────────
    in_win = [r for r in fp if t0 <= r["ct"] <= t1]
    prs, kind, other_merges = {}, {}, []
    for r in in_win:
        m = re.match(r"Merge pull request #(\d+)\b", r["subject"])
        s = re.search(r"\(#(\d+)\)\s*$", r["subject"])
        if m and len(r["parents"]) >= 2:
            n, k = int(m.group(1)), "merge commit"
        elif s:
            n, k = int(s.group(1)), ("squash merge" if len(r["parents"]) == 1 else "merge, custom title")
        else:
            if len(r["parents"]) >= 2:
                other_merges.append(r)
            continue
        if n not in prs:
            prs[n], kind[n] = r, k
    log(f"first-parent commits in the window: {len(in_win)}")
    for n in sorted(prs):
        r = prs[n]
        log(f"  PR #{n:<4} {nytime(r['ct'])}  {r['sha'][:8]}  {kind[n]:<20} {r['subject'][:60]}")
    for r in other_merges:
        log(f"  other merge, not counted: {r['sha'][:8]}  {r['subject'][:70]}")
    kinds = {k: sum(1 for n in prs if kind[n] == k) for k in ("merge commit", "squash merge", "merge, custom title")}
    log(f"merged PRs: {len(prs)}  {kinds}")
    direct = [r for r in in_win if len(r["parents"]) == 1 and not re.search(r"\(#\d+\)\s*$", r["subject"])]
    log(f"direct (non-PR) commits on main in the window: {len(direct)}")

    # ── folders ───────────────────────────────────────────────────────────────
    s_start, s_rule, s_end = snapshot(fp, t0 - 1), snapshot(fp, tr - 1), snapshot(fp, t1)
    log(f"snapshots: start {s_start['sha'][:8]} ({nytime(s_start['ct'])}), "
        f"before rule {s_rule['sha'][:8]} ({nytime(s_rule['ct'])}), end {s_end['sha'][:8]} ({nytime(s_end['ct'])})")
    F0, FR, F1 = tree(a.repo, s_start["sha"]), tree(a.repo, s_rule["sha"]), tree(a.repo, s_end["sha"])
    new_dirs = sorted(folders(F1) - folders(F0))
    removed = sorted(folders(F0) - folders(F1))
    work = []
    for d in new_dirs:
        nd = name_date(d.split("/")[2])
        if nd:
            when = "in week" if WEEK[0] <= nd <= WEEK[1] else ("before week" if nd < WEEK[0] else "after week")
            work.append({"folder": d, "fellow": d.split("/")[1], "date": nd.isoformat(), "when": when})
    undated = [d for d in new_dirs if not name_date(d.split("/")[2])]
    log(f"new folders: {len(new_dirs)}; dated work folders: {len(work)}; undated: {len(undated)}; "
        f"removed: {len(removed)}")
    for d in undated:
        log(f"  undated (not a work folder): {d}")
    by_when = {k: sum(1 for w in work if w["when"] == k) for k in ("in week", "before week", "after week")}
    fellows_work = sorted({w["fellow"] for w in work})
    fellows_all = sorted({d.split("/")[1] for d in new_dirs})
    log(f"work folders by the date in their name: {by_when}")
    log(f"fellows with a new work folder: {len(fellows_work)}; with any new folder: {len(fellows_all)}")
    months = {}
    for w in work:
        months[w["date"][:7]] = months.get(w["date"][:7], 0) + 1
    log(f"work folders by month in the name: {dict(sorted(months.items()))}")
    for w in work:
        if w["when"] != "in week":
            log(f"  dated {w['when']}: {w['date']}  {w['folder']}")

    weekly = [d for d in new_dirs if is_weekly_report(d.split("/")[2])]
    log(f"weekly-report folders (by name): {len(weekly)} from {len({d.split('/')[1] for d in weekly})} fellows")
    for d in weekly:
        log(f"  {d}")

    # ── slides.html ───────────────────────────────────────────────────────────
    sl0 = sorted(p for p in F0 if is_slides(p))
    slr = sorted(p for p in FR if is_slides(p))
    sl1 = sorted(p for p in F1 if is_slides(p))
    before_week = len(sl0)
    added_nov = sorted(set(slr) - set(sl0))
    added_after = sorted(set(sl1) - set(slr))
    log(f"slides.html on main: {before_week} before the week, +{len(added_nov)} on 29-30 Nov, "
        f"+{len(added_after)} from 1 Dec to the end of the week (total {len(sl1)})")
    # the first-parent commit that brought each one in
    win_fp = sorted([r for r in fp if tr <= r["ct"] <= t1], key=lambda r: r["ct"])
    arrived = {}
    for r in win_fp:
        have = {p for p in git(a.repo, "ls-tree", "-r", "-z", "--name-only", r["sha"], "--", "fellows/").split("\0")
                if p and is_slides(p)}
        for p in added_after:
            if p in have and p not in arrived:
                arrived[p] = r
    slides = []
    for p in added_after:
        folder = "/".join(p.split("/")[:3])
        nd = name_date(p.split("/")[2])
        r = arrived[p]
        own = "presentation" in words(p.split("/")[2])
        slides.append({"path": p, "fellow": p.split("/")[1], "folder_date": nd.isoformat() if nd else None,
                       "folder_dated_in_week": bool(nd and WEEK[0] <= nd <= WEEK[1]),
                       "presentation_folder": own, "folder_is_new": folder in new_dirs,
                       "arrived": nytime(r["ct"]), "commit": r["sha"][:8], "subject": r["subject"][:80]})
        log(f"  {p}  <- {r['sha'][:8]} {nytime(r['ct'])}")
    slide_fellows = sorted({s["fellow"] for s in slides})
    pres = sum(1 for s in slides if s["presentation_folder"])
    in_wk = sum(1 for s in slides if s["folder_dated_in_week"])
    log(f"slides.html after the rule: {len(slides)} files from {len(slide_fellows)} fellows; "
        f"{pres} in a folder named '...presentation'; {in_wk} in a folder dated inside the week")
    F_ref = tree(a.repo, ref)
    later = sorted(p for p in F_ref if is_slides(p) and p not in set(sl1))
    log(f"slides.html that reached main after the week, up to the ref ({nytime(fp[0]['ct'])}): "
        f"{len(later)} from {len({p.split('/')[1] for p in later})} fellows (context only)")
    other_html = sorted(p for p in set(F1) - set(F0)
                        if p.lower().endswith(".html") and not is_slides(p) and "/hyperframes/" not in p)
    log(f"other new .html files (not counted as slides.html; hyperframes beat files skipped): {other_html}")

    # ── the narrator's own folder on main ─────────────────────────────────────
    bm_end = sorted(d for d in folders(F1) if d.startswith("fellows/boopesh-m/"))
    bm_new = [d for d in new_dirs if d.startswith("fellows/boopesh-m/")]
    log(f"fellows/boopesh-m folders on main at the end of the week: {len(bm_end)}; new that week: {len(bm_new)}")

    results = {
        "generated_by": "code/week_stats.py",
        "ref": ref,
        "timezone": "America/New_York",
        "window_start": iso0, "window_end": iso1, "rule_start": isor,
        "rule_commit": {"sha": rh, "date": nytime(int(rct)), "subject": rsub},
        "snapshots": {"start": s_start["sha"], "before_rule": s_rule["sha"], "end": s_end["sha"]},
        "first_parent_commits_in_window": len(in_win),
        "merged_prs": len(prs), "pr_numbers": sorted(prs), "pr_kinds": kinds,
        "squash_merges": kinds["squash merge"],
        "other_merges_not_counted": [r["subject"] for r in other_merges],
        "direct_commits": len(direct),
        "new_folders": len(new_dirs), "removed_folders": len(removed),
        "undated_folders": undated,
        "new_work_folders": len(work), "work_by_date": by_when, "work_by_month": dict(sorted(months.items())),
        "work_folders": work,
        "fellows_with_work": len(fellows_work), "fellows_with_any_folder": len(fellows_all),
        "weekly_report_folders": len(weekly), "weekly_report_list": weekly,
        "weekly_report_fellows": len({d.split('/')[1] for d in weekly}),
        "slides_before_week": before_week, "slides_added_nov_29_30": len(added_nov),
        "slides_after_rule": len(slides), "slides_after_rule_fellows": len(slide_fellows),
        "slides_in_presentation_folder": pres, "slides_in_folder_dated_in_week": in_wk,
        "slides_list": slides, "other_new_html": other_html,
        "slides_after_week_to_ref": len(later), "slides_after_week_to_ref_fellows": len({p.split('/')[1] for p in later}),
        "boopesh_m_folders_on_main_end": len(bm_end), "boopesh_m_new_in_week": len(bm_new),
    }
    blob = json.dumps(results, indent=1, sort_keys=True) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
