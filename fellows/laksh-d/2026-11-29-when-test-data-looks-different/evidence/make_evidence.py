"""Compute every number the video shows, from lakshdhamija/rl-autoscaler.

Run from the rl-autoscaler checkout, in its venv:
  cd rl-autoscaler && PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
Reads results/stress-hpa.json, results/new-domains.json, results/ppo-hpa/*.json and the processed traces in data/
(no training, no re-run of any test), checks every number against the values the narration was written for, writes
evidence.json next to this file and embeds it into ../scenes.py and ../vertical/scenes.py between the EVIDENCE
markers. Any mismatch stops with an error.
"""

import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

import numpy as np

from frontier import PANELS, rule_late_at
from new_domains import traces
from rl_autoscaler.data import P99_TARGET, episodes, load, scale
from rl_autoscaler.train import HEADROOM_TARGETS, WEEKLY

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "code" / "rl-autoscaler"
SOURCE_COMMIT = "9ce5367"   # "Test the agents on web-server traffic they never saw", 2026-11-29
WEB = {"nasa": "NASA web server, 1995", "clarknet": "ClarkNet web server, 1995"}

# The numbers the narration was written for.
EXPECTED = {"serverless_better": 53, "serverless_runs": 60,
            "web_normal": {"nasa": 2, "clarknet": 4}, "web_misleading": {"nasa": 1, "clarknet": 4},
            "burstiness": {"nasa": 0.311, "clarknet": 0.221, "huawei_median": 0.048, "azure_median": 0.065},
            "mean_rate": {"nasa": 38.8, "clarknet": 165.1}}


def agents():
    """Model stem -> 'normal' or 'misleading' (bad_days in the model's json), in (penalty, seed) order."""
    meta = {p.stem: json.loads(p.read_text()) for p in (REPO / "results/ppo-hpa").glob("*.json")}
    order = sorted(meta, key=lambda m: (meta[m]["penalty"], meta[m]["seed"]))
    return {m: ("misleading" if meta[m].get("bad_days") else "normal") for m in order}


def serverless(group):
    """Normal history (stress.py scenario "normal"): each run against HPA at its own cost, 4 test sets x 15 runs."""
    rows = {r["panel"]: r for r in json.loads((REPO / "results/stress-hpa.json").read_text()) if r["scenario"] == "normal"}
    ag = agents()
    bits = ""
    for p in PANELS:   # panel-major: one row of 15 runs per test set
        for m, g in ag.items():
            if g != group:
                continue
            r = rows[p]["ppo"][m]
            ref = rule_late_at(r["cost_per_day"], [rows[p]["hpa"]])
            assert ref is not None, f"{p} {m}: PPO cost outside HPA's cost range"
            bits += "1" if r["late_pct"] < ref else "0"
    return {"runs": len(bits), "better": bits.count("1"), "bits": bits, "test_sets": list(PANELS.values())}


def web():
    """results/new-domains.json, recomputed: each run against HPA at its own cost (frontier.rule_late_at)."""
    d = json.loads((REPO / "results/new-domains.json").read_text())
    ag = agents()
    names = {"normal": "PPO", "misleading": "PPO, trained with misleading history"}
    out = {}
    for p, title in WEB.items():
        assert d[p]["title"] == title, (p, d[p]["title"])
        o = {"title": title, "days": d[p]["days"]}
        for g, name in names.items():
            grp = d[p]["groups"][name]
            vs, bits = [], ""
            for m in (m for m, a in ag.items() if a == g):
                r = grp["runs"][m]
                ref = rule_late_at(r["cost_per_day"], [d[p]["hpa"]])
                assert ref is not None, f"{p} {m}: PPO cost outside HPA's cost range"
                vs.append(100 * (r["late_pct"] / ref - 1))
                bits += "1" if vs[-1] < 0 else "0"
            assert np.allclose(sorted(vs), sorted(grp["vs_hpa_pct"])) and bits.count("1") == grp["better"], (p, g)
            o[g] = {"runs": len(bits), "better": bits.count("1"), "bits": bits, "vs_pct": [round(v, 1) for v in vs]}
        out[p] = o
    assert d["nasa"]["days"] == 48 and d["clarknet"]["days"] == 7, (d["nasa"]["days"], d["clarknet"]["days"])
    return out


