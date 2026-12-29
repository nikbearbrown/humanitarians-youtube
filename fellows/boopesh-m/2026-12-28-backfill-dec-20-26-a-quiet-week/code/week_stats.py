#!/usr/bin/env python3
"""week_stats.py -- "A Quiet Week, On the Record" (Boopesh M., week 11 progress, BACKFILL).

Week covered: Sun 20 - Sat 26 Dec 2026 (New York time). Built: Mon 28 Dec 2026 (New York time),
two days after the week ended. The week is over, so every count covers the whole week.

Inputs (all saved in this folder; the script itself makes no network call):
  * the local humanitarians-youtube clone (read-only: git rev-parse / cat-file / ls-tree /
    merge-base / show / log -1 only), pinned at REF (origin/main as it was in the clone on 28 Dec,
    before PR #699 merged);
  * main_activity.json  -- GitHub's record of every update to main (pushes and PR merges, with the
    commit main pointed to after each), saved from `gh api repos/.../activity?ref=refs/heads/main`;
  * github_prs.json     -- GitHub's record of pull requests merged into main from 19 Dec 2026 UTC,
    saved from `gh api repos/.../pulls?state=closed&base=main`;
  * pr650.json, pr699.json -- Boopesh's week 10 and week 11 report pull requests;
  * pr699_on_main.json  -- gh api checks that #699's merge commit is main (compare: identical) and
    the blob ids of the week 11 report files at that merge commit.

Why GitHub's activity record and not main's first-parent line: a local "Merge branch 'main'"
commit on 25 Dec (7b88ef30) rewired main's first-parent line, so walking it jumps from 25 Dec
back to 17 Dec. The activity record says exactly which commit main pointed to at any moment.

Definitions (the same as the week 10 progress video, code/week_stats.py in 2026-12-19-on-main-on-time):
  * Window: Sun 20 Dec 2026 00:00:00 to Sat 26 Dec 2026 23:59:59, America/New_York.
  * Snapshot at T: the commit main pointed to after the last activity row with timestamp <= T.
  * "Reached main from my folder": the tree of fellows/boopesh-m differs between two snapshots.
    Checked at the start snapshot and after every one of the window's updates to main.
  * Merged PR: a pull request with base main whose merged_at is inside the window (GitHub's
    record). Squash merge: its merge_commit_sha has one parent (two parents = merge commit).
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
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parents[3]                       # .../humanitarians-youtube
REF = "016ac45b09609194fb9a845888496ed308db03c3"      # origin/main in the clone on 28 Dec (PR #698), before #699
WEEK0, WEEK1 = date(2026, 12, 20), date(2026, 12, 26)
ME = "fellows/boopesh-m"
ME_LOGIN = "BoopeshMohanraj"
REPORT_11 = ME + "/2026-12-26-weekly-report-backfill"
PR699_HEAD = "c320f4f5d0e0ddcb84c18deec5fbb3d472ce8d59"   # the one commit of PR #699 (a parent of its merge)

# Boopesh's own account, relayed by the coordinator on 28 Dec 2026 (no file in a repository except where a
# report phrase below confirms it). Written here so every number the film uses lives in results.json.
STATED = {
    "source": "Boopesh's chat answers and his project manager's email of 28 Dec 2026, relayed by the coordinator "
              "on 28 Dec 2026 (stated by me); the review rows, counts and hours are also in the week 11 report",
    "reviews": [{"row": 51, "title": "STEM Week 1", "videos": 4, "verdict": "Needs Modifications"},
                {"row": 52, "title": "From Rules to RAG", "videos": 2, "verdict": None},
                {"row": 53, "title": "Why AI Can't Count Letters", "videos": 2, "verdict": None}],
    "hours": 20,
    "hours_on": "video review and video work",
    "pm_meeting_in_week": False,
    "presented_in_week": False,
    "week10_slides_presented": False,
    "video_made_in_week": False,
    "videos_built_on": "2026-12-28",
    "toolkit_reinstalled_on": "2026-12-28",
    "next": {"standup_weekday": "Monday", "standup_time_eastern": "11:00", "standup_first": "2027-01-04",
             "standup_postponed": "2026-12-28", "report_max_words": 200,
             "report_sections": ["what I shipped", "what didn't work", "what I'm doing next", "blockers"],
             "intro_call_with_pm": "this week (27 Dec - 2 Jan)",
             "this_week": "2026-12-27..2027-01-02", "this_week_videos": 2,
             "this_week_also": ["weekly report", "slides"]},
}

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


def subtree_id(repo, sha, path):
    out = git(repo, "ls-tree", "-d", sha, "--", path).split()
    return out[2] if out else None


def is_ancestor(repo, a, b):
    return subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", a, b]).returncode == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    a = ap.parse_args()
    repo = a.repo
    ref = git(repo, "rev-parse", REF).strip()
    t0 = datetime(WEEK0.year, WEEK0.month, WEEK0.day, tzinfo=NY)
    t1 = datetime(WEEK1.year, WEEK1.month, WEEK1.day, 23, 59, 59, tzinfo=NY)
    week_end = t0 + timedelta(days=7)                               # Sun 27 Dec 00:00 New York
    log(f"ref {ref} (origin/main in the local clone, 28 Dec, before #699)")
    log(f"window {t0.isoformat()} .. {t1.isoformat()} (the whole week; it ended before this build)")

    # ── main's history, from GitHub's activity record ─────────────────────────
    act = sorted(json.loads((HERE / "main_activity.json").read_text())["rows"], key=lambda r: r["timestamp"])
    pre = [r for r in act if utc(r["timestamp"]) < t0]
    win = [r for r in act if t0 <= utc(r["timestamp"]) <= t1]
    post = [r for r in act if utc(r["timestamp"]) > t1]
    assert pre and post, "activity record must reach both sides of the window"
    start, end = pre[-1]["after"], win[-1]["after"]
    for r in pre[-1:] + win:          # older rows may sit beyond the clone's shallow boundary
        git(repo, "cat-file", "-e", r["after"] + "^{commit}")
    assert is_ancestor(repo, end, ref), "end snapshot is not on main at REF"
    kinds = {}
    for r in win:
        kinds[r["activity_type"]] = kinds.get(r["activity_type"], 0) + 1
    log(f"updates to main in the window: {len(win)} {dict(sorted(kinds.items()))}")
    log(f"snapshots: start {start[:8]} (main after {nyt(utc(pre[-1]['timestamp']))}), "
        f"end {end[:8]} (main after {nyt(utc(win[-1]['timestamp']))})")
    log(f"first update after the window: {nyt(utc(post[0]['timestamp']))} ({post[0]['after'][:8]})")

    # ── my folder at every snapshot in the window ─────────────────────────────
    snaps = [start] + [r["after"] for r in win]
    ids = [subtree_id(repo, s, ME) for s in snaps]
    my_changes = sum(1 for x, y in zip(ids, ids[1:]) if x != y)
    log(f"{ME} tree at the start snapshot: {ids[0]}; checked at {len(snaps)} snapshots "
        f"(start + {len(win)} updates); changes: {my_changes}")
    assert ids[0] is not None

    # ── merged PRs (GitHub's record) ──────────────────────────────────────────
    allprs = json.loads((HERE / "github_prs.json").read_text())["prs"]
    prs = [p for p in allprs if t0 <= utc(p["merged_at"]) <= t1]
    squash, merge_c, by_day = [], [], {}
    for k in range(7):
        by_day[(t0 + timedelta(days=k)).strftime("%a %m-%d")] = 0
    for p in sorted(prs, key=lambda p: (p["merged_at"], p["number"])):
        parents = git(repo, "log", "-1", "--format=%P", p["merge_commit_sha"]).split()
        kind = "squash/rebase" if len(parents) == 1 else "merge commit"
        (squash if len(parents) == 1 else merge_c).append(p["number"])
        on_main = is_ancestor(repo, p["merge_commit_sha"], ref)
        d = utc(p["merged_at"]).astimezone(NY).strftime("%a %m-%d")
        by_day[d] += 1
        log(f"  PR #{p['number']:<4} {nyt(utc(p['merged_at']))}  {p['merge_commit_sha'][:8]}  {kind:<13} "
            f"on main: {on_main}")
        assert on_main, p["number"]
    mine_prs = [p["number"] for p in prs if p["user"] == ME_LOGIN or "boopesh" in p["head"].lower()]
    log(f"merged PRs: {len(prs)} (merge commits {len(merge_c)}, squash/rebase {len(squash)} {sorted(squash)}); "
        f"pr_merge rows in the activity record: {kinds.get('pr_merge', 0)}")
    log(f"merged PRs by day (New York): {by_day}")
    log(f"merged PRs that are mine (author {ME_LOGIN} or a branch named for me): {mine_prs}")
    mine_all = sorted((p for p in allprs if p["user"] == ME_LOGIN), key=lambda p: p["merged_at"])
    before = [p for p in mine_all if utc(p["merged_at"]) < t0]
    after = [p for p in mine_all if utc(p["merged_at"]) > t1]
    last_before, first_after = before[-1], after[0]
    log(f"my last merged PR before the window: #{last_before['number']} {nyt(utc(last_before['merged_at']))}; "
        f"my first after it: #{first_after['number']} {nyt(utc(first_after['merged_at']))}")

    # ── folders and slides (whole fellows repository, for context) ────────────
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
    mine_new = [w["folder"] for w in work if w["fellow"] == "boopesh-m"]
    mine_new_any = [d for d in new_dirs if d.split("/")[1] == "boopesh-m"]
    log(f"my new folders on main in the window: {mine_new_any}")

    # ── my week 10 and week 11 reports: when each reached main ────────────────
    me = {}
    for n, (w0, w1) in ((650, (date(2026, 12, 13), date(2026, 12, 19))), (699, (WEEK0, WEEK1))):
        p = json.loads((HERE / f"pr{n}.json").read_text())
        assert p["base"] == "main" and p["merged_at"] and p["user"] == ME_LOGIN, n
        m = utc(p["merged_at"])
        wend = datetime(w1.year, w1.month, w1.day, tzinfo=NY) + timedelta(days=1)
        me[str(n)] = {"title": p["title"], "head": p["head"], "merged_ny": nyt(m),
                      "merged_utc": m.strftime("%Y-%m-%d %H:%M:%S UTC"), "merge_commit": p["merge_commit_sha"],
                      "commits": p["commits"], "changed_files": p["changed_files"],
                      "week": f"{w0.isoformat()}..{w1.isoformat()}",
                      "inside_its_week": datetime(w0.year, w0.month, w0.day, tzinfo=NY) <= m < wend,
                      "days_after_week_end": round((m - wend).total_seconds() / 86400, 2),
                      "calendar_days_after_last_day": (m.astimezone(NY).date() - w1).days}
        log(f"PR #{n} ({w0:%d %b}-{w1:%d %b} report): merged {nyt(m)}; inside its week: "
            f"{me[str(n)]['inside_its_week']}; {me[str(n)]['days_after_week_end']} days after the week ended "
            f"({me[str(n)]['calendar_days_after_last_day']} calendar days after its last day)")
    assert is_ancestor(repo, me["650"]["merge_commit"], ref)
    chk = json.loads((HERE / "pr699_on_main.json").read_text())
    assert chk["merge_commit"] == me["699"]["merge_commit"]
    assert chk["compare_merge_commit_to_main"]["status"] in ("identical", "behind")
    assert PR699_HEAD in chk["merge_commit_parents"] and ref in chk["merge_commit_parents"]
    for path, blob in chk["report_blobs_at_merge_commit"].items():
        assert git(repo, "rev-parse", f"{PR699_HEAD}:{path}").strip() == blob, path
    log(f"#699 merge commit {chk['merge_commit'][:8]} = main when read ({chk['read_at']}); parents "
        f"{ref[:8]} (REF) and {PR699_HEAD[:8]}; report blobs at the merge commit match {PR699_HEAD[:8]}")
    rep11 = git(repo, "show", f"{PR699_HEAD}:{REPORT_11}/README.md")
    fr11 = " ".join(git(repo, "show", f"{PR699_HEAD}:{REPORT_11}/FRICTIONAL.md").split())
    flat = " ".join(rep11.split())
    me["report_20_26_title"] = rep11.split("\n", 1)[0]
    me["report_20_26_marked_backfill"] = "(backfill)" in me["report_20_26_title"]
    me["report_20_26_written_line"] = next(l for l in rep11.splitlines() if l.startswith("**Written:**")).strip()
    me["report_phrases"] = {q: q in flat for q in (
        "rows 51–53, 8 videos", "*STEM Week 1*, 4 videos (verdict: Needs Modifications)",
        "*From Rules to RAG*, 2 videos", "*Why AI Can't Count Letters*, 2 videos",
        "20 hours, video review and video work", "No videos were made during the week",
        "my week 10 slides are still not presented", "Nothing from me reached the repository during 20–26 Dec",
        "15-minute intro call", "with the report live before the 4 Jan standup", "No meeting with")}
    me["frictional_phrases"] = {q: q in fr11 for q in (
        "nothing reached the repository between 20 and 26 Dec",
        "the video toolkit was reinstalled on 28 Dec")}
    assert me["report_20_26_marked_backfill"] and all(me["report_phrases"].values()) \
        and all(me["frictional_phrases"].values()), me
    log(f"20-26 Dec report (on main via #699), title: {me['report_20_26_title']}")
    log(f"  {me['report_20_26_written_line']}")
    for q, ok in list(me["report_phrases"].items()) + list(me["frictional_phrases"].items()):
        log(f"  says '{q}': {ok}")

    rv = STATED["reviews"]
    assert [r["row"] for r in rv] == [51, 52, 53] and sum(r["videos"] for r in rv) == 8
    assert date.fromisoformat(STATED["next"]["standup_first"]).weekday() == 0          # a Monday
    assert date.fromisoformat(STATED["next"]["standup_postponed"]).weekday() == 0
    stated = dict(STATED, review_rows="51-53", review_videos_total=sum(r["videos"] for r in rv))
    log(f"stated by me: {stated['review_videos_total']} videos reviewed (rows {stated['review_rows']}), "
        f"{STATED['hours']} hours; next standup Mon {STATED['next']['standup_first']} "
        f"{STATED['next']['standup_time_eastern']} Eastern")

    results = {
        "generated_by": "code/week_stats.py",
        "ref": ref, "timezone": "America/New_York",
        "window_start": t0.isoformat(), "window_end": t1.isoformat(),
        "window_label": "Sun 20 Dec 2026 to Sat 26 Dec 2026, New York time",
        "snapshots": {"start": start, "end": end},
        "main_updates_in_window": len(win), "main_updates_by_kind": dict(sorted(kinds.items())),
        "my_folder": ME, "my_folder_snapshots_checked": len(snaps), "my_folder_changes_in_window": my_changes,
        "my_prs_merged_in_window": mine_prs, "my_new_folders_in_window": mine_new_any,
        "my_new_work_folders": mine_new,
        "my_last_pr_before_window": {"number": last_before["number"],
                                     "merged_ny": nyt(utc(last_before["merged_at"]))},
        "my_first_pr_after_window": {"number": first_after["number"],
                                     "merged_ny": nyt(utc(first_after["merged_at"]))},
        "merged_prs": len(prs), "merge_commit_prs": len(merge_c), "squash_merges": len(squash),
        "squash_pr_numbers": sorted(squash), "pr_numbers": sorted(p["number"] for p in prs),
        "prs_by_day": by_day,
        "new_folders": len(new_dirs), "removed_folders": len(removed), "undated_folders": undated,
        "new_work_folders": len(work), "work_by_date": by_when, "fellows_with_work": len(fellows_work),
        "work_folders": work,
        "weekly_report_folders": len(weekly), "weekly_report_fellows": len(weekly_fellows),
        "weekly_report_list": weekly,
        "slides_at_start": len(sl0), "slides_new": len(sl_new), "slides_new_fellows": len(slide_fellows),
        "slides_list": sl_new,
        "me": me, "stated": stated,
    }
    blob = json.dumps(results, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
