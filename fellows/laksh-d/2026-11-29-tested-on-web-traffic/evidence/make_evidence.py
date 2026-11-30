"""Compute every number and curve the video shows, from lakshdhamija/rl-autoscaler.

Run inside the rl-autoscaler venv, from the repo (the raw-log paths are relative to it):
  cd rl-autoscaler && PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
Records the repo commit (and refuses to run on uncommitted changes) and the SHA-256 of every input file.
Reads results/new-domains.json, results/stress-hpa.json, results/ppo-hpa/*.json, data/*.json, the processed traces
and the raw Saskatchewan and BurstGPT logs in data/raw (gitignored; the processed traces are committed); writes
nothing inside the repo. Writes evidence.json next to this file and embeds it into ../scenes.py between the
EVIDENCE markers. Every number the video speaks or shows is asserted against EXPECT below: if one differs, the
script stops with the difference instead of writing anything.
"""

import gzip
import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import new_domains as nd
import prepare_new_domains as prep
from frontier import rule_late_at
from rl_autoscaler.data import HUAWEI, episodes, load
from rl_autoscaler.env import ClusterConfig
from rl_autoscaler.train import HEADROOM_TARGETS, WEEKLY

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "code" / "rl-autoscaler"
PANELS = ("nasa", "nasa-after-gaps", "clarknet")
GROUPS = {"normal": "PPO", "misleading": "PPO, trained with misleading history"}
OLD_PANELS = ("huawei/test_apps", "huawei/test_days", "azure/test_days", "azure/test_apps")

# The numbers the brief states. better: runs better than HPA at equal cost, (normal history, misleading history).
EXPECT = {
    "better": {"nasa": (2, 1), "nasa-after-gaps": (0, 1), "clarknet": (4, 4)}, "runs": 15,
    "test_days": {"nasa": 48, "nasa-after-gaps": 7, "clarknet": 7},
    "trace_days": {"nasa": 62, "clarknet": 14}, "mean": {"nasa": 38.8, "clarknet": 165.1},
    "gap_days": list(range(28, 35)), "after_gap_days": list(range(35, 42)), "history_days": 7,
    "burstiness": {"nasa": 0.311, "clarknet": 0.221}, "train_median": {"huawei": 0.048, "azure": 0.065},
    "times_burstier": (3, 6),
    "serverless": {"huawei/test_apps": 15, "huawei/test_days": 15, "azure/test_days": 15, "azure/test_apps": 8}, "serverless_better": 53,
    "min_mean": 16, "noise_at_min": 0.25, "usask_mean": 7.8, "burstgpt_gap": (93, 113), "burstgpt_first_week": 279, "burstgpt_busiest_over": 100_000,
    "targets": [0.4, 0.5, 0.6, 0.7, 0.8, 0.9], "max_servers": 50, "pytest": 13,
}
INPUTS = ["results/new-domains.json", "results/stress-hpa.json", "data/nasa1995_http.json", "data/nasa1995_http.csv.gz",
          "data/clarknet1995_http.json", "data/clarknet1995_http.csv.gz", "scripts/new_domains.py",
          "scripts/prepare_new_domains.py", "src/rl_autoscaler/data.py"]


def check(name, got, want):
    if got != want:
        sys.exit(f"STOP: {name}: computed {got!r}, the brief says {want!r}")


def rel(run, hpa):
    """% change in late requests against HPA at this run's own cost (frontier.rule_late_at, linear between targets)."""
    ref = rule_late_at(run["cost_per_day"], [hpa])
    return None if ref is None else 100 * (run["late_pct"] / ref - 1)


def burstiness(served):
    """Mean absolute minute-to-minute change over mean load, on the concatenated served days."""
    x = np.concatenate(served)
    return float(np.abs(np.diff(x)).mean() / x.mean())


def zero_runs(x, min_len):
    """(first, last) index of every run of zeros at least min_len long."""
    z = np.concatenate([[0], (x == 0).astype(int), [0]])
    edges = np.flatnonzero(np.diff(z))
    return [(int(a), int(b) - 1) for a, b in zip(edges[::2], edges[1::2]) if b - a >= min_len]


