"""Compute every number the video shows, from the rl-autoscaler working tree (read only).

Run from the rl-autoscaler checkout, in its venv:
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py [graphdata.json]
The source is the clean checkout of SOURCE_COMMIT (asserted), with the SHA-256 of every input file. The earlier
scoring and its results are read from BEFORE (git show). `git status --porcelain` must stay empty: nothing in the repo
is written (no results file, no cache).

What it reads: scripts/evaluate.py's own functions (TARGETS, hpa_eval, change, point, iqm, load_runs; its main() is
never run, so no results file is written), the validation runs in results/ppo-rebuild-all, the validation results file
results/evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json, and, with git show (read only), the
scoring and results as committed at BEFORE. Validation sets only: no test set is opened or scored.
HPA is re-run here at all 76 targets on the Huawei 2023 validation apps (training days only) at boot delays 0, 3, 6.
Optional argument: an earlier computation (graphdata.json, key "huawei/val/boot-3") to cross-check against.
Any difference from the values the narration was written for stops with an error. Writes evidence.json next to this
file and embeds it into ../scenes.py and ../vertical/scenes.py between the EVIDENCE markers.
"""

import hashlib
import json
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import evaluate as ev
from rl_autoscaler.data import DATASETS, HUAWEI

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "code" / "rl-autoscaler"
SOURCE_COMMIT = "aea2690"   # "Score every agent version against HPA at the same cost, per app; remove unused code and data"
BEFORE = "c1b4565"          # its parent: "Calibrated servers, rebuilt data with a validation group, Huawei 2025" (6 targets, pooled)
PANEL, BOOT, APP = "huawei/val", 3, "pri-100"
BOOTS = (0, 3, 6)
RUNS = "ppo-rebuild-all"
VAL_FILE = REPO / "results/evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json"
PRIOR_README = Path.home() / "code/humanitarians-youtube/fellows/laksh-d/2026-12-06-real-servers-honest-tests/README.md"

# The numbers the narration and the screen were written for (rounded as shown).
EXPECTED = {
    "targets": [76, 0.2, 0.95], "agents": 15, "penalties": [0.01, 0.03, 0.1, 0.3, 1.0], "seeds": [0, 1, 2],
    "clearest": {"score": -12.3, "servers": 21.9, "late": 2.41, "hpa_late": 2.75, "score_six": -14.7, "hpa_late_six": 2.83},
    "app_range": [-12.3, 12.0],
    "hpa_points": {"0.7": [16.9, 5.4], "0.5": [22.9, 2.5], "0.2": [41.8, 0.7], "0.95": [12.9, 14.5]},
    "six": [0.4, 0.5, 0.6, 0.7, 0.8, 0.9],
    "top3_share": 57.5, "apps": 8,
    "runs_boot3": {"min": -9.7, "max": 4.4, "iqm": -5.8},
    "before": [-12.7, -12.4, -9.8], "now": [-8.6, -5.8, -1.9],
    "words": {"now": [2, 9], "before": [10, 13]},
}


def sh(*args):
    return subprocess.run(args, cwd=REPO, capture_output=True, text=True, check=True).stdout


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def hpa_evals():
    """HPA at every target on the Huawei 2023 validation apps (evaluate.py's own hpa_eval, training days only)."""
    jobs = [(PANEL, b, t) for b in BOOTS for t in ev.TARGETS]
    with Pool() as pool:
        return dict(pool.map(ev.hpa_eval, jobs))


def arrays(per_app, apps):
    return np.array([per_app[a] for a in apps], dtype=float)  # apps x [cost, late, dropped, requests, days]


def servers(p):
    """Cost per day is server-minutes per day; one scored day is 1,440 minutes, so /1440 = servers running on average."""
    return p["cost_per_day"] / 1440


def dataset_of(app):
    """The Huawei 2023 trace an app comes from, and that it is a validation app (data metadata, names only)."""
    for k in HUAWEI:
        meta = json.loads((REPO / f"data/{DATASETS[k]}.json").read_text())
        if app in meta["val_apps"]:
            return DATASETS[k]
    raise AssertionError(f"{app} is not a Huawei 2023 validation app")


