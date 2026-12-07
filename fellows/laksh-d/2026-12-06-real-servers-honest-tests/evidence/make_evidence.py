"""Compute every number and curve the video shows, from the rl-autoscaler working tree.

Run inside the rl-autoscaler venv, from the repo (paths are relative to it):
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
The work of 30 Nov to 6 Dec was first checked uncommitted (source "PENDING", on top of 67df2c1), with
the SHA-256 of every input file; re-run this at the commit and check that the hashes are unchanged.
Validation only: it never opens a *.test.json, never scores a test set, never touches results/test-log.tsv (it only
checks that neither exists, so the test sets are still unscored). It reads results/calibrated.json and the runs in
results/ppo-calibrated (the earlier data selection, before the rebuild), results/evaluate-val.json with the plain PPO and
RecurrentPPO run folders it was made from, data/*.json and the processed traces, and the Huawei 2025 cold start trace (Region 2) in data/raw. It
runs HPA itself on the validation apps (scripts/evaluate.py's own functions); nothing is trained. Writes nothing inside the repo: evidence.json next to this
file, embedded into ../scenes.py between the EVIDENCE markers. Every number the video speaks or shows is asserted
against EXPECT below, and every phrase the beat sheet uses for them is checked: on any difference it stops.
"""

import hashlib
import inspect
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

import evaluate as ev
from frontier import TARGETS, rule_late_at
from rl_autoscaler import train as tr
from rl_autoscaler.data import load
from rl_autoscaler.env import AutoscaleEnv
from rl_autoscaler.policies import ThresholdPolicy

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "code" / "rl-autoscaler"
RES = REPO / "results"
BOOTS = (0, 3, 6)
NAMES = {"azure/val": "Azure", "huawei/val": "Huawei 2023", "huawei2025/val": "Huawei 2025"}
PLAIN, PLAIN3 = "ppo-rebuild-all", "ppo-rebuild-all-3pen"   # plain PPO; the 3-penalty subset evaluate-val.json holds
RPPO = "rppo-rebuild-all"   # in evaluate-val.json too; replayed only so the random draws keep their order (not shown)

# The numbers the brief states (rounded as the video shows them).
EXPECT = {
    "train_boots": (0, 1, 2, 4, 6), "test_only_boots": [3, 5], "all_boots": tuple(range(7)),
    "coldstarts": {"n_million": 2.07, "median_s": 0.8, "within_15s_pct": 99}, "vm_s": (56, 124),
    "cost_cap": (0.2, 5.0),
    "calibrated_median_pct": {   # median change in late requests vs HPA at the same cost, normal-history runs, boots 0-6
        "azure/test_days": [-21, -18, -16, -16, -14, -12, -9], "huawei/test_days": [-9, -10, -10, -10, -9, -9, -9],
        "huawei/test_apps": [-13, -12, -11, -10, -8, -6, -4], "azure/test_apps": [-11, -9, -4, -2, 0, 2, 4]},
    "datasets": {"azure": (35, 12, 20, 67), "huawei2023": (26, 8, 15, 49), "huawei2025": (22, 7, 12, 41)},
    "huawei2025_days": 31, "min_mean": 100, "old_min_mean": 500, "old_counts": (19, 34),
    "samples": 1000,
    # results/evaluate-val.json, plain PPO (3 penalties x 3 seeds) vs HPA with one shared target, at boots 0/3/6
    "val": {"huawei/val": {"iqm": [-12.7, -12.4, -9.8], "better": [9, 9, 8]},
            "azure/val": {"iqm": [-0.3, 2.4, 2.6], "better": [6, 0, 1]},
            "huawei2025/val": {"iqm": [3.5, 5.1, 3.8], "better": [4, 4, 4]}},
    "huawei2025_boot3_ci": [1.5, 24.8], "fewer_pct": (10, 13), "runs": 9,
    "pytest": 29,
}


