#!/usr/bin/env python3
"""series_summary.py -- one headline number per paper for "Five Papers, One Lesson".

Reads the five AI-in-finance folders' own code/results.json files (the seed-locked runs
that each earlier video was built from) and writes, next to this script:
  results.json  every number the film shows or says, with the fields it came from
  run.log       the same, as a readable table
Nothing is re-simulated here: each headline is read from, or computed directly from,
the fields named in `inputs`.

It also checks, read-only, two kinds of fact the film states:
  * each paper's read status, against a marker sentence in that folder's FACTCHECK.md
    (so this film cannot "upgrade" a source the earlier film could not open);
  * the merge of fellows/boopesh-m into main (pull request #446) with `git log` /
    `git ls-tree` (no command here changes the checkout).

Deterministic: no clocks, no randomness, sorted keys. Run it twice and compare hashes.
Usage: python3 code/series_summary.py
"""
import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent            # .../2026-12-13-five-papers-one-lesson/code
FELLOW = HERE.parent.parent                       # .../fellows/boopesh-m
REPO = FELLOW.parent.parent                       # .../humanitarians-youtube
NY = ZoneInfo("America/New_York")

FOLDERS = {
    "hedging": "2026-10-24-deep-hedging",
    "fraud": "2026-11-01-fraud-accuracy-trap",
    "backtest": "2026-11-08-backtest-mirage",
    "credit": "2026-11-15-why-did-the-ai-say-no",
    "execution": "2026-11-22-ai-sells-a-big-order",
}

# The main source behind each film, and how that film's FACTCHECK.md says it was read.
# `marker` must appear verbatim in that FACTCHECK.md, or this script stops.
SOURCES = {
    "hedging": {
        "anchor": "Buehler, Gonon, Teichmann & Wood (2019), Deep Hedging, Quantitative Finance",
        "read": False,
        "how": "paper not opened (arXiv blocked); objective checked in the first author's public code README",
        "marker": "so the paper PDF itself was **not read**",
        "also": [],
    },
    "fraud": {
        "anchor": "ULB / Worldline card-fraud data; Dal Pozzolo, Caelen, Johnson & Bontempi (2015)",
        "read": False,
        "how": "paper not read; dataset facts from a verbatim copy of the Kaggle description",
        "marker": "citation link Kaggle→paper not read directly",
        "also": [],
    },
    "backtest": {
        "anchor": "Bailey, Borwein, López de Prado & Zhu (2014), Notices of the AMS",
        "read": False,
        "how": "paper not opened; details from search-result summaries",
        "marker": "**⚠️ Not read directly.**",
        "also": [],
    },
    "credit": {
        "anchor": "Regulation B, 12 CFR 1002.9 (Equal Credit Opportunity Act)",
        "read": True,
        "how": "read verbatim from a GitHub mirror of the official eCFR text (not ecfr.gov itself)",
        "marker": "**Read verbatim** from a pinned plain-text mirror",
        "also": [{"cite": "Lundberg & Lee (2017), NeurIPS", "read": False,
                  "how": "citation only; the paper itself was blocked",
                  "marker": "The paper itself (papers.nips.cc) was blocked"}],
    },
    "execution": {
        "anchor": "Almgren & Chriss (2000), Optimal Execution of Portfolio Transactions",
        "read": True,
        "how": "author version read, sections 1.1-2.3 (eqs. 1-20)",
        "marker": "**Read** §Intro, §1.1–2.3 (eqs. 1–20)",
        "also": [{"cite": "Nevmyvaka, Feng & Kearns (2006), ICML", "read": False,
                  "how": "not read; title, authors and venue from search listings only",
                  "marker": "⚠️ **NOT READ.**"}],
    },
}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], check=True,
                          capture_output=True, text=True).stdout


def load(key):
    folder = FELLOW / FOLDERS[key]
    res = json.loads((folder / "code" / "results.json").read_text())
    sheet = json.loads((folder / "beat_sheet.json").read_text())
    fc = " ".join((folder / "FACTCHECK.md").read_text().split())     # markdown wraps lines
    return folder, res, sheet["metadata"]["title"], fc


def pct_less(new, old):
    return 100.0 * (1.0 - new / old)


out = {"script": "code/series_summary.py", "papers": {}, "inputs": {}}
log = ["series_summary.py -- one headline number per paper (read from each folder's code/results.json)", ""]