def example(evals, runs):
    """One app, one boot delay: HPA's curve at 76 targets, the 15 agents, and each agent's score at the same cost."""
    shared = {t: evals[(PANEL, BOOT, t)] for t in ev.TARGETS}
    curve = [ev.point(shared[t][APP]) for t in ev.TARGETS]
    key = f"{PANEL}/boot-{BOOT}"
    agents = []
    for r in runs:
        p = ev.point(r[key]["apps"][APP])
        agents.append({"penalty": r["penalty"], "seed": r["seed"], "servers": servers(p), "late": p["late_pct"],
                       "score": ev.change(p, curve)})
    six = [ev.point(shared[t][APP]) for t in SIX]
    best = min(agents, key=lambda a: a["score"])
    worst = max(agents, key=lambda a: a["score"])
    bp = ev.point(runs[agents.index(best)][key]["apps"][APP])
    hpa_late = ev.rule_late_at(bp["cost_per_day"], [curve])
    hpa_late_six = ev.rule_late_at(bp["cost_per_day"], [six])
    assert np.isclose(100 * (bp["late_pct"] / hpa_late - 1), best["score"])
    # the bracketing targets on each curve at the agent's cost (the straight line the reading uses)
    def bracket(pts, targets):
        for (t0, p0), (t1, p1) in zip(zip(targets, pts), zip(targets[1:], pts[1:])):
            lo, hi = sorted((p0["cost_per_day"], p1["cost_per_day"]))
            if lo <= bp["cost_per_day"] <= hi:
                return [t0, t1]
    out = {
        "panel": PANEL, "boot": BOOT, "app": APP, "dataset": dataset_of(APP),
        "targets": [len(ev.TARGETS), ev.TARGETS[0], ev.TARGETS[-1]],
        "curve": [[t, round(servers(p), 4), round(p["late_pct"], 4)] for t, p in zip(ev.TARGETS, curve)],
        "agents": [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in a.items()} for a in agents],
        "clearest": {"penalty": best["penalty"], "seed": best["seed"], "servers": round(best["servers"], 4),
                     "late": round(best["late"], 4), "hpa_late": round(hpa_late, 4), "score": round(best["score"], 4),
                     "hpa_late_six": round(hpa_late_six, 4),
                     "score_six": round(100 * (bp["late_pct"] / hpa_late_six - 1), 4),
                     "bracket_76": bracket(curve, ev.TARGETS), "bracket_six": bracket(six, SIX)},
        "worst": {"penalty": worst["penalty"], "seed": worst["seed"], "score": round(worst["score"], 4)},
        "better": int(sum(a["score"] < 0 for a in agents)),
        "hpa_points": {str(t): [round(servers(curve[ev.TARGETS.index(t)]), 4), round(curve[ev.TARGETS.index(t)]["late_pct"], 4)]
                       for t in (0.2, 0.5, 0.7, 0.95)},
        "six": SIX,
    }
    # the trade-off (B01, B02): on this app every higher target runs fewer servers and leaves at least as many requests late
    assert all(q["cost_per_day"] < p["cost_per_day"] and q["late_pct"] >= p["late_pct"] for p, q in zip(curve, curve[1:]))
    out["tradeoff_monotone"] = True
    # the 6-target line always lies on or above the 76-target curve between the six points (the curve bends below it)
    for t in ev.TARGETS:
        if SIX[0] <= t <= SIX[-1]:
            p = curve[ev.TARGETS.index(t)]
            assert ev.rule_late_at(p["cost_per_day"], [six]) >= p["late_pct"] - 1e-9, t
    return out


