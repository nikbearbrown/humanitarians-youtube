"""Compute every number the video shows or says, from the rl-autoscaler working tree, and assert it.

Run inside the rl-autoscaler venv, from the repo (paths are relative to it):
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
The work of 7 to 13 Dec is committed as aea2690 (on top of c1b4565). The source is the HEAD commit when the tree is
clean ("PENDING" when it is not, and then this stops); the SHA-256 of every input file is recorded.
Validation only: it never opens a *.test.json, never scores a test set, never touches results/test-log.tsv (it only
checks that neither exists). It reads results/evaluate-val-*.json and the 13 run folders they were made from,
data/*.json, README.md and the code; it runs HPA itself on the validation apps with scripts/evaluate.py's own
functions to recompute each plain PPO agent's score (nothing is trained, nothing is written inside the repo).
Writes evidence.json next to this file and embeds it into ../scenes.py between the EVIDENCE markers. Every number
is asserted against EXPECT below and every phrase the beat sheet uses for them is checked: on any difference it stops.
"""

import hashlib
import inspect
import json
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import evaluate as ev
from rl_autoscaler import train as tr
from rl_autoscaler.data import load

HERE = Path(__file__).resolve().parent
REEL = HERE.parent
REPO = Path.home() / "code" / "rl-autoscaler"
RES = REPO / "results"
PREV = Path.home() / "code" / "humanitarians-youtube/fellows/laksh-d/2026-12-06-real-servers-honest-tests/README.md"
PREV_EV = Path.home() / "code" / "rl-autoscaler-videos/youtube/real-servers-honest-tests/evidence/evidence.json"
PREV_SHEET = PREV_EV.parent.parent / "beat_sheet.json"
SCRATCH_GRAPH = HERE / "graphdata.json"   # an earlier computation: cross-checked only
BOOTS = (0, 3, 6)
PANELS = ("huawei/val", "azure/val", "huawei2025/val")   # the order the video shows them
NAMES = {"huawei/val": "Huawei 2023", "azure/val": "Azure", "huawei2025/val": "Huawei 2025"}
PLAIN = "ppo-rebuild-all"
PLAIN_FILE = "evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json"

# The 13 versions: (folder, short label on screen, group, README table label)
VERSIONS = [
    ("ppo-rebuild-all", "Plain PPO", "method", "Plain PPO (Azure + Huawei 2023)"),
    ("dqn-rebuild-all", "DQN", "method", "DQN"),
    ("rppo-rebuild-all", "RecurrentPPO", "method", "RecurrentPPO (9 runs)"),
    ("ppo-tuned-16", "Tuned settings", "search", "PPO with tuned settings"),
    ("ppo-tuned-16-all2025", "Tuned, all three", "search", "Tuned settings, all three"),
    ("ppo-rebuild-azure", "Azure only", "data", "Trained on Azure only"),
    ("ppo-rebuild-huawei", "Huawei 2023 only", "data", "Trained on Huawei 2023 only"),
    ("ppo-rebuild-all2025", "Adding Huawei 2025", "data", "Trained on all three"),
    ("ppo-rebuild-all2025-feedback", "Feedback", "inputs", "Feedback input, all three"),
    ("ppo-forecast-7d", "Forecast, 7 days", "inputs", "Forecast input, 7 days of history"),
    ("ppo-forecast-1d", "Forecast, 1 day", "inputs", "Forecast input, 1 day of history"),
    ("ppo-rise-all2025", "Rise", "inputs", "Rise input, all three"),
    ("ppo-rise-match-all2025", "Rise + match", "inputs", "Rise + match inputs, all three"),
]