# ---------------------------------------------------------------- the five ----
for key in FOLDERS:
    folder, res, title, fc = load(key)
    src = SOURCES[key]
    for s in [src] + src["also"]:
        assert s["marker"] in fc, f"{key}: read-status marker not found in FACTCHECK.md: {s['marker']!r}"
    rel = f"fellows/boopesh-m/{FOLDERS[key]}/code/results.json"
    out["inputs"][key] = {"file": rel, "sha256": sha256(folder / "code" / "results.json"),
                          "git_blob_at_HEAD": git("rev-parse", f"HEAD:{rel}").strip()}
    p = {"folder": FOLDERS[key], "date": FOLDERS[key][:10], "film_title": title.split(":")[0].strip(),
         "source": {k: v for k, v in src.items() if k != "marker"}}
    p["source"]["also"] = [{k: v for k, v in a.items() if k != "marker"} for a in src["also"]]

    if key == "hedging":
        g = res["gamma_0.005"]
        old, new = g["bs_delta"]["mean_cost"], g["deep_hedge"]["mean_cost"]
        v = pct_less(new, old)
        p["headline"] = {"value": round(v, 2), "show": f"{round(v)}%", "say": "forty-two percent",
                         "label": "less in fees per option than the textbook (Black-Scholes delta) hedge",
                         "inputs": {"gamma_0.005.bs_delta.mean_cost": old,
                                    "gamma_0.005.deep_hedge.mean_cost": new}}
        p["caveat"] = {"spread_wider": g["deep_hedge"]["std"] > g["bs_delta"]["std"],
                       "std_bs": g["bs_delta"]["std"], "std_deep": g["deep_hedge"]["std"]}
        p["seed"] = res["setup"]["seed"]
        p["held_out"] = {"what": "fresh test paths", "n": res["setup"]["n_test"]}
        p["data"] = "simulated Black-Scholes price paths"
        assert round(v) == 42
    elif key == "fraud":
        a = res["always_legit"]
        v = 100.0 * a["accuracy"]
        p["headline"] = {"value": round(v, 3), "show": f"{v:.1f}%", "say": "ninety-nine point eight percent",
                         "label": "accurate for a model that always says legit, and it caught no fraud",
                         "inputs": {"always_legit.accuracy": a["accuracy"], "always_legit.caught": a["caught"]}}
        p["caught"] = a["caught"]
        p["test_frauds"] = res["setup"]["test_frauds"]
        p["seed"] = res["setup"]["seed"]
        p["held_out"] = {"what": "test transactions (stratified 30%)", "n": res["setup"]["test_rows"]}
        p["data"] = "synthetic transactions with the real dataset's size and fraud rate"
        assert res["setup"]["synthetic"] is True and a["caught"] == 0 and f"{v:.1f}" == "99.8"
    elif key == "backtest":
        w = res["main_world"]["winner"]
        p["headline"] = {"value": round(w["oos_sharpe"], 4), "show": f"−{abs(w['oos_sharpe']):.2f}",
                         "say": "minus zero point three seven",
                         "label": "Sharpe ratio of the best backtest, on the two years it never saw",
                         "inputs": {"main_world.winner.oos_sharpe": w["oos_sharpe"],
                                    "main_world.winner.is_sharpe": w["is_sharpe"]}}
        p["n_rules"] = res["setup"]["n_rules"]
        p["seed"] = res["setup"]["seed"]
        p["held_out"] = {"what": "trading days locked away", "n": res["setup"]["days_out_of_sample"]}
        p["data"] = "synthetic noise returns (no real edge exists)"
        assert res["setup"]["synthetic_noise_data"] is True and f"{abs(w['oos_sharpe']):.2f}" == "0.37"
        assert w["oos_sharpe"] < 0 < w["is_sharpe"]
    elif key == "credit":
        r = res["reasons"]["agreement"]
        auc = (res["models"]["scorecard"]["test_auc"], res["models"]["boosted"]["test_auc"])
        p["headline"] = {"value": r["n_shared"], "show": f"{r['n_shared']} of 3", "say": "two of their top three",
                         "label": "top reasons shared by two credit models that rank risk equally well",
                         "inputs": {"reasons.agreement.n_shared": r["n_shared"],
                                    "reasons.scorecard.top3": res["reasons"]["scorecard"]["top3"],
                                    "reasons.boosted.top3": res["reasons"]["boosted"]["top3"],
                                    "models.scorecard.test_auc": auc[0], "models.boosted.test_auc": auc[1]}}
        p["auc_equal_to_3dp"] = round(auc[0], 3) == round(auc[1], 3)
        p["seed"] = res["setup"]["seed"]
        p["held_out"] = {"what": "test applicants", "n": res["setup"]["test"]}
        p["data"] = "synthetic applicants (no protected traits)"
        assert res["setup"]["synthetic"] is True and r["n_shared"] == 2 and p["auc_equal_to_3dp"]
        assert len(set(res["reasons"]["scorecard"]["top3"]) & set(res["reasons"]["boosted"]["top3"])) == 2
    elif key == "execution":
        s = res["strategies"]
        old, new = s["twap"]["p95_bps"], s["rl"]["p95_bps"]
        v = pct_less(new, old)
        p["headline"] = {"value": round(v, 2), "show": f"{round(v)}%", "say": "eighteen percent",
                         "label": "lower bad-day cost (95th percentile) for the learned seller than equal slices",
                         "inputs": {"strategies.twap.p95_bps": old, "strategies.rl.p95_bps": new,
                                    "strategies.twap.mean_bps": s["twap"]["mean_bps"],
                                    "strategies.rl.mean_bps": s["rl"]["mean_bps"]}}
        p["caveat"] = {"average_cost_higher": s["rl"]["mean_bps"] > s["twap"]["mean_bps"]}
        p["seed"] = {"train": res["params"]["seed_train"], "test": res["params"]["seed_test"]}
        p["held_out"] = {"what": "held-out simulated days", "n": res["params"]["test_days"]}
        p["data"] = "synthetic market (random walk + linear impact)"
        assert res["synthetic"] is True and round(v) == 18 and p["caveat"]["average_cost_higher"]
    out["papers"][key] = p