def scoring(evals, runs):
    """The project-level scores on Huawei 2023 validation, the old way and the new way, from the same HPA runs."""
    saved = json.loads(VAL_FILE.read_text())
    old = json.loads(sh("git", "show", f"{BEFORE}:results/evaluate-val.json"))
    nine = [r for r in runs if r["penalty"] in (0.03, 0.1, 0.3)]   # the 3 late penalties of the earlier 9 runs
    out = {"before": [], "now": [], "now_ci95": [], "pooled_76_15": [], "steps": {}}
    for b in BOOTS:
        shared = {t: evals[(PANEL, b, t)] for t in ev.TARGETS}
        apps = sorted(shared[ev.TARGETS[0]])
        key = f"{PANEL}/boot-{b}"

        def per_run(r, targets):
            ra = arrays(r[key]["apps"], apps)
            return float(np.nanmedian([ev.change(ev.point(ra[i]), [ev.point(arrays(shared[t], apps)[i]) for t in targets])
                                       for i in range(len(apps))]))

        def pooled(r, targets):
            return ev.change(ev.point(arrays(r[key]["apps"], apps).sum(0)),
                             [ev.point(arrays(shared[t], apps).sum(0)) for t in targets])

        steps = {"pooled, 6 targets, 9 runs": ev.iqm([pooled(r, SIX) for r in nine]),
                 "pooled, 76 targets, 9 runs": ev.iqm([pooled(r, ev.TARGETS) for r in nine]),
                 "per app, 76 targets, 9 runs": ev.iqm([per_run(r, ev.TARGETS) for r in nine]),
                 "per app, 76 targets, 15 runs": ev.iqm([per_run(r, ev.TARGETS) for r in runs])}
        out["steps"][f"boot-{b}"] = {k: round(v, 4) for k, v in steps.items()}
        # old: the committed results (pooled, one target for every app, 6 targets, 9 runs) are reproduced exactly
        o = old[f"ppo-rebuild-all-3pen/{key}"]["shared"]
        assert np.isclose(o["iqm_pct"], steps["pooled, 6 targets, 9 runs"]), (b, o["iqm_pct"])
        # new: the main score in the validation results file is reproduced exactly (column 0: all apps, no resampling)
        m = saved[f"{RUNS}/{key}"]
        assert np.isclose(m["main"]["iqm_pct"], steps["per app, 76 targets, 15 runs"]), (b, m["main"]["iqm_pct"])
        assert np.isclose(m["pooled shared"]["iqm_pct"], ev.iqm([pooled(r, ev.TARGETS) for r in runs])), b
        out["before"].append(round(o["iqm_pct"], 1))
        out["now"].append(round(m["main"]["iqm_pct"], 1))
        out["now_ci95"].append([round(c, 1) for c in m["main"]["ci95"]])
        out["pooled_76_15"].append(round(m["pooled shared"]["iqm_pct"], 1))
        if b == BOOT:
            scores = [per_run(r, ev.TARGETS) for r in runs]
            out["runs_boot3"] = {"scores": [{"penalty": r["penalty"], "seed": r["seed"], "score": round(s, 4)}
                                            for r, s in zip(runs, scores)],
                                 "min": round(min(scores), 1), "max": round(max(scores), 1),
                                 "iqm": round(ev.iqm(scores), 1), "kept": len(scores) - 2 * (len(scores) // 4)}
            req = arrays(shared[ev.TARGETS[0]], apps)[:, 3]
            # requests are the input: the same for every target and boot delay
            assert all(np.allclose(arrays(evals[(PANEL, bb, t)], apps)[:, 3], req) for bb in BOOTS for t in ev.TARGETS)
            share = 100 * req / req.sum()
            order = np.argsort(-share)
            out["requests"] = {"apps": [apps[i] for i in order], "share_pct": [round(float(share[i]), 2) for i in order],
                               "top3_share": round(float(share[order[:3]].sum()), 1)}
    out["passes"] = {f"boot-{b}": saved[f"{RUNS}/{PANEL}/boot-{b}"]["main"]["passes"] for b in BOOTS}
    out["old_ci95"] = [[round(c, 1) for c in old[f"ppo-rebuild-all-3pen/{PANEL}/boot-{b}"]["shared"]["ci95"]] for b in BOOTS]
    prior = PRIOR_README.read_text()
    assert "| Huawei 2023 | -12.7% | -12.4% | -9.8% |" in prior, "the previously reported numbers changed"
    assert "| Huawei 2023 | -12.7% (-20.4 to -7.5) | -12.4% (-22.0 to -6.8) | -9.8% (-16.8 to -4.6) |" in \
        sh("git", "show", f"{BEFORE}:README.md")
    return out


def code_facts():
    """The scoring rules as the code states them, now and at BEFORE."""
    old_frontier = sh("git", "show", f"{BEFORE}:scripts/frontier.py")
    six = tuple(float(x) for x in re.search(r"^TARGETS = \(([^)]*)\)", old_frontier, re.M).group(1).split(","))
    old_eval = sh("git", "show", f"{BEFORE}:scripts/evaluate.py")
    assert "from frontier import TARGETS, rule_late_at" in old_eval   # the committed scoring used those 6 targets
    assert "pooled" not in old_eval and "nanmedian" not in old_eval     # and added the apps together
    src = (REPO / "scripts/evaluate.py").read_text()
    assert "TARGETS = tuple(round(0.2 + 0.01 * i, 2) for i in range(76))  # HPA's targets, 20% to 95%" in src
    assert "median over apps gives one number per run, so a few large apps cannot decide it" in src
    assert "k = len(v) // 4" in src and "v[k:len(v) - k].mean()" in src
    readme = (REPO / "README.md").read_text()
    assert "Those comparisons used HPA at 6 targets and pooled the apps, which flattered the agent" in readme
    assert "Plain PPO, all 15 runs (5 late penalties × 3 seeds)" in readme
    return six


def crosscheck(ex, ref_path):
    """Against an earlier computation of the same panel (optional): curves, agents and per-app scores."""
    ref = json.loads(Path(ref_path).read_text())[f"{PANEL}/boot-{BOOT}"]
    d_curve = max(max(abs(c[1] * 1440 - r["cost_per_day"]), abs(c[2] - r["late_pct"]))
                  for c, r in zip(ex["curve"], ref["curves"][APP]))
    d_agent = max(max(abs(a["servers"] * 1440 - r["cost_per_day"]), abs(a["late"] - r["late_pct"]))
                  for a, r in zip(ex["agents"], ref["agents"][APP]))
    d_score = max(abs(a["score"] - s) for a, s in zip(ex["agents"], ref["per_app"][APP]))
    assert d_curve < 0.1 and d_agent < 0.1 and d_score < 1e-3, (d_curve, d_agent, d_score)
    return {"file": Path(ref_path).name, "max_abs_diff_curve": d_curve, "max_abs_diff_agents": d_agent,
            "max_abs_diff_scores": d_score}


def inputs():
    files = ["README.md", "scripts/evaluate.py", "src/rl_autoscaler/data.py", "src/rl_autoscaler/env.py",
             "src/rl_autoscaler/policies.py", "src/rl_autoscaler/train.py", str(VAL_FILE.relative_to(REPO))]
    files += [f"data/{DATASETS[k]}{ext}" for k in (*HUAWEI, "huawei-private-cost") for ext in (".json", ".csv.gz")]
    files += sorted(str(p.relative_to(REPO)) for p in (REPO / "results" / RUNS).glob("*.json")
                    if not p.name.endswith(".test.json"))
    return {f: sha(REPO / f) for f in files}


def rounded(x, nd=1):
    return round(x + 0.0, nd)


if __name__ == "__main__":
    head = sh("git", "rev-parse", "--short", "HEAD").strip()
    assert head == SOURCE_COMMIT, f"rl-autoscaler HEAD is {head!r}, expected {SOURCE_COMMIT}"
    status_before = sh("git", "status", "--porcelain")
    assert not status_before, f"rl-autoscaler is not a clean checkout: {status_before.splitlines()[:5]}"
    assert sh("git", "rev-parse", "--short", "HEAD~1").strip() == BEFORE
    SIX = code_facts()
    runs = ev.load_runs(REPO / "results" / RUNS, False)
    evals = hpa_evals()
    ex = example(evals, runs)
    S = scoring(evals, runs)
    c = ex["clearest"]
    got = {
        "targets": ex["targets"], "agents": len(ex["agents"]),
        "penalties": sorted({r["penalty"] for r in runs}), "seeds": sorted({r["seed"] for r in runs}),
        "clearest": {"score": rounded(c["score"]), "servers": rounded(c["servers"]), "late": rounded(c["late"], 2),
                     "hpa_late": rounded(c["hpa_late"], 2), "score_six": rounded(c["score_six"]),
                     "hpa_late_six": rounded(c["hpa_late_six"], 2)},
        "app_range": [rounded(c["score"]), rounded(ex["worst"]["score"])],
        "hpa_points": {k: [rounded(v[0]), rounded(v[1])] for k, v in ex["hpa_points"].items()},
        "six": list(SIX), "top3_share": S["requests"]["top3_share"], "apps": len(S["requests"]["apps"]),
        "runs_boot3": {k: S["runs_boot3"][k] for k in ("min", "max", "iqm")},
        "before": S["before"], "now": S["now"],
        "words": {"now": [round(min(-x for x in S["now"])), round(max(-x for x in S["now"]))],
                  "before": [round(min(-x for x in S["before"])), round(max(-x for x in S["before"]))]},
    }
    diff = {k: (got[k], v) for k, v in EXPECTED.items() if got[k] != v}
    assert not diff, f"STOP: computed numbers differ from the expected ones (computed, expected): {diff}"
    assert len(runs) == 15 and all(x < 0 for x in S["now"]) and all(x < 0 for x in S["before"])
    evidence = {"source": f"rl-autoscaler @ {SOURCE_COMMIT} (clean checkout; earlier scoring from {BEFORE}); Huawei "
                          "Cloud traces 2023 (CC BY 4.0)", "example": ex, "scoring": S}
    record = {**evidence, "source_state": {"commit": SOURCE_COMMIT, "commit_full": sh("git", "rev-parse", "HEAD").strip(),
                                           "clean": True, "before_commit": BEFORE},
              "inputs_sha256": inputs()}
    if len(sys.argv) > 1:
        record["crosscheck"] = crosscheck(ex, sys.argv[1])
    assert sh("git", "status", "--porcelain") == status_before, "the repo changed during the run"
    (HERE / "evidence.json").write_text(json.dumps(record, indent=1))
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(evidence, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for scenes in (HERE.parent / "scenes.py", HERE.parent / "vertical" / "scenes.py"):
        if scenes.exists():
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, scenes.read_text(), flags=re.S))
    print("example", {k: ex[k] for k in ("app", "boot", "targets", "clearest", "worst", "better", "hpa_points")})
    print("scoring before/now", S["before"], S["now"], "ci95 now", S["now_ci95"], "pooled 76/15", S["pooled_76_15"])
    print("steps", json.dumps(S["steps"]))
    print("runs boot 3", {k: S["runs_boot3"][k] for k in ("min", "max", "iqm", "kept")}, "requests", S["requests"])
    print("crosscheck", record.get("crosscheck"), "| inputs hashed:", len(record["inputs_sha256"]))