if __name__ == "__main__":
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, check=True).stdout.strip()
    commit, subject = git("rev-parse", "--short", "HEAD"), git("log", "-1", "--format=%s")
    dirty = git("status", "--porcelain", "--", "results", "data", "scripts", "src", "tests")
    assert not dirty, f"uncommitted changes in the repo, the evidence would not match {commit}:\n{dirty}"
    sha = {p: hashlib.sha256((REPO / p).read_bytes()).hexdigest() for p in INPUTS}

    # ---- the new test: the same 30 agents on the web-server logs (results/new-domains.json)
    nd_out = json.loads((REPO / "results" / "new-domains.json").read_text())
    models = {p.stem: json.loads(p.read_text()) for p in sorted((REPO / "results" / "ppo-hpa").glob("*.json"))}
    check("agents", len(models), 30)
    check("HPA targets", list(HEADROOM_TARGETS), EXPECT["targets"])
    curves, points, score, days = {}, {}, {}, {}
    for p in PANELS:
        o = nd_out[p]
        days[p] = o["days"]
        check(f"{p} test days", days[p], EXPECT["test_days"][p])
        check(f"{p} test days (recounted from the traces)", len(nd.traces(p)), days[p])
        hpa = o["hpa"]
        check(f"{p} HPA points", len(hpa), len(EXPECT["targets"]))
        curves[p] = [[round(h["cost_per_day"]), round(h["late_pct"], 3)] for h in hpa]
        points[p], score[p] = {}, {}
        seen = set()
        for v, g in GROUPS.items():
            grp = o["groups"][g]
            vs = [rel(r, hpa) for r in grp["runs"].values()]
            assert None not in vs, (p, v)
            assert np.allclose(sorted(vs), sorted(grp["vs_hpa_pct"])), (p, v)  # same comparison as new_domains.py
            better = sum(x < 0 for x in vs)
            assert better == grp["better"], (p, v)
            for stem in grp["runs"]:  # each result is one of the 30 trained agents, in the right group
                assert stem in models and bool(models[stem]["bad_days"]) == (v == "misleading"), stem
            seen |= set(grp["runs"])
            score[p][v] = {"better": better, "runs": len(vs), "lo": round(min(vs)), "hi": round(max(vs))}
            points[p][v] = [[round(r["cost_per_day"]), round(r["late_pct"], 3), models[s]["penalty"]] for s, r in grp["runs"].items()]
        check(f"{p} agents tested", seen, set(models))
        check(f"{p} runs better than HPA (normal, misleading)", (score[p]["normal"]["better"], score[p]["misleading"]["better"]),
              EXPECT["better"][p])
        check(f"{p} runs per type", (score[p]["normal"]["runs"], score[p]["misleading"]["runs"]), (EXPECT["runs"],) * 2)

    # ---- the two web logs: size, mean rate, the log gaps and the days each panel serves
    logs = {}
    for d in ("nasa", "clarknet"):
        apps, meta = load(d)
        (name, x), = apps.items()
        logs[d] = {"days": len(x) // 1440, "mean": round(float(x.mean()), 1), "test_days": meta["test_days"],
                   "history_days": meta["train_days"]}
        check(f"{d} trace days", logs[d]["days"], EXPECT["trace_days"][d])
        check(f"{d} mean requests per minute", logs[d]["mean"], EXPECT["mean"][d])
        check(f"{d} history days, tested days", (meta["train_days"], meta["test_days"]), ([1, 7], [8, logs[d]["days"]]))
        assert meta["train_apps"] == [], d  # test only: never trained on
    check("history days the agent sees", WEEKLY.history_days, EXPECT["history_days"])
    check("NASA days skipped (gap_days)", load("nasa")[1]["gap_days"], EXPECT["gap_days"])
    served = {p: [int(n.rsplit(" ", 1)[1]) for n, _ in episodes("test_apps", nd.PANELS[p][0], 7) if nd.PANELS[p][1](int(n.rsplit(" ", 1)[1]))]
              for p in PANELS}
    check("NASA days tested", served["nasa"], [d for d in range(8, 63) if d not in EXPECT["gap_days"]])
    check("NASA days after the gaps", served["nasa-after-gaps"], EXPECT["after_gap_days"])
    check("ClarkNet days tested", served["clarknet"], list(range(8, 15)))
    nasa_raw = next(iter(load("nasa")[0].values()))
    start = date(1995, 7, 1)
    stamp = lambda m: f"{(start + timedelta(days=m // 1440)).strftime('%d %b')} {m % 1440 // 60:02d}:{m % 60:02d}"
    gaps = [(stamp(a), stamp(b)) for a, b in zero_runs(nasa_raw, 6 * 60)]  # no request for 6 hours or more
    check("NASA log gaps (first and last empty minute)", gaps, [("28 Jul 13:33", "31 Jul 23:59"), ("01 Aug 14:53", "03 Aug 04:35")])

    # ---- why: burstiness of the web logs against the training apps (served days only)
    web_b = {d: round(burstiness([t[7 * 1440:] for t in nd.traces(d)]), 3) for d in ("nasa", "clarknet")}
    check("web-log burstiness", web_b, EXPECT["burstiness"])
    def per_app(data):
        g = defaultdict(list)
        for name, t in episodes("train", data, 7):
            g[name.split(" day ")[0]].append(t[7 * 1440:])
        return [burstiness(v) for v in g.values()]
    tr = {"huawei": per_app(HUAWEI), "azure": per_app("azure")}
    med = {k: round(float(np.median(v)), 3) for k, v in tr.items()}
    check("training-app median burstiness", med, EXPECT["train_median"])
    ratios = sorted(web_b[w] / med[t] for w in web_b for t in med)
    check("times burstier (rounded, lowest and highest)", (round(ratios[0]), round(ratios[-1])), EXPECT["times_burstier"])
    # counting noise: a Poisson count with mean m changes by about 2*sqrt(m/pi) a minute, so its burstiness floor is
    # 2/sqrt(pi*m), from each served day's own mean rate. It is "part of it": above zero, below the measured value.
    floor = {}
    for d in ("nasa", "clarknet"):
        raw = next(iter(load(d)[0].values()))
        m = np.array([raw[(k - 1) * 1440:k * 1440].mean() for k in served[d]])
        floor[d] = round(float(np.mean(2 / np.sqrt(np.pi * m))), 3)
        assert 0 < floor[d] < web_b[d], (d, floor[d], web_b[d])
    c = ClusterConfig()
    check("servers in the simulated cluster", c.max_servers, EXPECT["max_servers"])

    # ---- the traces that did not qualify
    check("minimum mean rate (prepare_new_domains.MIN_MEAN)", prep.MIN_MEAN, EXPECT["min_mean"])
    check("counting noise at that rate, 1/sqrt(mean)", 1 / np.sqrt(prep.MIN_MEAN), EXPECT["noise_at_min"])
    usask = "usask-http/usask_access_log.gz"
    with gzip.open(prep.RAW / usask, "rb") as fh:
        d0, mon, y = prep.CLF_TIME.search(next(fh)).groups()[:3]
    counts = prep.clf_minutes([usask], date(int(y), prep.MONTHS[mon.decode()], int(d0)))
    usask_days = int(np.flatnonzero(counts).max() // 1440) + 1  # same span rule as prepare_new_domains.write
    usask_mean = round(float(counts[:usask_days * 1440].mean()), 1)
    check("Saskatchewan mean requests per minute", usask_mean, EXPECT["usask_mean"])
    files = sorted((prep.RAW / "burstgpt").glob("BurstGPT_*.csv"))[:2]  # days 1-121; BurstGPT_3 starts on day 226
    bg = pd.concat([pd.read_csv(f, usecols=["Timestamp", "Model", "Log Type"]) for f in files])
    bg = bg[(bg["Model"] == "ChatGPT") & (bg["Log Type"] == "API log")]
    per_day = np.bincount((bg["Timestamp"].to_numpy() // 86400).astype(int), minlength=121)
    bg_gap = max(zero_runs(per_day, 7), key=lambda r: r[1] - r[0])
    check("BurstGPT ChatGPT API: longest run of days with no requests (1-based)", (bg_gap[0] + 1, bg_gap[1] + 1), EXPECT["burstgpt_gap"])
    first_week, mean_day = int(per_day[:7].sum()), float(per_day.mean())
    check("BurstGPT requests in the first week", first_week, EXPECT["burstgpt_first_week"])
    assert first_week < 0.01 * mean_day, (first_week, mean_day)  # "almost empty": the whole week under 1% of a mean day
    day_min, day_max = int(per_day.min()), int(per_day.max())  # "days from 0 to over 100,000 requests"
    check("BurstGPT quietest day", day_min, 0)
    assert day_max > EXPECT["burstgpt_busiest_over"], day_max

    # ---- previously: the same agents on the serverless test sets (results/stress-hpa.json, scenario "normal")
    stress = json.loads((REPO / "results" / "stress-hpa.json").read_text())
    normal = {r["panel"]: r for r in stress if r["scenario"] == "normal"}
    old = {}
    for q in OLD_PANELS:
        vs = [rel(r[q], normal[q]["hpa"]) for s, r in models.items() if not r["bad_days"]]
        assert None not in vs and len(vs) == 15, q
        for s, r in models.items():
            b = normal[q]["ppo"][s]
            assert abs(r[q]["cost_per_day"] - b["cost_per_day"]) < 1e-6 and abs(r[q]["late_pct"] - b["late_pct"]) < 1e-9, (s, q)
        old[q] = sum(x < 0 for x in vs)
    check("serverless runs better, per test set (normal history)", old, EXPECT["serverless"])
    check("serverless runs better of 60", sum(old.values()), EXPECT["serverless_better"])

    pytest = (HERE / "pytest_stdout.txt").read_text()
    m = re.search(r"(\d+) passed", pytest)
    check("pytest", (int(m.group(1)) if m else None, " failed" in pytest), (EXPECT["pytest"], False))

    evidence = {
        "source": f"lakshdhamija/rl-autoscaler @ {commit}; NASA and ClarkNet web logs 1995 (Internet Traffic Archive, freely redistributable)",
        "repo": "https://github.com/lakshdhamija/rl-autoscaler", "commit": commit, "commit_subject": subject, "input_sha256": sha,
        "panels": list(PANELS), "titles": {p: nd_out[p]["title"] for p in PANELS}, "days": days, "served_days": served,
        "curves": curves, "points": points, "score": score,
        "logs": logs, "gap_days": EXPECT["gap_days"], "after_gap_days": EXPECT["after_gap_days"], "nasa_gaps": gaps,
        "burstiness": {"web": web_b, "train_median": med, "train_apps": {k: len(v) for k, v in tr.items()},
                       "ratios": [round(r, 2) for r in ratios], "noise_floor": floor},
        "cluster": {"max_servers": c.max_servers, "capacity": c.capacity_per_server, "boot": c.boot_delay},
        "rejected": {"min_mean": prep.MIN_MEAN, "noise_at_min_pct": round(100 / np.sqrt(prep.MIN_MEAN)),
                     "usask_mean": usask_mean, "usask_days": usask_days,
                     "burstgpt": {"log": "ChatGPT API, days 1-121", "first_week_requests": first_week,
                                  "mean_requests_per_day": round(mean_day), "empty_days": [bg_gap[0] + 1, bg_gap[1] + 1],
                                  "empty_weeks": (bg_gap[1] - bg_gap[0] + 1) // 7, "min_day_requests": day_min,
                                  "max_day_requests": day_max, "busiest_over": EXPECT["burstgpt_busiest_over"]}},
        "serverless": {"per_panel": old, "better": sum(old.values()), "runs": 60},
        "targets": EXPECT["targets"], "pytest": f"{m.group(1)} passed",
    }
    (HERE / "evidence.json").write_text(json.dumps(evidence, indent=1))
    scenes = HERE.parent / "scenes.py"
    if scenes.exists():
        block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
                json.dumps(evidence, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
        text = scenes.read_text()
        if "# >>> EVIDENCE" in text:
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, text, flags=re.S))
    print(json.dumps({k: evidence[k] for k in ("score", "days", "logs", "nasa_gaps", "burstiness", "rejected", "serverless")}, indent=1))
    print(f"rl-autoscaler @ {commit} ({subject}); every expected number matches")