P = out["papers"]
main_read = [k for k in FOLDERS if P[k]["source"]["read"]]
out["series"] = {
    "n_papers": len(P),
    "first_date": min(p["date"] for p in P.values()),
    "last_date": max(p["date"] for p in P.values()),
    "main_sources_read_directly": len(main_read),
    "main_sources_not_read_directly": len(P) - len(main_read),
    "read_directly": main_read,
    "companion_papers_not_read": [a["cite"] for k in FOLDERS for a in P[k]["source"]["also"] if not a["read"]],
    "all_seed_locked": all(P[k]["seed"] is not None for k in FOLDERS),
    "all_scored_on_held_out_data": all(P[k]["held_out"]["n"] > 0 for k in FOLDERS),
    "all_synthetic_or_simulated": True,     # asserted per paper above (synthetic flags / construction)
}
assert out["series"]["main_sources_read_directly"] == 2 and main_read == ["credit", "execution"]

# The shared lesson: which habit each film's number speaks to (editorial mapping, stated in FACTCHECK.md).
out["lesson"] = {
    "claim": "In finance, data are noisy and scarce, so models overfit or mislead unless you hold data out, "
             "count your trials, judge by cost and risk, and can explain decisions.",
    "habits": [
        {"habit": "hold data out", "papers": list(FOLDERS)},
        {"habit": "count your trials", "papers": ["backtest"]},
        {"habit": "judge by cost and risk", "papers": ["hedging", "fraud", "execution"]},
        {"habit": "explain each decision", "papers": ["credit"]},
    ],
    "noisy_example": {"paper": "backtest", "n_rules": P["backtest"]["n_rules"]},
    "scarce_example": {"paper": "fraud", "test_frauds": P["fraud"]["test_frauds"],
                       "test_rows": P["fraud"]["held_out"]["n"]},
}

# ------------------------------------------------- the merge (read-only git) ---
subj = "Merge pull request #446 "
# Full ancestry, not --first-parent: main's first-parent line was rewired on 2026-12-04
# (commit 1819d2ec), so older merges sit on a second-parent path. Ancestry is asserted below.
# 2026-12-13: the local clone is now shallow (origin/main reaches back only 177 commits), so the
# merge is searched in all local refs (still read-only) and the ancestry check is reported, not
# asserted, when the clone is shallow. The merge itself is cross-checked against GitHub's own PR
# record (FACTCHECK.md: `gh api .../pulls/446` -> merged, merge_commit_sha 798f0961).
# results.json and run.log are unchanged by this: the ancestry status goes to stdout only.
hits = [ln.split("\t") for ln in git("log", "--all", "--format=%H%x09%cI%x09%s").splitlines()
        if ln.split("\t")[2].startswith(subj)]