def burst(x):
    """Mean minute-to-minute change over mean load."""
    return float(np.abs(np.diff(x)).mean() / x.mean())


def burstiness():
    served = lambda ts: np.concatenate([t[-1440:] for t in ts])   # the day each episode acts on
    out = {p: round(burst(served(traces(p))), 3) for p in WEB}
    exact = {p: burst(served(traces(p))) for p in WEB}
    for key, datasets in (("azure", ("azure",)), ("huawei", ("huawei-public", "huawei-private"))):
        apps = defaultdict(list)
        for ds in datasets:
            for name, t in episodes("train", ds, WEEKLY.history_days):
                apps[(ds, name.rsplit(" day ", 1)[0])].append(t[-1440:])
        b = {a: burst(np.concatenate(v)) for a, v in apps.items()}
        med = float(np.median(list(b.values())))
        out[f"{key}_median"], exact[f"{key}_median"] = round(med, 3), med
        out[f"{key}_apps"] = len(b)
        out[f"{key}_range"] = [round(min(b.values()), 3), round(max(b.values()), 3)]
        out[f"{key}_above_clarknet"] = sum(v > exact["clarknet"] for v in b.values())
    lo, hi = min(exact["huawei_median"], exact["azure_median"]), max(exact["huawei_median"], exact["azure_median"])
    out["times"] = [round(exact["clarknet"] / hi, 1), round(exact["nasa"] / lo, 1)]   # least and most burstier
    out["exact"] = {k: round(v, 5) for k, v in exact.items()}
    return out


def snippets(lo=600, hi=690):
    """90 minutes of one training day and one NASA test day, each over its own mean (illustration for B03), and the
    same NASA minutes as logged and as scaled to the cluster (B06)."""
    apps, meta = load("azure")
    per = defaultdict(list)
    for name, t in episodes("train", "azure", WEEKLY.history_days):
        per[name.rsplit(" day ", 1)[0]].append((name, t[-1440:]))
    b = {a: burst(np.concatenate([t for _, t in v])) for a, v in per.items()}
    med = float(np.median(list(b.values())))
    app = min(b, key=lambda a: (abs(b[a] - med), a))   # the training app nearest the median
    tname, tday = per[app][0]
    nname = "nasa1995_http day 11"                       # Tuesday 11 July 1995, a test day in the NASA panel
    nday = dict(episodes("test_apps", "nasa", WEEKLY.history_days))[nname][-1440:]
    assert nname in {n for n, _ in episodes("test_apps", "nasa", WEEKLY.history_days)}
    norm = lambda x: [round(float(v), 3) for v in x[lo:hi + 1] / x[lo:hi + 1].mean()]
    raw_apps, raw_meta = load("nasa")
    raw = raw_apps["nasa1995_http"][10 * 1440:11 * 1440]
    f_nasa = P99_TARGET / np.percentile(raw_apps["nasa1995_http"][:raw_meta["train_days"][1] * 1440], 99)
    assert np.allclose(nday, raw * f_nasa)   # the served day is the logged count times data.scale's factor
    assert np.allclose(scale(raw_apps["nasa1995_http"], raw_meta["train_days"][1]), raw_apps["nasa1995_http"] * f_nasa)
    c_apps, c_meta = load("clarknet")
    f_clark = P99_TARGET / np.percentile(c_apps["clarknet1995_http"][:c_meta["train_days"][1] * 1440], 99)
    return {"lo": lo, "hi": hi,
            "train": {"name": tname, "app_burstiness": round(b[app], 3), "window_burstiness": round(burst(tday[lo:hi + 1]), 3),
                      "y": norm(tday)},
            "nasa": {"name": nname, "window_burstiness": round(burst(nday[lo:hi + 1]), 3), "y": norm(nday)},
            "noise": {"raw": [int(v) for v in raw[lo:hi + 1]], "scaled_max": int(round(float(nday[lo:hi + 1].max()))),
                      "nasa_factor": round(float(f_nasa), 1), "clarknet_factor": round(float(f_clark), 1),
                      "nasa_mean": round(float(raw_apps["nasa1995_http"].mean()), 1),
                      "clarknet_mean": round(float(c_apps["clarknet1995_http"].mean()), 1),
                      "p99_target": P99_TARGET}}