EXPECT = {
    "pytest": 30,
    "headroom": (0.4, 0.5, 0.6, 0.7, 0.8, 0.9),
    "datasets": {"azure": (35, 12, 20, 67), "huawei2023": (26, 8, 15, 49), "huawei2025": (22, 7, 12, 41)},
    "targets": (76, 0.2, 0.95), "old_targets": (0.4, 0.5, 0.6, 0.7, 0.8, 0.9),
    "penalties": (0.01, 0.03, 0.1, 0.3, 1.0), "seeds": (0, 1, 2), "agents": 15,
    "versions": 13, "runs": 189, "rppo_runs": 9,
    # plain PPO, main score (IQM of 15 agents), boots 0/3/6; runs better of 15
    "plain": {"huawei/val": ([-8.6, -5.8, -1.9], [14, 14, 10]),
              "azure/val": ([5.0, 7.2, 6.6], [1, 2, 0]),
              "huawei2025/val": ([26.6, 23.3, 15.9], [0, 1, 0])},
    "old_huawei2023": [-12.7, -12.4, -9.8], "old_runs": 9,
    "best_huawei2023": -9.6,   # the lowest main score of any version at any boot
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


def readme(phrase, text=None):
    assert phrase in (text or README), f"STOP: README no longer says {phrase!r}"


def run_files(folder):
    """The run files evaluate.py reads (load_runs): {name}.json, never *.more.json or *.test.json."""
    return [p for p in sorted((RES / folder).glob("*.json")) if not p.name.endswith((".more.json", ".test.json"))]


if __name__ == "__main__":
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, check=True).stdout
    base, subject = git("rev-parse", "--short", "HEAD").strip(), git("log", "-1", "--format=%s").strip()
    dirty = git("status", "--porcelain").splitlines()
    source = "PENDING" if dirty else base
    check("source commit (clean tree)", source, "aea2690")
    assert not list(RES.glob("**/*.test.json")) and not (RES / "test-log.tsv").exists(), "a test set has been scored"
    README = (REPO / "README.md").read_text()

    # ---- 1. the setup: each minute PPO picks HPA's target, 40% to 90%; HPA sets the servers; real traffic
    check("agent's target choices", tuple(tr.HEADROOM_TARGETS), EXPECT["headroom"])
    readme("PPO (Stable-Baselines3) picks HPA's target utilization (40% to 90%) every minute")
    readme("HPA turns that into a server count")
    data = {}
    for key, parts in (("azure", ("azure",)), ("huawei2023", ("huawei-public", "huawei-private")), ("huawei2025", ("huawei2025",))):
        n = [0, 0, 0]
        for p in parts:
            meta = load(p)[1]
            for i, s in enumerate(("train_apps", "val_apps", "test_apps")):
                n[i] += len(meta[s])
        data[key] = (*n, sum(n))
        check(f"{key} train/val/test/total", data[key], EXPECT["datasets"][key])
    for phrase in ("Azure Functions Trace 2019", "Huawei Cloud traces 2023", "Huawei Public time series 2025"):
        readme(phrase)
    mt = (REPO / "scripts/modal_train.py").read_text()
    assert 'TRAIN_ON = {"all": ("azure", "huawei"), "all2025": ("azure", "huawei", "huawei2025"), "azure": ("azure",),' in mt
    plain_runs = [json.loads(p.read_text()) for p in run_files(PLAIN)]
    assert {r["kind"] for r in plain_runs} == {"rebuild-all"}   # trained on "all": Azure and Huawei 2023, never Huawei 2025

    # ---- 2. the fairer score: each app vs HPA alone, HPA at 76 targets, at the agent's own cost; median over apps;
    # IQM over the 15 agents (5 late penalties x 3 seeds)
    check("HPA targets (count, first, last)", (len(ev.TARGETS), ev.TARGETS[0], ev.TARGETS[-1]), EXPECT["targets"])
    assert all(np.isclose(b - a, 0.01) for a, b in zip(ev.TARGETS, ev.TARGETS[1:]))
    check("IQM is the mean of the middle half", ev.iqm([0, 1, 2, 3, 4, 5, 6, 100]), 3.5)
    src = inspect.getsource(ev.compare)
    assert "change(point(r[i]), [point(c[i]) for c in curves[\"shared\"]])" in src and "np.nanmedian(row[p])" in src
    readme("runs HPA at every target from 20% to 95% in steps of 1% and compares each app with HPA on that app alone, "
           "at the app's own cost; the median over apps gives one score per run")
    readme("the interquartile mean over the 15 runs gives the score")
    for folder, *_ in VERSIONS:
        runs = [json.loads(p.read_text()) for p in run_files(folder)]
        pens = sorted({r["penalty"] for r in runs})
        seeds = sorted({r["seed"] for r in runs})
        if folder == "rppo-rebuild-all":
            check("RecurrentPPO runs", len(runs), EXPECT["rppo_runs"])
        else:
            check(f"{folder}: penalties x seeds", (tuple(pens), tuple(seeds), len(runs)), (EXPECT["penalties"], EXPECT["seeds"], EXPECT["agents"]))
    # the earlier score (c1b4565): HPA at 6 targets, all apps added up (pooled) at a run's total cost
    old_frontier = git("show", "c1b4565:scripts/frontier.py")
    check("earlier HPA targets", tuple(eval(re.search(r"^TARGETS = (\(.*\))$", old_frontier, re.M).group(1))), EXPECT["old_targets"])
    old_eval = git("show", "c1b4565:scripts/evaluate.py")
    assert "from frontier import TARGETS, rule_late_at" in old_eval and "point(w @ r)" in old_eval and "point(w @ c)" in old_eval
    readme("Those comparisons used HPA at 6 targets and pooled the apps, which flattered the agent")
    prev = PREV.read_text()
    m = re.search(r"\| Huawei 2023 \| ([-+\d.]+)% \| ([-+\d.]+)% \| ([-+\d.]+)% \|", prev)
    check("previously reported, Huawei 2023 (README)", [float(x) for x in m.groups()], EXPECT["old_huawei2023"])
    assert "(9 runs)" in prev and "against HPA with one target for every app" in prev
    pe = json.loads(PREV_EV.read_text())
    check("previously reported, Huawei 2023 (evidence)", pe["val"]["Huawei 2023"]["iqm"], EXPECT["old_huawei2023"])
    check("previously reported, runs", pe["val"]["Huawei 2023"]["runs"], EXPECT["old_runs"])
    assert "ten to thirteen percent fewer late requests on Huawei twenty twenty-three" in PREV_SHEET.read_text()

    # ---- 3. the stored scores of all 13 versions (main IQM per folder key); keys that appear in several files agree
    stored = {}
    files = sorted(RES.glob("evaluate-val-*.json"))
    for f in files:
        for k, v in json.loads(f.read_text()).items():
            m_ = v["main"]
            if k in stored:
                assert np.isclose(stored[k]["iqm_pct"], m_["iqm_pct"]) and stored[k]["runs_better"] == m_["runs_better"], (f.name, k)
            else:
                stored[k] = m_
    check("result files", len(files), 4)
    check("versions", len(VERSIONS), EXPECT["versions"])
    run_count = sum(len(run_files(f)) for f, *_ in VERSIONS)
    check("agents in all", run_count, EXPECT["runs"])
    folders = sorted(p.name for p in RES.iterdir() if p.is_dir())
    check("run folders in results/", folders, sorted(f for f, *_ in VERSIONS))
    readme("Thirteen versions of the agent, each trained 15 times (5 late penalties × 3 seeds; RecurrentPPO 9), 189 runs in all")
    table = {}
    for folder, label, group, rlabel in VERSIONS:
        iq = {p: [stored[f"{folder}/{p}/boot-{b}"]["iqm_pct"] for b in BOOTS] for p in PANELS}
        better = {p: [stored[f"{folder}/{p}/boot-{b}"]["runs_better"] for b in BOOTS] for p in PANELS}
        table[folder] = {"label": label, "group": group, "iqm": {NAMES[p]: [round(v, 2) for v in iq[p]] for p in PANELS},
                         "better": {NAMES[p]: better[p] for p in PANELS}, "runs": len(run_files(folder))}
        row = re.search(r"^\| " + re.escape(rlabel) + r" \| (.*) \| (.*) \| (.*) \|$", README, re.M)
        assert row, f"README table has no row {rlabel!r}"
        for p, cell in zip(("huawei/val", "azure/val", "huawei2025/val"), row.groups()):
            vals = [float(x.replace("**", "")) for x in cell.split(" / ")]
            check(f"README row {rlabel} {p}", vals, [round(v, 1) for v in iq[p]])
    # plain PPO: the table the video shows
    for p in PANELS:
        check(f"plain PPO {p} IQM (boots 0/3/6)", [round(v, 1) for v in table[PLAIN]["iqm"][NAMES[p]]], EXPECT["plain"][p][0])
        check(f"plain PPO {p} agents better of 15", table[PLAIN]["better"][NAMES[p]], EXPECT["plain"][p][1])
    plain_file = json.loads((RES / PLAIN_FILE).read_text())
    for p in PANELS:
        for i, b in enumerate(BOOTS):
            assert np.isclose(plain_file[f"{PLAIN}/{p}/boot-{b}"]["main"]["iqm_pct"], table[PLAIN]["iqm"][NAMES[p]][i], atol=0.005)
    h = table[PLAIN]["iqm"]["Huawei 2023"]
    check("Huawei 2023 now: fewer late requests, 2 to 9%", (round(-max(h)), round(-min(h))), (2, 9))
    check("Huawei 2023 previously: 10 to 13%", (round(-max(EXPECT["old_huawei2023"])), round(-min(EXPECT["old_huawei2023"]))), (10, 13))
    a, h25 = table[PLAIN]["iqm"]["Azure"], table[PLAIN]["iqm"]["Huawei 2025"]
    check("Azure: 5 to 7% more late", (round(min(a)), round(max(a))), (5, 7))
    check("Huawei 2025: 16 to 27% more late", (round(min(h25)), round(max(h25))), (16, 27))
    # every version: none ahead of HPA (main score below 0) on Azure or Huawei 2025, at any boot
    for f, row in table.items():
        assert all(v > 0 for p in ("Azure", "Huawei 2025") for v in row["iqm"][p]), f
    best = min(min(r["iqm"]["Huawei 2023"]) for r in table.values())
    check("best Huawei 2023 score of any version", round(best, 1), EXPECT["best_huawei2023"])
    check("best Huawei 2023: about ten percent", round(-best), 10)
    ahead = {p: sum(v < 0 for r in table.values() for v in r["iqm"][p]) for p in ("Huawei 2023", "Azure", "Huawei 2025")}
    check("cells ahead of HPA (of 39)", ahead, {"Huawei 2023": 33, "Azure": 0, "Huawei 2025": 0})
    readme("none is at or below HPA on Azure or Huawei 2025")
    readme("The agent beats HPA only where traffic repeats each day.")

    # ---- 4. each plain PPO agent's score, recomputed: HPA at 76 targets on the validation apps (evaluate.py's own
    # functions), each app against HPA alone at the agent's cost, the median over apps
    jobs = [(p, b, t) for p in PANELS for b in BOOTS for t in ev.TARGETS]
    with Pool() as pool:
        hpa = dict(pool.map(ev.hpa_eval, jobs))
    runs = ev.load_runs(RES / PLAIN, False)
    check("plain PPO agents", len(runs), EXPECT["agents"])
    agents, example = {}, None
    for p in PANELS:
        agents[NAMES[p]] = []
        for i, b in enumerate(BOOTS):
            key, shared = f"{p}/boot-{b}", {t: hpa[(p, b, t)] for t in ev.TARGETS}
            apps = sorted(shared[ev.TARGETS[0]])
            per_app = [[ev.change(ev.point(r[key]["apps"][a]), [ev.point(shared[t][a]) for t in ev.TARGETS]) for a in apps] for r in runs]
            scores = [float(np.nanmedian(x)) for x in per_app]
            assert np.isclose(ev.iqm(scores), table[PLAIN]["iqm"][NAMES[p]][i], atol=0.005), (p, b, ev.iqm(scores))
            check(f"{p} boot {b} agents better", sum(s < 0 for s in scores), table[PLAIN]["better"][NAMES[p]][i])
            agents[NAMES[p]].append([round(s, 2) for s in scores])
            if p == "huawei/val" and b == 0:
                # the B03 example: the middle agent (8th of 15 by score) and its app nearest that agent's score
                k = int(np.argsort(scores)[len(scores) // 2])
                j = int(np.nanargmin([abs(x - scores[k]) for x in per_app[k]]))
                a = apps[j]
                curve = [ev.point(shared[t][a]) for t in ev.TARGETS]
                me = ev.point(runs[k][key]["apps"][a])
                at = ev.rule_late_at(me["cost_per_day"], [curve])
                assert np.isclose(100 * (me["late_pct"] / at - 1), per_app[k][j])
                example = {"app": a, "penalty": runs[k]["penalty"], "seed": runs[k]["seed"], "agent_score": round(scores[k], 2),
                           "apps": len(apps), "curve": [[round(c["cost_per_day"] / 1440, 3), round(c["late_pct"], 4)] for c in curve],
                           "agent": [round(me["cost_per_day"] / 1440, 3), round(me["late_pct"], 4)],
                           "hpa_late_at": round(at, 4), "change": round(per_app[k][j], 2)}
    # the earlier 9 agents (3 penalties) under the fairer score: still a smaller gain than reported (a check; not shown)
    nine = [i for i, r in enumerate(runs) if r["penalty"] in (0.03, 0.1, 0.3)]
    nine_iqm = [round(ev.iqm([agents["Huawei 2023"][i][j] for j in nine]), 2) for i in range(len(BOOTS))]
    assert all(n > o for n, o in zip(nine_iqm, EXPECT["old_huawei2023"])), nine_iqm
    if SCRATCH_GRAPH.exists():   # an earlier computation of the same per-agent scores, cross-checked, never used
        g = json.loads(SCRATCH_GRAPH.read_text())
        for p in PANELS:
            for i, b in enumerate(BOOTS):
                assert np.allclose([x["score"] for x in g[f"{p}/boot-{b}"]["runs"]], agents[NAMES[p]][i], atol=0.005), (p, b)
        scratch = "matches"
    else:
        scratch = "absent"

    # ---- 5. the lesson and the next step (README)
    readme("many bursts repeat at the same time each day, so a policy can learn when spare capacity pays off")
    readme("Azure traffic often does not repeat from one day to the next")
    readme("fine-tune a copy of each agent for each app on that app's earlier days, against HPA with a target tuned for "
           "each app on the same days")

    # ---- 6. the words: the beat sheet says exactly these numbers, and nothing the brief rules out
    sheet = json.loads((REEL / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    props = {b["beat_id"]: json.dumps(b["shot"].get("remotion", {}).get("props", {}), ensure_ascii=False) for b in sheet["beats"]}
    phrases = [
        ("B00", said, "Hi, I am Laksh D., and this video is about "),
        ("B00", said, "You hear an AI voice; the project is my own work, built with help from Claude Code."),
        ("B02", said, "Proximal Policy Optimization, or PPO"), ("B02", said, "Horizontal Pod Autoscaler, HPA"),
        ("B02", said, "Previously"),
        ("B03", said, "seventy-six targets"), ("B03", said, "fifteen agents"), ("B03", said, "median over apps"),
        ("B04", said, "six targets"), ("B04", said, "ten to thirteen percent"), ("B04", said, "two to nine percent"),
        ("B05", said, "thirteen versions"), ("B05", said, "a hundred and eighty-nine agents"),
        ("B05", said, "Deep Q-Network, or DQN"),
        ("B06", said, "up to nine percent fewer late requests"), ("B06", said, "fourteen of fifteen agents"),
        ("B06", said, "zero and three minutes"),
        ("B07", said, "none beats HPA on Azure or Huawei twenty twenty-five"),
        ("B07", said, "about ten percent fewer late requests on Huawei twenty twenty-three"),
        ("B08", said, "Where traffic repeats each day"),
        ("B09", said, "fine-tune a copy of the agent for each app"),
        ("B12", said, "At Humanitarians AI."),
        ("B00", props, "13 versions, 189 agents"), ("B00", props, "Huawei 2023: 2 to 9% fewer late requests"),
        ("B10", props, "13 versions, 189 agents"), ("B10", props, "Huawei 2023: 2 to 9% fewer late requests."),
        ("B10", props, "HPA at 76 targets"),
    ]
    for bid, where, phrase in phrases:
        assert phrase in where[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (REEL / "scenes.py").read_text(), flags=re.S)
    docs = "".join((REEL / d).read_text() for d in ("FACTCHECK.md", "SOURCES.md", "BUILD-PROMPT.md", "BUILD-LOG.md",
                                                     "SHOTLIST.md", "PROMPTS.md") if (REEL / d).exists())
    shown = json.dumps(sheet, ensure_ascii=False) + scenes_src
    assert "\u2014" not in shown + docs, "STOP: an em dash"
    for banned in ("NASA", "ClarkNet", "1995", "1998", "Dhamija", "dhamija", "BurstGPT", "same time yesterday", "Week",
                   "last week", "Last week", "Agarwal", "Hao et al", "Joosen", "Shahrad", "Dhruv", "Dev S"):
        assert banned not in shown, f"STOP: the reel says {banned!r}"
    assert not re.search(r"week (of|\d)|\d+(st|nd|rd|th)? week|week (one|two|three|four|five|six)", shown, flags=re.I), "a week number"
    check("fellow", sheet["metadata"]["fellow"], "Laksh D.")

    pytest = (HERE / "pytest_stdout.txt").read_text()
    m = re.search(r"(\d+) passed", pytest)
    check("pytest", (int(m.group(1)) if m else None, " failed" in pytest), (EXPECT["pytest"], False))

    sources = (["README.md", "scripts/evaluate.py", "scripts/modal_train.py", "src/rl_autoscaler/env.py",
                "src/rl_autoscaler/data.py", "src/rl_autoscaler/train.py", "src/rl_autoscaler/policies.py"]
               + [str(f.relative_to(REPO)) for f in files]
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.json"))
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.csv.gz"))
               + sorted(str(p.relative_to(REPO)) for f, *_ in VERSIONS for p in (RES / f).glob("*.json")))
    evidence = {
        "source": source, "base_commit": base, "base_subject": subject, "uncommitted": len(dirty),
        "input_sha256": {p: sha(REPO / p) for p in sources} | {str(PREV.relative_to(Path.home())): sha(PREV), str(PREV_EV.relative_to(Path.home())): sha(PREV_EV)},
        "headroom": [round(t * 100) for t in tr.HEADROOM_TARGETS],
        "datasets": {k: dict(zip(("train", "val", "test", "total"), v)) for k, v in data.items()},
        "targets": [len(ev.TARGETS), round(ev.TARGETS[0] * 100), round(ev.TARGETS[-1] * 100)],
        "old_targets": len(EXPECT["old_targets"]), "old_huawei2023": EXPECT["old_huawei2023"], "old_runs": EXPECT["old_runs"],
        "penalties": len(EXPECT["penalties"]), "seeds": len(EXPECT["seeds"]), "agents": EXPECT["agents"],
        "versions": table, "order": [f for f, *_ in VERSIONS], "runs_total": run_count,
        "best_huawei2023": round(best, 2), "ahead_cells": ahead,
        "plain_agents": agents, "boots": list(BOOTS), "example": example,
        "nine_agents_now": nine_iqm, "scratch_graphdata": scratch,
        "pytest": f"{m.group(1)} passed",
    }
    (HERE / "evidence.json").write_text(json.dumps(evidence, indent=1))
    slim = {k: v for k, v in evidence.items() if k not in ("input_sha256", "base_subject")}
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(slim, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    text = (REEL / "scenes.py").read_text()
    (REEL / "scenes.py").write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, text, flags=re.S))
    print(json.dumps({k: evidence[k] for k in ("best_huawei2023", "ahead_cells", "nine_agents_now", "scratch_graphdata")}, indent=1))
    print(json.dumps({k: v["iqm"] for k, v in table.items()}, indent=0))
    print(json.dumps({k: evidence["example"][k] for k in ("app", "penalty", "seed", "agent_score", "agent", "hpa_late_at", "change")}))
    print(f"rl-autoscaler @ {source} (base {base}, {len(dirty)} uncommitted paths); every expected number matches")