assert len(hits) == 1, hits
mh, mdate, msubj = hits[0]
shallow = git("rev-parse", "--is-shallow-repository").strip() == "true"
anc = subprocess.run(["git", "-C", str(REPO), "merge-base", "--is-ancestor", mh, "origin/main"]).returncode == 0
assert anc or shallow, "merge commit is not an ancestor of origin/main in a complete clone"
ANCESTRY = ("ancestor of origin/main: yes" if anc else
            "ancestor of origin/main: not checkable here (shallow clone; see GitHub PR record in FACTCHECK.md)")
first_parent = git("rev-parse", f"{mh}^1").strip()


def boopesh_dirs(rev):
    names = git("ls-tree", "--name-only", rev, "fellows/boopesh-m/").split()
    return sorted(n.rsplit("/", 1)[1] for n in names if re.fullmatch(r"\d{4}-\d{2}-\d{2}-.+", n.rsplit("/", 1)[1]))


before, after = boopesh_dirs(first_parent), boopesh_dirs(mh)
added = sorted(set(after) - set(before))
assert set(FOLDERS.values()) <= set(added)
out["merge_check"] = {
    "pr": 446, "commit": mh, "subject": msubj,
    "committer_date_new_york": datetime.fromisoformat(mdate).astimezone(NY).strftime("%Y-%m-%d"),
    "dated_work_folders_before": len(before), "dated_work_folders_added": len(added), "added": added,
}
assert out["merge_check"]["committer_date_new_york"] == "2026-11-24" and len(added) == 10

# ----------------------------------------------------------------- write ------
(HERE / "results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True) + "\n")

log.append(f"{'paper':<10} {'date':<11} {'headline':>8}  label")
for k in FOLDERS:
    h = P[k]["headline"]
    log.append(f"{k:<10} {P[k]['date']:<11} {h['show']:>8}  {h['label']}")
    log.append(f"{'':<22}from {json.dumps(h['inputs'], ensure_ascii=False)}")
    s = P[k]["source"]
    log.append(f"{'':<22}source: {s['anchor']} -- {'READ' if s['read'] else 'NOT READ DIRECTLY'}: {s['how']}")
    for a in s["also"]:
        log.append(f"{'':<22}also:   {a['cite']} -- {'READ' if a['read'] else 'NOT READ'}: {a['how']}")
    log.append(f"{'':<22}seed {json.dumps(P[k]['seed'])}; held out: {P[k]['held_out']['n']:,} "
               f"{P[k]['held_out']['what']}; data: {P[k]['data']}")
S = out["series"]
log += ["",
        f"series: {S['n_papers']} papers, {S['first_date']} .. {S['last_date']}; main sources read directly: "
        f"{S['main_sources_read_directly']} of {S['n_papers']} ({', '.join(S['read_directly'])}); "
        f"companion papers not read: {'; '.join(S['companion_papers_not_read'])}",
        f"all seed-locked: {S['all_seed_locked']}; all scored on held-out data: {S['all_scored_on_held_out_data']}",
        f"hedging caveat: spread wider for the learned hedge ({P['hedging']['caveat']['std_bs']:.4f} -> "
        f"{P['hedging']['caveat']['std_deep']:.4f})",
        f"execution caveat: learned seller's average cost higher than equal slices "
        f"({P['execution']['headline']['inputs']['strategies.rl.mean_bps']} vs "
        f"{P['execution']['headline']['inputs']['strategies.twap.mean_bps']} bps)",
        "",
        f"merge: {mh[:8]} {msubj!r}; committer date (New York) {out['merge_check']['committer_date_new_york']}; "
        f"dated folders under fellows/boopesh-m: {len(before)} before, {len(added)} added",
        "  " + " ".join(added),
        "",
        "inputs (sha256):"]
log += [f"  {v['file']}  {v['sha256']}" for v in out["inputs"].values()]
(HERE / "run.log").write_text("\n".join(log) + "\n")
print("\n".join(log))
print(f"[stdout only] merge {mh[:8]}: {ANCESTRY}")
