#!/usr/bin/env python3
"""week_stats.py -- "Getting on the Record" (Boopesh M., backfill for 22-28 Nov 2026, made 7 Dec 2026).

Reads the humanitarians-youtube git history (commit metadata and trees only, never file
contents, except the first line of two BUILD-LOG.md files as evidence of their build date)
and writes results.json + run.log next to this script. No network access: the pull request
record is read from pr446.json (saved from `gh api repos/nikbearbrown/humanitarians-youtube/pulls/446`
on 2026-12-07).

Definitions (the same as code/week_stats.py in 2026-11-22-what-a-finished-folder-looks-like):
  * Week window: Sunday 00:00:00 to Saturday 23:59:59 in America/New_York (zoneinfo).
  * Merged PR: a "Merge pull request #N" merge commit on main's FIRST-PARENT line whose
    committer time is in the window, plus squash merges (a non-merge first-parent commit
    whose subject carries "(#N)"). De-duplicated by N. Other merges are not PRs.
  * Snapshot at time T: the newest first-parent commit of main with committer time <= T.
  * New work folder: fellows/<fellow>/<folder>/ present in the end-of-week snapshot and
    absent from the start-of-week snapshot, whose name carries a date (YYYY-MM-DD,
    MM-DD-YYYY or MMDDYYYY). Undated folders (hours, renewal requests) are listed, not counted.
  * Frictional log: any file in the folder whose lower-cased name contains "frictional".
New here: the date in each new folder's name is compared with the window (before / inside / after).

Usage: python3 week_stats.py [--repo PATH] [--ref SHA]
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
DEFAULT_REPO = HERE.parents[3]            # .../humanitarians-youtube
DEFAULT_REF = "48909251"                  # origin/main on 2026-12-07 (Merge pull request #543)

THIS_WEEK = ("2026-11-22", "2026-11-28")
PREV_WEEK = ("2026-11-15", "2026-11-21")
# published in "What a Finished Folder Looks Like" (computed at main @ 2a32d04e)
PREV_WEEK_PUBLISHED = {"merged_prs": 18, "new_work_folders": 54, "fellows": 19, "frictional_logs": 45}

ME = "fellows/boopesh-m"
PR_ME = 446
DATED = re.compile(r"(20\d\d)-(\d\d)-(\d\d)|(\d\d)-(\d\d)-(20\d\d)|(0[1-9]|1[0-2])(\d\d)(20\d\d)")

LOG = []


def log(msg=""):
    LOG.append(msg)
    print(msg)


def git(repo, *args):
    out = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
    return out.stdout.decode("utf-8", "surrogateescape")


def ny_epoch(day, end=False):
    y, m, d = map(int, day.split("-"))
    t = datetime(y, m, d, 23, 59, 59, tzinfo=NY) if end else datetime(y, m, d, 0, 0, 0, tzinfo=NY)
    return int(t.timestamp()), t.isoformat()


def name_date(name):
    """The first date written in a folder name, or None."""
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


def first_parent(repo, ref):
    rows = []
    raw = git(repo, "log", "--first-parent", "--format=%H%x1f%ct%x1f%P%x1f%s%x1e", ref)
    for rec in raw.split("\x1e"):
        rec = rec.strip("\n")
        if not rec:
            continue
        h, ct, parents, subj = rec.split("\x1f", 3)
        rows.append({"sha": h, "ct": int(ct), "parents": parents.split(), "subject": subj})
    return rows  # newest first


def snapshot(fp, t):
    for r in fp:
        if r["ct"] <= t:
            return r
    raise SystemExit("no snapshot before %s" % t)


def folders_at(repo, sha):
    raw = git(repo, "ls-tree", "-r", "-d", "-z", "--name-only", sha, "--", "fellows/")
    return {p for p in raw.split("\0") if p and p.count("/") == 2}


def files_in(repo, sha, folder):
    raw = git(repo, "ls-tree", "-r", "-z", "--name-only", sha, "--", folder + "/")
    return sorted(p[len(folder) + 1:] for p in raw.split("\0") if p)


def week(repo, ref, fp, days, tag):
    t0, iso0 = ny_epoch(days[0])
    t1, iso1 = ny_epoch(days[1], end=True)
    d0, d1 = date.fromisoformat(days[0]), date.fromisoformat(days[1])
    log(f"== {tag}: {iso0} .. {iso1}  (epoch {t0}..{t1})")
    plain = int(git(repo, "rev-list", "--count", f"--since={t0}", f"--until={t1}", ref).strip())
    plain_m = int(git(repo, "rev-list", "--count", "--merges", f"--since={t0}", f"--until={t1}", ref).strip())
    log(f"plain count (all ancestry, committer date; cross-check only): {plain} commits, {plain_m} merges")

    in_win = [r for r in fp if t0 <= r["ct"] <= t1]
    prs, excluded = {}, []
    for r in in_win:
        m = re.match(r"Merge pull request #(\d+)\b", r["subject"])
        if m and len(r["parents"]) >= 2:
            prs.setdefault(int(m.group(1)), r)
            continue
        s = re.search(r"\(#(\d+)\)", r["subject"])
        if s and len(r["parents"]) == 1:
            prs.setdefault(int(s.group(1)), r)
            continue
        if len(r["parents"]) >= 2:
            excluded.append(r)
    log(f"first-parent commits in window: {len(in_win)}")
    for n in sorted(prs):
        r = prs[n]
        when = datetime.fromtimestamp(r["ct"], NY).strftime("%a %m-%d %H:%M")
        kind = "squash" if len(r["parents"]) == 1 else "merge "
        log(f"  PR #{n:<4} {kind} {when}  {r['sha'][:8]}  {r['subject'][:64]}")
    for r in excluded:
        log(f"  excluded merge (not a PR): {r['sha'][:8]}  {r['subject'][:64]}")
    squash = sorted(n for n, r in prs.items() if len(r["parents"]) == 1)
    direct = [r for r in in_win if len(r["parents"]) == 1 and not re.search(r"\(#(\d+)\)", r["subject"])]
    log(f"merged PRs: {len(prs)}  (squash merges among them: {len(squash)} {squash}); "
        f"direct non-PR commits on main: {len(direct)}")

    by_day = {}
    for n, r in prs.items():
        d = datetime.fromtimestamp(r["ct"], NY).strftime("%a %m-%d")
        by_day[d] = by_day.get(d, 0) + 1

    s_start, s_end = snapshot(fp, t0 - 1), snapshot(fp, t1)
    log(f"snapshot start {s_start['sha'][:8]}  end {s_end['sha'][:8]}")
    new_dirs = sorted(folders_at(repo, s_end["sha"]) - folders_at(repo, s_start["sha"]))
    gone = sorted(folders_at(repo, s_start["sha"]) - folders_at(repo, s_end["sha"]))
    work = [d for d in new_dirs if name_date(d.split("/")[2]) is not None]
    undated = [d for d in new_dirs if d not in work]
    log(f"new fellows/<fellow>/<folder> dirs: {len(new_dirs)}; dated work folders: {len(work)}; "
        f"removed: {len(gone)}")
    log(f"undated (not counted as work): {undated}")

    rows = []
    for d in work:
        files = files_in(repo, s_end["sha"], d)
        fr = any("frictional" in f.rsplit("/", 1)[-1].lower() for f in files)
        nd = name_date(d.split("/")[2])
        when = "before" if nd < d0 else ("after" if nd > d1 else "inside")
        rows.append({"folder": d, "fellow": d.split("/")[1], "n_files": len(files), "frictional": fr,
                     "name_date": nd.isoformat(), "name_date_vs_week": when})
    fellows = sorted({r["fellow"] for r in rows})
    n_fric = sum(r["frictional"] for r in rows)
    when_counts = {k: sum(1 for r in rows if r["name_date_vs_week"] == k) for k in ("before", "inside", "after")}
    log(f"fellows with a new work folder: {len(fellows)}; with a frictional log: {n_fric} / {len(rows)}")
    log(f"date in the folder name vs the week: {when_counts}")
    return {
        "window_start": iso0, "window_end": iso1,
        "plain_commits": plain, "plain_merge_commits": plain_m,
        "first_parent_commits": len(in_win),
        "merged_prs": len(prs), "pr_numbers": sorted(prs), "squash_merges": len(squash),
        "squash_pr_numbers": squash, "merge_commit_prs": len(prs) - len(squash),
        "direct_commits_on_main": len(direct),
        "excluded_merges": [r["subject"] for r in excluded],
        "prs_by_day": dict(sorted(by_day.items())),
        "snapshot_start": s_start["sha"], "snapshot_end": s_end["sha"],
        "new_dirs_all": len(new_dirs), "undated_dirs": undated, "removed_dirs": len(gone),
        "new_work_folders": len(rows), "fellows": len(fellows), "frictional_logs": n_fric,
        "name_date_vs_week": when_counts, "folders": rows,
    }


def my_week(repo, ref, fp, tw, pr):
    """Boopesh's own evidence for the week: PR #446 and what it put on main."""
    merge = git(repo, "rev-parse", pr["merge_commit_sha"]).strip()
    on_fp = next((r for r in fp if r["sha"] == merge), None)
    assert on_fp is not None, "PR merge commit is not on main's first-parent line"
    head = on_fp["parents"][1]
    commits = []
    raw = git(repo, "log", "--format=%h%x1f%ct%x1f%s", f"{on_fp['parents'][0]}..{head}", "--", ME)
    for line in raw.strip().splitlines():
        h, ct, s = line.split("\x1f", 2)
        commits.append({"sha": h, "utc": datetime.fromtimestamp(int(ct), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                        "subject": s})
    commits.reverse()
    mine_new = [r for r in tw["folders"] if r["fellow"] == "boopesh-m"]
    mine_undated = [d for d in tw["undated_dirs"] if d.startswith(ME + "/")]
    tree = [p for p in git(repo, "ls-tree", "--name-only", merge, "--", ME + "/").split("\n") if p]
    weekly = [p for p in tree if name_date(p.split("/")[-1]) is not None]
    renewal = files_in(repo, merge, ME + "/renewal-requests")
    on_main_before = bool(git(repo, "ls-tree", tw["snapshot_start"], "--", ME).strip())
    built = {}
    for folder in ("2026-11-22-ai-sells-a-big-order", "2026-11-22-what-a-finished-folder-looks-like"):
        built[folder] = git(repo, "show", f"{merge}:{ME}/{folder}/BUILD-LOG.md").split("\n", 1)[0]
    created = datetime.fromisoformat(pr["created_at"].replace("Z", "+00:00"))
    merged = datetime.fromisoformat(pr["merged_at"].replace("Z", "+00:00"))
    out = {
        "pr": pr["number"], "pr_author": pr["user"], "merged_by": pr["merged_by"],
        "opened_utc": created.strftime("%Y-%m-%d %H:%M"), "merged_utc": merged.strftime("%Y-%m-%d %H:%M"),
        "opened_ny": created.astimezone(NY).strftime("%Y-%m-%d %H:%M"),
        "merged_ny": merged.astimezone(NY).strftime("%Y-%m-%d %H:%M"),
        "hours_open": round((merged - created).total_seconds() / 3600, 2),
        "pr_commits": pr["commits"], "changed_files": pr["changed_files"],
        "merge_commit": merge, "merge_commit_ny": datetime.fromtimestamp(on_fp["ct"], NY).isoformat(),
        "branch_commits_touching_folder": commits,
        "weekly_folders_on_main": weekly, "n_weekly_folders": len(weekly),
        "renewal_files": renewal,
        "on_main_at_week_start": on_main_before,
        "new_work_folders_this_week": [r["folder"] for r in mine_new],
        "new_work_folders_this_week_by_name_date": {k: sum(1 for r in mine_new if r["name_date_vs_week"] == k)
                                                    for k in ("before", "inside", "after")},
        "undated_new_dirs": mine_undated,
        "build_log_first_lines": built,
    }
    log(f"== my week: PR #{out['pr']} by {out['pr_author']}, opened {out['opened_utc']} UTC, merged "
        f"{out['merged_utc']} UTC by {out['merged_by']} ({out['hours_open']} h); {out['pr_commits']} commits, "
        f"{out['changed_files']} files")
    for c in commits:
        log(f"  {c['sha']} {c['utc']} UTC  {c['subject'][:72]}")
    log(f"fellows/boopesh-m on main at week start: {on_main_before}; weekly folders on main after the merge: "
        f"{len(weekly)}")
    log(f"my new dated folders this week: {len(mine_new)} (by name date: "
        f"{out['new_work_folders_this_week_by_name_date']}); undated: {mine_undated}")
    for k, v in built.items():
        log(f"  {k}: {v}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    ap.add_argument("--ref", default=DEFAULT_REF)
    a = ap.parse_args()
    ref = git(a.repo, "rev-parse", a.ref).strip()
    shallow = git(a.repo, "rev-parse", "--is-shallow-repository").strip() == "true"
    log(f"repo {Path(a.repo).name}  ref {ref}  shallow={shallow}")
    fp = first_parent(a.repo, ref)
    nonmono = sum(1 for x, y in zip(fp, fp[1:]) if x["ct"] < y["ct"])
    log(f"first-parent commits: {len(fp)}; non-monotonic committer times: {nonmono}")

    tw = week(a.repo, ref, fp, THIS_WEEK, "THIS WEEK")
    pw = week(a.repo, ref, fp, PREV_WEEK, "WEEK BEFORE (recount)")
    diff = {k: pw[k] - PREV_WEEK_PUBLISHED[k] for k in PREV_WEEK_PUBLISHED}
    log(f"week before, recount minus published: {diff}")

    pr = json.loads((HERE / "pr446.json").read_text())
    me = my_week(a.repo, ref, fp, tw, pr)

    others = [r for r in tw["folders"] if r["fellow"] != "boopesh-m"]
    sens = {"new_work_folders": len(others), "fellows": len({r["fellow"] for r in others}),
            "frictional_logs": sum(r["frictional"] for r in others),
            "name_date_vs_week": {k: sum(1 for r in others if r["name_date_vs_week"] == k)
                                  for k in ("before", "inside", "after")}}
    log(f"sensitivity, without my own folders: {sens}")

    results = {
        "generated_by": "code/week_stats.py",
        "ref": ref,
        "shallow_clone": shallow,
        "timezone": "America/New_York",
        "this_week": tw,
        "week_before_recount": pw,
        "week_before_published": PREV_WEEK_PUBLISHED,
        "recount_minus_published": diff,
        "my_week": me,
        "without_my_folders": sens,
        "summary": {
            "merged_prs": tw["merged_prs"], "squash_merges": tw["squash_merges"],
            "merge_commit_prs": tw["merge_commit_prs"],
            "new_work_folders": tw["new_work_folders"], "fellows": tw["fellows"],
            "frictional_logs": tw["frictional_logs"],
            "frictional_share_pct": round(100 * tw["frictional_logs"] / tw["new_work_folders"], 1),
            "name_dated_before_week": tw["name_date_vs_week"]["before"],
            "name_dated_inside_week": tw["name_date_vs_week"]["inside"],
            "name_dated_after_week": tw["name_date_vs_week"]["after"],
        },
    }
    blob = json.dumps(results, indent=2, sort_keys=True) + "\n"
    (HERE / "results.json").write_text(blob)
    log(f"results.json sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    (HERE / "run.log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