def noise_floor():
    """Rough check, not on screen: the burstiness Poisson counting noise alone would give each web log. For counts
    N ~ Poisson(rate), E|N(t+1) - N(t)| is about 2 sqrt(rate / pi); rate = 15-minute moving mean of the logged counts
    on the served days. Measured burstiness above this means the shift is not counting noise alone."""
    out = {}
    for p, ds, col in (("nasa", "nasa", "nasa1995_http"), ("clarknet", "clarknet", "clarknet1995_http")):
        apps, meta = load(ds)
        f = P99_TARGET / np.percentile(apps[col][:meta["train_days"][1] * 1440], 99)
        floors = []
        for t in traces(p):
            raw = t[-1440:] / f
            rate = np.convolve(raw, np.ones(15) / 15, mode="same")
            floors.append((2 * np.sqrt(np.clip(rate, 0, None) / np.pi)).mean() / raw.mean())
        out[p] = round(float(np.mean(floors)), 3)
    return out


if __name__ == "__main__":
    commit = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True,
                            text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no"],
                           capture_output=True, text=True).stdout.strip()
    assert commit == SOURCE_COMMIT and not dirty, f"rl-autoscaler must be a clean checkout of {SOURCE_COMMIT} " \
                                                  f"(commit {commit!r}, changes {dirty!r})"
    S, W, B, X = serverless("normal"), web(), burstiness(), snippets()
    got = {"serverless_better": S["better"], "serverless_runs": S["runs"],
           "web_normal": {p: W[p]["normal"]["better"] for p in WEB}, "web_misleading": {p: W[p]["misleading"]["better"] for p in WEB},
           "burstiness": {k: B[k] for k in EXPECTED["burstiness"]},
           "mean_rate": {"nasa": X["noise"]["nasa_mean"], "clarknet": X["noise"]["clarknet_mean"]}}
    diff = {k: (got[k], v) for k, v in EXPECTED.items() if got[k] != v}
    assert not diff, f"STOP: computed numbers differ from the expected ones (computed, expected): {diff}"
    assert all(W[p][g]["runs"] == 15 for p in WEB for g in ("normal", "misleading"))
    evidence = {"source": f"https://github.com/lakshdhamija/rl-autoscaler @ {SOURCE_COMMIT}; Azure Functions Trace 2019 "
                          "(CC-BY 4.0); Huawei Cloud traces 2023 (CC BY 4.0); NASA and ClarkNet web server logs 1995, "
                          "Internet Traffic Archive (freely redistributable)",
                "observation": {"capacity_per_server": WEEKLY.capacity_per_server, "boot_minutes": WEEKLY.boot_delay,
                                "targets_pct": [round(100 * t) for t in HEADROOM_TARGETS]},
                "serverless": S, "web": W, "burstiness": B, "snippets": X}
    nf = noise_floor()
    assert all(nf[p] < B[p] for p in WEB), (nf, B)
    # checks that support FACTCHECK.md but are not drawn: kept out of the block embedded in scenes.py
    (HERE / "evidence.json").write_text(json.dumps({**evidence, "checks": {"noise_floor_estimate": nf}}, indent=1))
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(evidence, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for scenes in (HERE.parent / "scenes.py", HERE.parent / "vertical" / "scenes.py"):
        if scenes.exists():
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, scenes.read_text(), flags=re.S))
    print("serverless, normal history:", S["better"], "of", S["runs"])
    for p in WEB:
        print(p, W[p]["days"], "days; normal-history agents", W[p]["normal"]["better"], "of 15, misleading-history",
              W[p]["misleading"]["better"], "of 15; vs HPA", W[p]["normal"]["vs_pct"])
    print("burstiness", {k: B[k] for k in ("nasa", "clarknet", "huawei_median", "azure_median", "times", "exact")})
    print("training apps", {k: B[k] for k in B if k.startswith(("azure_", "huawei_"))})
    print("snippets", X["train"]["name"], X["train"]["app_burstiness"], X["train"]["window_burstiness"],
          X["nasa"]["name"], X["nasa"]["window_burstiness"], "noise", {k: v for k, v in X["noise"].items() if k != "raw"})
    print("noise floor estimate (burstiness from counting noise alone)", nf)