def check(name, got, want):
    if got != want:
        sys.exit(f"STOP: {name}: computed {got!r}, the brief says {want!r}")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def runs(folder, penalties=None):
    """The validation scores of a folder's runs (scripts/evaluate.py load_runs: {name}.json plus {name}.more.json)."""
    out = ev.load_runs(RES / folder, False)
    return [r for r in out if penalties is None or r["penalty"] in penalties]


def compare(group, panel, boot, hpa, rng):
    """scripts/evaluate.py compare(), shared target only: the per-app curve is left out of the video, so the shared
    curves stand in for it (the random draws, and so the ranges, do not depend on it)."""
    shared = {t: hpa[(panel, boot, t)] for t in TARGETS}
    apps = sorted(shared[TARGETS[0]])
    res = ev.compare([r[f"{panel}/boot-{boot}"]["apps"] for r in group], shared, [shared[t] for t in TARGETS], apps, rng)
    s = res["shared"]
    return {"iqm": s["iqm_pct"], "ci": s["ci95"], "better": s["runs_better"], "runs": s["runs_compared"]}


def readme(pattern, text):
    m = re.search(pattern, text, flags=re.S)
    assert m, f"README no longer says: {pattern}"
    return m.groups()


if __name__ == "__main__":
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, check=True).stdout.strip()
    base, subject = git("rev-parse", "--short", "HEAD"), git("log", "-1", "--format=%s")
    dirty = git("status", "--porcelain", "--", "README.md", "results", "data", "scripts", "src", "tests")
    source = "PENDING" if dirty else base
    assert not list(RES.glob("**/*.test.json")) and not (RES / "test-log.tsv").exists(), "a test set has been scored"
    README = (REPO / "README.md").read_text()

    # ---- 1. measured servers: boot delays (train.CALIBRATED) and their basis
    check("training boot delays", tuple(tr.TRAIN_BOOT_DELAYS), EXPECT["train_boots"])
    check("boot delays scored", tuple(tr.TEST_BOOT_DELAYS), EXPECT["all_boots"])
    check("boot delays never trained on", sorted(set(tr.TEST_BOOT_DELAYS) - set(tr.TRAIN_BOOT_DELAYS)), EXPECT["test_only_boots"])
    check("CALIBRATED draws from the training delays", tuple(tr.CALIBRATED.boot_delays), EXPECT["train_boots"])
    trace = (np.full(8 * 1440, 3000.0), np.full(8 * 1440, 1.5))
    env = AutoscaleEnv(trace, tr.CALIBRATED)
    seen = set()
    for s in range(40):   # each episode draws its delay; the observation carries it (boot delay / 10)
        obs, _ = env.reset(seed=s)
        assert np.isclose(obs[-1], env.boot_delay / 10), s
        seen.add(env.boot_delay)
    check("delays drawn over 40 episodes", tuple(sorted(seen)), EXPECT["train_boots"])
    check("one more input when the delay varies",
          AutoscaleEnv(trace, tr.CALIBRATED).observation_space.shape[0] - AutoscaleEnv(trace, tr.WEEKLY).observation_space.shape[0], 1)
    cold = sorted((REPO / "data/raw/huawei2025/coldstarts/R2").glob("day_*.csv"))
    x = np.concatenate([pd.read_csv(f, usecols=["totalCost_cold_start"])["totalCost_cold_start"].to_numpy() for f in cold])
    coldstarts = {"n": int(len(x)), "days": len(cold), "median_s": float(np.median(x)), "p99_s": float(np.percentile(x, 99)),
                  "within_15s_pct": float(100 * (x <= 15).mean())}
    check("cold starts in Region 2 (millions)", round(coldstarts["n"] / 1e6, 2), EXPECT["coldstarts"]["n_million"])
    check("cold start median (s)", round(coldstarts["median_s"], 1), EXPECT["coldstarts"]["median_s"])
    check("cold starts within 15 s (%)", round(coldstarts["within_15s_pct"]), EXPECT["coldstarts"]["within_15s_pct"])
    r = readme(r"pods start in ([\d.]+) s at the median and within (\d+) s for (\d+)% of ([\d.]+) million cold starts in Region 2", README)
    check("README cold start wording", r, ("0.8", "15", "99", "2.07"))
    vm = readme(r"Linux VMs take about (\d+) s \(AWS\) to (\d+) s \(GCP\) on average", README)
    check("VM start-up (Hao et al., IEEE CLOUD 2021, README)", tuple(map(int, vm)), EXPECT["vm_s"])
    assert "Hao et al., An Empirical Analysis of VM Startup Times in Public IaaS Clouds, IEEE CLOUD 2021" in README
    assert "Joosen et al., Serverless Cold Starts and Where to Find Them, EuroSys 2025" in README

    # ---- request cost: run time in the minute over the function's median on training days, capped 0.2x-5x
    costs, cmeta = load("huawei-private-cost")
    check("cost rule", "run time / median run time on training days, capped to 0.2-5" in cmeta["rule"], True)
    allc = np.concatenate(list(costs.values()))
    check("cost range", (round(float(allc.min()), 3) >= EXPECT["cost_cap"][0], round(float(allc.max()), 3) <= EXPECT["cost_cap"][1]), (True, True))
    tdays = cmeta["train_days"][1] * 1440
    medians = [float(np.median(costs[a][:tdays])) for a in cmeta["train_apps"]]
    assert np.allclose(medians, 1.0), medians   # 1 = the function's median minute on its training days
    train_cost = np.concatenate([costs[a][:tdays] for a in cmeta["train_apps"]])
    middle90 = [round(float(v), 2) for v in np.percentile(train_cost, [5, 95])]
    spread = {a: float(np.subtract(*np.percentile(costs[a][:tdays], [95, 5]))) for a in cmeta["train_apps"]}
    shown = min(spread, key=lambda a: abs(spread[a] - (middle90[1] - middle90[0])))   # the most typical training function
    days = [costs[shown][(d - 1) * 1440:d * 1440] for d in range(1, cmeta["train_days"][1] + 1)]
    dspread = [float(np.subtract(*np.percentile(d, [95, 5]))) for d in days]
    day = int(np.argsort(dspread)[len(dspread) // 2]) + 1   # its median day by spread
    cost_day = [round(float(v), 3) for v in costs[shown][(day - 1) * 1440:day * 1440]]
    # servers serve work = requests x cost, and HPA reads that load (the env's history), as CPU in production
    env = AutoscaleEnv((np.full(2 * 1440, 1000.0), np.full(2 * 1440, 1.5)), replace(tr.WEEKLY, history_days=1, lastweek_window=0))
    env.reset(seed=0)
    rule = ThresholdPolicy()
    rule.reset()
    env.step(rule.act(env))
    check("HPA reads requests x cost", float(env.history[-1]), 1500.0)
    assert "capped at 0.2x to 5x" in README and "function_delay_minute" in README

    # ---- 2. the calibrated result (results/calibrated.json; runs in results/ppo-calibrated, kind "calibrated", the
    # data before the rebuild, as modal_train.py --rebuild's docstring separates them), normal-history runs
    cal = json.loads((RES / "calibrated.json").read_text())
    crun = [json.loads(p.read_text()) for p in sorted((RES / "ppo-calibrated").glob("*.json"))]
    assert {c["kind"] for c in crun} == {"calibrated"}
    normal = [c for c in crun if not c["bad_days"]]
    check("calibrated normal-history runs", len(normal), 15)
    calib = {}
    for panel in EXPECT["calibrated_median_pct"]:
        med, better = [], []
        for b in tr.TEST_BOOT_DELAYS:
            curve = [cal[panel][str(b)]["hpa"][str(t)] for t in TARGETS]
            vs = [100 * (c[f"{panel}/boot-{b}"]["late_pct"] / rule_late_at(c[f"{panel}/boot-{b}"]["cost_per_day"], [curve]) - 1) for c in normal]
            g = cal[panel][str(b)]["groups"]["normal history"]
            assert np.allclose(vs, g["vs_hpa_pct"]) and sum(v < 0 for v in vs) == g["better"], (panel, b)
            med.append(float(np.median(vs)))
            better.append(int(sum(v < 0 for v in vs)))
        calib[panel] = {"median": [round(m, 2) for m in med], "better": better}
        check(f"{panel} median change by boot delay", [round(m) for m in med], EXPECT["calibrated_median_pct"][panel])
    for panel in ("azure/test_days", "huawei/test_days"):   # unseen days: ahead of HPA at every delay, untrained ones too
        assert all(m < 0 for m in calib[panel]["median"]) and min(calib[panel]["better"]) >= 12, panel
    a = calib["azure/test_apps"]
    assert all(m < 0 for m in a["median"][:4]) and all(m > 0 for m in a["median"][5:]) and max(a["better"][5:]) < 8   # HPA ahead at 5-6
    assert "HPA is ahead at 5 to 6 minutes" in README

    # ---- 3. honest data: picked on training days only, at least 100 requests a minute; the splits
    data = {}
    for key, parts in (("azure", ("azure",)), ("huawei2023", ("huawei-public", "huawei-private")), ("huawei2025", ("huawei2025",))):
        n = [0, 0, 0]
        for p in parts:
            apps, meta = load(p)
            assert meta["selection"].startswith(("measured on the training days only", "as data/huawei2023_private.json, measured on the training days only")), p
            for i, s in enumerate(("train_apps", "val_apps", "test_apps")):
                n[i] += len(meta[s])
            t1 = meta["train_days"][1] * 1440
            means = [float(apps[a][:t1].mean()) for a in meta["train_apps"] + meta["val_apps"] + meta["test_apps"]]
            assert min(means) >= EXPECT["min_mean"], (p, min(means))   # >= 100 requests a minute, on training days
        data[key] = (*n, sum(n))
        check(f"{key} train/val/test/total", data[key], EXPECT["datasets"][key])
    assert "mean >= 100 requests/minute" in load("azure")[1]["selection"] and "mean >= 100 requests/minute" in load("huawei-private")[1]["selection"]
    h25 = load("huawei2025")
    check("Huawei 2025 days", len(next(iter(h25[0].values()))) // 1440, EXPECT["huawei2025_days"])
    old = readme(r"at least (\d+) per minute, judged on every day: (\d+) Azure apps and (\d+) Huawei functions", README)
    check("earlier selection (README)", (int(old[0]), (int(old[1]), int(old[2]))), (EXPECT["old_min_mean"], EXPECT["old_counts"]))
    old_az = json.loads(git("show", "67df2c1:data/azure2019_http_apps.json"))   # the selection before the rebuild
    check("earlier Azure apps at the last commit", len(old_az["train_apps"]) + len(old_az["test_apps"]), EXPECT["old_counts"][0])
    assert "mean >= 500" in old_az["selection"] and "training days" not in old_az["selection"]
    assert "The Huawei steadiness check looked at every day, including the unseen days" in README
    assert "An app needs at least 100 requests per minute: below that, counting noise is much of its minute-to-minute change" in README

    # ---- protocol: validation for every choice, the test scored once and logged, 1,000 app resamples, IQM
    check("app resamples", ev.SAMPLES, EXPECT["samples"])
    check("IQM is the mean of the middle half", ev.iqm([0, 1, 2, 3, 4, 5, 6, 100]), 3.5)
    assert "np.nanpercentile(stats[1:], [2.5, 97.5])" in inspect.getsource(ev.compare)
    assert "test-log.tsv" in inspect.getsource(ev.main) and "test-log.tsv" in (REPO / "scripts/modal_train.py").read_text()
    assert "Agarwal et al., NeurIPS 2021" in README and "every design choice (late penalty, tuning, algorithm) is made on the validation apps" in README
    assert "groups[rng.integers(len(groups))]" in inspect.getsource(tr.real_traffic)   # each domain drawn equally often
    check("training domains", list(tr.DOMAINS), ["azure", "huawei"])

    # ---- 4. validation results: HPA on the validation apps, then results/evaluate-val.json replayed exactly
    jobs = [(p, b, t) for p in ev.VAL_PANELS for b in BOOTS for t in TARGETS]
    with Pool() as pool:
        hpa = dict(pool.map(ev.hpa_eval, jobs))
    stored = json.loads((RES / "evaluate-val.json").read_text())
    groups = {PLAIN3: runs(PLAIN, {0.03, 0.1, 0.3}), RPPO: runs(RPPO)}
    check("plain PPO runs (3 penalties x 3 seeds)", len(groups[PLAIN3]), EXPECT["runs"])
    rng = np.random.default_rng(0)   # evaluate.py's draws, in its order: panel, boot, folder
    val = defaultdict(dict)
    for panel in ev.VAL_PANELS:
        for b in BOOTS:
            for name, g in groups.items():
                s = compare(g, panel, b, hpa, rng)
                t = stored[f"{name}/{panel}/boot-{b}"]["shared"]
                assert np.isclose(s["iqm"], t["iqm_pct"]) and np.allclose(s["ci"], t["ci95"]) and s["better"] == t["runs_better"], (name, panel, b)
                if name == PLAIN3:
                    val[panel][b] = s
    V = {p: {"iqm": [round(val[p][b]["iqm"], 1) for b in BOOTS], "better": [val[p][b]["better"] for b in BOOTS],
             "ci": [[round(c, 1) for c in val[p][b]["ci"]] for b in BOOTS], "runs": val[p][0]["runs"]} for p in ev.VAL_PANELS}
    for p in ev.VAL_PANELS:
        check(f"{p} IQM change vs shared HPA (boots 0/3/6)", V[p]["iqm"], EXPECT["val"][p]["iqm"])
        check(f"{p} runs better", V[p]["better"], EXPECT["val"][p]["better"])
    h, az, h25v = V["huawei/val"], V["azure/val"], V["huawei2025/val"]
    # the wording: a clear win on Huawei 2023; on Azure and Huawei 2025 "not yet: even, or slightly behind"
    assert all(c[1] < 0 for c in h["ci"]), "Huawei 2023: the whole range below zero"
    check("Huawei 2023: fewer late requests (%)", (round(-max(h["iqm"])), round(-min(h["iqm"]))), EXPECT["fewer_pct"])
    check("Huawei 2023: runs better of 9", (min(h["better"]), max(h["better"])), (8, 9))
    assert all(c[0] <= 0 <= c[1] or abs(c[0]) < 0.5 for c in az["ci"]) and all(-1 < v < 3 for v in az["iqm"]), "Azure: even to slightly behind"
    assert all(0 < v < 6 for v in h25v["iqm"]), "Huawei 2025: slightly behind at every boot"
    check("Huawei 2025 boot 3 range (HPA ahead there)", h25v["ci"][1], EXPECT["huawei2025_boot3_ci"])
    assert h25v["ci"][1][0] > 0 and h25v["ci"][0][0] < 0 < h25v["ci"][0][1] and h25v["ci"][2][0] < 0 < h25v["ci"][2][1]

    # ---- 7. the words: the beat sheet says exactly these numbers, and nothing the brief rules out
    sheet = json.loads((HERE.parent / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    props = {b["beat_id"]: json.dumps(b["shot"].get("remotion", {}).get("props", {}), ensure_ascii=False) for b in sheet["beats"]}
    word = {3: "three", 5: "five", 6: "six", 10: "ten", 13: "thirteen", 48: "forty-eight"}
    lo, hi = EXPECT["fewer_pct"]
    phrases = [
        ("B03", said, "boot delay of zero to six minutes"), ("B03", said, f"{word[3]} and {word[5]} are kept for tests"),
        ("B04", said, f"at every boot delay, even {word[3]} and {word[5]}"), ("B04", said, f"HPA led at {word[5]} and {word[6]} minutes"),
        ("B05", said, "a hundred requests a minute"),
        ("B07", said, f"{word[lo]} to {word[hi]} percent fewer late requests on Huawei twenty twenty-three"),
        ("B07", said, "On Azure and Huawei twenty twenty-five, not yet: even, or slightly behind"),
        ("B00", props, f"Huawei 2023: {lo} to {hi}% fewer late requests"), ("B00", props, "Azure, Huawei 2025: not ahead of HPA yet"),
        ("B09", props, f"Huawei 2023: {lo} to {hi}% fewer late requests."), ("B09", props, "Azure, Huawei 2025: not ahead of HPA yet."),
    ]
    for bid, where, phrase in phrases:
        assert phrase in where[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (HERE.parent / "scenes.py").read_text(), flags=re.S) \
        if (HERE.parent / "scenes.py").exists() else ""
    everything = json.dumps(sheet, ensure_ascii=False) + scenes_src
    for banned in ("NASA", "ClarkNet", "1995", "1998", "Dhamija", "dhamija", "\u2014", "same time yesterday",
                   "Saskatchewan", "BurstGPT", "per-app target", "tuned per app", "Week",
                   "attempt", "Deep Q", "RecurrentPPO", "with memory", "trial search", "DQN"):   # the attempts wait for a later video
        assert banned not in everything, f"STOP: the reel says {banned!r}"
    assert not re.search(r"week (of|\d)|\d+(st|nd|rd|th)? week|week (one|two|three|four|five|six)", everything, flags=re.I), "a week number"
    check("fellow", sheet["metadata"]["fellow"], "Laksh D.")

    pytest = (HERE / "pytest_stdout.txt").read_text()
    m = re.search(r"(\d+) passed", pytest)
    check("pytest", (int(m.group(1)) if m else None, " failed" in pytest), (EXPECT["pytest"], False))

    sources = (["README.md", "results/calibrated.json", "results/evaluate-val.json", "scripts/evaluate.py",
                "scripts/modal_train.py", "scripts/frontier.py", "scripts/calibrated.py", "src/rl_autoscaler/env.py",
                "src/rl_autoscaler/data.py", "src/rl_autoscaler/train.py", "src/rl_autoscaler/policies.py"]
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.json") if not p.name.startswith(("nasa", "clarknet")))
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.csv.gz") if not p.name.startswith(("nasa", "clarknet")))
               + sorted(str(p.relative_to(REPO)) for f in ("ppo-calibrated", PLAIN, RPPO)
                        for p in (RES / f).glob("*.json"))
               + [str(p.relative_to(REPO)) for p in cold])
    evidence = {
        "source": source, "base_commit": base, "base_subject": subject, "uncommitted": len(dirty.splitlines()),
        "input_sha256": {p: sha(REPO / p) for p in sources},
        "boots": {"train": list(tr.TRAIN_BOOT_DELAYS), "test_only": EXPECT["test_only_boots"], "scored": list(tr.TEST_BOOT_DELAYS)},
        "coldstarts": {k: round(v, 3) if isinstance(v, float) else v for k, v in coldstarts.items()}, "vm_s": EXPECT["vm_s"],
        "cost": {"cap": EXPECT["cost_cap"], "middle90": middle90, "shown": shown, "day": day, "series": cost_day},
        "calibrated": calib,
        "datasets": {k: dict(zip(("train", "val", "test", "total"), v)) for k, v in data.items()},
        "huawei2025_days": EXPECT["huawei2025_days"], "min_mean": EXPECT["min_mean"], "old_min_mean": EXPECT["old_min_mean"],
        "samples": ev.SAMPLES,
        "val": {NAMES[p]: V[p] for p in ev.VAL_PANELS}, "val_boots": list(BOOTS),
        "pytest": f"{m.group(1)} passed",
    }
    (HERE / "evidence.json").write_text(json.dumps(evidence, indent=1))
    scenes = HERE.parent / "scenes.py"
    if scenes.exists():
        slim = {k: v for k, v in evidence.items() if k not in ("input_sha256", "base_subject")}
        block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
                json.dumps(slim, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
        text = scenes.read_text()
        if "# >>> EVIDENCE" in text:
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, text, flags=re.S))
    print(json.dumps({k: evidence[k] for k in ("coldstarts", "calibrated", "datasets", "val")}, indent=1))
    print(f"rl-autoscaler @ {source} (base {base}, {evidence['uncommitted']} uncommitted paths); every expected number matches")
