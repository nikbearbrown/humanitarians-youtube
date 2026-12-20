"""Compute every number the video shows or says, from the rl-autoscaler repository, and assert it.

Run inside the rl-autoscaler venv, from the repo (paths are relative to it):
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
The fine-tuning work of 14 to 20 Dec is committed as 1cc0a23 (on top of aea2690). The source is the HEAD commit when
the tree is clean ("PENDING" when it is not, and then this stops); the SHA-256 of every input file is recorded.
Validation only: it never opens a *.test.json, never scores a test set, never touches results/test-log.tsv (it only
checks that neither exists). It reads results/evaluate-val-*.json, the 13 run folders of the earlier versions, the
"forecast, 1 day" runs, their fine-tuned copies (ppo-forecast-1d-finetuned) and the longer-training check
(ppo-forecast-1d-more), data/*.json, README.md and the code. It runs HPA itself on the validation apps with
scripts/evaluate.py's own functions to recompute the main score of all 45 runs shown (nothing is trained, nothing is
written inside the repo).
Writes evidence.json next to this file and embeds it into ../scenes.py between the EVIDENCE markers. Every number
is asserted against EXPECT below and every phrase the beat sheet uses for them is checked: on any difference it stops.
"""

import hashlib
import inspect
import json
import re
import subprocess
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import evaluate as ev
from rl_autoscaler import train as tr
from rl_autoscaler.data import episodes, load

HERE = Path(__file__).resolve().parent
REEL = HERE.parent
REPO = Path.home() / "code" / "rl-autoscaler"
RES = REPO / "results"
PREV_EV = Path.home() / "code" / "rl-autoscaler-videos/youtube/what-we-tried/evidence/evidence.json"   # cross-check only
BOOTS = (0, 3, 6)
PANELS = ("huawei/val", "azure/val", "huawei2025/val")   # the order the video shows them
NAMES = {"huawei/val": "Huawei 2023", "azure/val": "Azure", "huawei2025/val": "Huawei 2025"}
VAL = {"azure/val": ("azure",), "huawei/val": ("huawei-public", "huawei-private"), "huawei2025/val": ("huawei2025",)}
BASE, MORE, FT = "ppo-forecast-1d", "ppo-forecast-1d-more", "ppo-forecast-1d-finetuned"
FT_FILE = f"evaluate-val-{BASE}+{MORE}+{FT}.json"
# the 13 earlier versions (results/ run folders), as the earlier project update listed them
VERSIONS = ["ppo-rebuild-all", "dqn-rebuild-all", "rppo-rebuild-all", "ppo-tuned-16", "ppo-tuned-16-all2025",
            "ppo-rebuild-azure", "ppo-rebuild-huawei", "ppo-rebuild-all2025", "ppo-rebuild-all2025-feedback",
            "ppo-forecast-7d", "ppo-forecast-1d", "ppo-rise-all2025", "ppo-rise-match-all2025"]

EXPECT = {
    "source": "1cc0a23", "pytest": 31,
    "headroom": (0.4, 0.5, 0.6, 0.7, 0.8, 0.9),
    "targets": (76, 0.2, 0.95),
    "penalties": (0.01, 0.03, 0.1, 0.3, 1.0), "seeds": (0, 1, 2), "agents": 15,
    "val_apps": {"Huawei 2023": 8, "Azure": 12, "Huawei 2025": 7}, "apps": 27, "copies": 405,
    "steps": 300_000, "first_scored_day": 8, "finetune_days": (2, 7), "azure_days": (1, 10),
    # main score (IQM of 15 runs, change in late requests vs HPA at the same cost, %), boots 0/3/6; runs better of 15
    "before": {"huawei/val": ([-8.7, -5.6, -3.5], [13, 12, 11]), "azure/val": ([2.9, 9.1, 10.1], [4, 0, 0]),
               "huawei2025/val": ([21.3, 29.2, 13.7], [2, 1, 1])},
    "check": {"huawei/val": ([-6.8, -6.9, -3.6], [13, 12, 12]), "azure/val": ([2.8, 6.9, 6.8], [2, 1, 1]),
              "huawei2025/val": ([29.0, 28.0, 9.5], [0, 1, 2])},
    "finetuned": {"huawei/val": ([-16.3, -15.2, -11.0], [14, 15, 14]), "azure/val": ([0.9, 2.9, 3.6], [4, 3, 3]),
                  "huawei2025/val": ([13.9, 10.1, 3.1], [3, 2, 5])},
    "versions": 13, "runs": 189, "best_huawei2023": -9.6,
    "ahead_cells": {"Huawei 2023": 33, "Azure": 0, "Huawei 2025": 0},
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


def readme(phrase):
    assert phrase in README, f"STOP: README no longer says {phrase!r}"


def run_files(folder):
    """The run files evaluate.py reads (load_runs): {name}.json, never *.more.json or *.test.json."""
    return [p for p in sorted((RES / folder).glob("*.json")) if not p.name.endswith((".more.json", ".test.json"))]


def day(name):
    return int(name.rsplit(" ", 1)[1])


if __name__ == "__main__":
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, check=True).stdout
    base, subject = git("rev-parse", "--short", "HEAD").strip(), git("log", "-1", "--format=%s").strip()
    dirty = git("status", "--porcelain").splitlines()
    source = "PENDING" if dirty else base
    check("source commit (clean tree)", source, EXPECT["source"])
    assert not list(RES.glob("**/*.test.json")) and not (RES / "test-log.tsv").exists(), "a test set has been scored"
    README = (REPO / "README.md").read_text()
    MT = (REPO / "scripts/modal_train.py").read_text()

    # ---- 0. the words first (cheap): the beat sheet says exactly these phrases, and nothing the brief rules out;
    # the numbers behind them are asserted below
    sheet = json.loads((REEL / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    props = {b["beat_id"]: json.dumps(b["shot"].get("remotion", {}).get("props", {}), ensure_ascii=False) for b in sheet["beats"]}
    phrases = [
        ("B00", said, "Hi, I am Laksh D., and this video is about "),
        ("B00", said, "You hear an AI voice; the project is my own work, built with help from Claude Code."),
        ("B01", said, "Horizontal Pod Autoscaler, HPA"), ("B01", said, "eleven to sixteen percent"),
        ("B01", said, "at the same cost"),
        ("B02", said, "Previously"), ("B02", said, "Proximal Policy Optimization, or PPO"),
        ("B02", said, "Thirteen versions"), ("B02", said, "about the same level"),
        ("B02", said, "only on Huawei twenty twenty-three, where traffic repeats each day"),
        ("B03", said, "operator tunes the autoscaler for each service"), ("B03", said, "twenty-seven validation apps"),
        ("B03", said, "fifteen agents"), ("B03", said, "four hundred and five copies"),
        ("B04", said, "three hundred thousand more steps"), ("B04", said, "days two to seven"),
        ("B04", said, "days eight onward"), ("B04", said, "the same days every earlier result used"),
        ("B04", said, "seventy-six targets"), ("B04", said, "at the same cost"),
        ("B05", said, "reads only yesterday"), ("B05", said, "seven days back"), ("B05", said, "days one to ten"),
        ("B06", said, "eleven to sixteen percent fewer late requests"), ("B06", said, "up from four to nine percent"),
        ("B06", said, "fourteen or fifteen of fifteen runs"), ("B06", said, "closer to HPA"), ("B06", said, "stay behind"),
        ("B07", said, "three hundred thousand more steps on the training apps"), ("B07", said, "barely move"),
        ("B07", said, "not from training longer"),
        ("B08", said, "Where traffic repeats each day"), ("B08", said, "does not pass HPA"),
        ("B09", said, "a report and a skill file"),
        ("B12", said, "At Humanitarians AI."),
        ("B00", props, "405 copies: 15 agents x 27 apps"), ("B00", props, "Huawei 2023: 11 to 16% fewer late requests"),
        ("B10", props, "405 copies: 15 agents x 27 apps."), ("B10", props, "300,000 more steps on days 2 to 7"),
        ("B10", props, "Huawei 2023: 11 to 16% fewer late requests."),
        ("B00", props, "Azure, Huawei 2025: closer, still behind HPA"), ("B10", props, "Azure, Huawei 2025: closer, still behind HPA."),
        ("B10", props, "Check: training longer barely moves."),
    ]
    for bid, where, phrase in phrases:
        assert phrase in where[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (REEL / "scenes.py").read_text(), flags=re.S)
    docs = "".join((REEL / d).read_text() for d in ("FACTCHECK.md", "SOURCES.md", "BUILD-PROMPT.md", "BUILD-LOG.md",
                                                     "SHOTLIST.md", "PROMPTS.md") if (REEL / d).exists())
    shown = json.dumps(sheet, ensure_ascii=False) + scenes_src
    assert "\u2014" not in shown + docs, "STOP: an em dash"
    for banned in ("NASA", "ClarkNet", "1995", "1998", "Dhamija", "dhamija", "BurstGPT", "same time yesterday", "Week",
                   "last week", "Last week", "14 Dec", "Agarwal", "Hao et al", "Joosen", "Shahrad", "Dhruv", "Dev S"):
        assert banned not in shown, f"STOP: the reel says {banned!r}"
    words = json.dumps([said, props], ensure_ascii=False) + scenes_src   # what is heard or seen (the metadata names the report type)
    assert not re.search(r"\bweek", words, flags=re.I), "STOP: the reel says 'week'"
    assert not re.search(r"\bF1\b|\brac(e|ing)\b|\bnext project\b", shown, flags=re.I), "STOP: the reel names a next project"
    check("fellow", sheet["metadata"]["fellow"], "Laksh D.")

    pytest = (HERE / "pytest_stdout.txt").read_text()
    pm = re.search(r"(\d+) passed", pytest)
    check("pytest", (int(pm.group(1)) if pm else None, " failed" in pytest), (EXPECT["pytest"], False))


    # ---- 1. previously: PPO picks HPA's target (40% to 90%) each minute; 13 versions, 189 agents, all at about the
    # same level: ahead of HPA only on Huawei 2023 (stored main scores of every version, as the earlier update showed)
    check("agent's target choices", tuple(tr.HEADROOM_TARGETS), EXPECT["headroom"])
    readme("PPO (Stable-Baselines3) picks HPA's target utilization (40% to 90%) every minute")
    readme("HPA turns that into a server count")
    stored, files = {}, sorted(RES.glob("evaluate-val-*.json"))
    for f in files:
        for k, v in json.loads(f.read_text()).items():
            m_ = v["main"]
            if k in stored:   # a folder scored in two files: the same score
                assert np.isclose(stored[k]["iqm_pct"], m_["iqm_pct"]) and stored[k]["runs_better"] == m_["runs_better"], (f.name, k)
            else:
                stored[k] = m_
    check("result files", len(files), 5)
    folders = sorted(p.name for p in RES.iterdir() if p.is_dir())
    check("run folders in results/", folders, sorted(VERSIONS + [MORE, FT]))
    check("earlier versions", len(VERSIONS), EXPECT["versions"])
    run_count = sum(len(run_files(f)) for f in VERSIONS)
    check("agents in the 13 versions", run_count, EXPECT["runs"])
    readme("Thirteen versions of the agent, each trained 15 times (5 late penalties × 3 seeds; RecurrentPPO 9), 189 runs in all")
    grid = {f: {NAMES[p]: [round(stored[f"{f}/{p}/boot-{b}"]["iqm_pct"], 2) for b in BOOTS] for p in PANELS} for f in VERSIONS}
    ahead = {NAMES[p]: sum(v < 0 for f in VERSIONS for v in grid[f][NAMES[p]]) for p in PANELS}
    check("cells ahead of HPA, 13 versions x 3 boots (of 39)", ahead, EXPECT["ahead_cells"])
    best = min(min(grid[f]["Huawei 2023"]) for f in VERSIONS)
    check("best Huawei 2023 score of any version", round(best, 1), EXPECT["best_huawei2023"])
    readme("none is at or below HPA on Azure or Huawei 2025")
    readme("The agent beats HPA only where traffic repeats each day.")
    if PREV_EV.exists():   # the earlier project update's evidence: the same 13 versions
        pe = json.loads(PREV_EV.read_text())
        assert pe["ahead_cells"] == ahead and np.isclose(pe["best_huawei2023"], round(best, 2)) and pe["runs_total"] == run_count
        assert all(pe["versions"][f]["iqm"] == grid[f] for f in VERSIONS)
        prev = "matches"
    else:
        prev = "absent"

    # ---- 2. the idea: a copy of each of the 15 "forecast, 1 day" agents for each of the 27 validation apps (405); each
    # trains 300,000 more steps on its app's days 2 to 7, then is scored on that app's days 8 onward
    readme('Each of the 15 "forecast, 1 day" agents is copied once per validation app (405 copies).')
    readme("Each copy trains 300,000 more steps on its app's days 2 to 7, then is scored on that app's days 8 onward, "
           "the same days as every result above.")
    flat = lambda o: " ".join(inspect.getsource(o).split())
    assert "as an operator would before running it on that app" in flat(tr.finetune)
    assert "as an operator would tune it" in flat(ev)
    check("FINETUNE_STEPS", int(re.search(r"^FINETUNE_STEPS = ([\d_]+)", MT, re.M).group(1)), EXPECT["steps"])
    check("FIRST_SCORED_DAY", int(re.search(r"^FIRST_SCORED_DAY = (\d+)", MT, re.M).group(1)), EXPECT["first_scored_day"])
    assert 'int(n.rsplit(" ", 1)[1]) < FIRST_SCORED_DAY]' in MT and "return replace(VARIANTS[variant], boot_delays=(boot,), history_days=7)" in MT
    assert 'assert VARIANTS[variant].history_days == 1, "fine-tuning needs a variant that reads only yesterday"' in MT
    runs = {f: [json.loads(p.read_text()) for p in run_files(f)] for f in (BASE, MORE, FT)}
    for f, rs in runs.items():
        pens, seeds = sorted({r["penalty"] for r in rs}), sorted({r["seed"] for r in rs})
        check(f"{f}: penalties x seeds", (tuple(pens), tuple(seeds), len(rs)), (EXPECT["penalties"], EXPECT["seeds"], EXPECT["agents"]))
    assert all(r["finetune_steps"] == EXPECT["steps"] and r["variant"] == "forecast-1d" and r["base"] == BASE for r in runs[FT])
    assert all(r["more_steps"] == EXPECT["steps"] and r["variant"] == "forecast-1d" and r["base"] == BASE for r in runs[MORE])
    val_apps = {}
    for p, sets in VAL.items():
        val_apps[NAMES[p]] = sorted(a for d in sets for a in load(d)[1]["val_apps"])
    check("validation apps per data set", {k: len(v) for k, v in val_apps.items()}, EXPECT["val_apps"])
    n_apps = sum(len(v) for v in val_apps.values())
    check("validation apps", n_apps, EXPECT["apps"])
    copies = 0
    for r in runs[FT]:   # every copy is scored: one per run and app (the same apps at every boot delay)
        per = {p: {tuple(sorted(r[f"{p}/boot-{b}"]["apps"])) for b in BOOTS} for p in PANELS}
        for p in PANELS:
            check(f"{FT} {r['penalty']}/{r['seed']} {p} apps", per[p], {tuple(val_apps[NAMES[p]])})
        copies += sum(len(val_apps[NAMES[p]]) for p in PANELS)
    check("fine-tuned copies", copies, EXPECT["copies"])
    # the days each copy trains on: its app's validation days before day 8, read with 1 history day (days 2 to 7)
    ft_days = Counter()
    for p, sets in VAL.items():
        for d in sets:
            for n, _ in episodes("val", d, 1):
                if day(n) < EXPECT["first_scored_day"]:
                    ft_days[n.rsplit(" day ", 1)[0]] += 1
                    assert EXPECT["finetune_days"][0] <= day(n) <= EXPECT["finetune_days"][1], n
    check("fine-tuning days per app", (len(ft_days), set(ft_days.values())), (EXPECT["apps"], {6}))
    # the same days as every earlier result: per app, the same requests and days as the base runs and plain PPO
    plain = ev.load_runs(RES / "ppo-rebuild-all", False)   # with its *.more.json (Huawei 2025, scored later)
    for r in [x for f in (FT, MORE, BASE) for x in ev.load_runs(RES / f, False)] + plain:
        for p in PANELS:
            for b in BOOTS:
                for a, v in r[f"{p}/boot-{b}"]["apps"].items():
                    ref = plain[0][f"{p}/boot-0"]["apps"][a]
                    assert v[4] == ref[4] and np.isclose(v[3], ref[3], rtol=1e-9), (p, b, a)
    scored_days = {NAMES[p]: sorted({v[4] for v in plain[0][f"{p}/boot-0"]["apps"].values()}) for p in PANELS}
    check("check: 300,000 more steps on the training apps (Azure and Huawei 2023)",
          'traffic = real_traffic(tuple(DOMAINS[d] for d in TRAIN_ON["all"]), config.history_days, cost=True)' in MT, True)
    readme("The check row trains the same agents 300,000 more steps on the training apps instead of one app.")

    # ---- 3. why the "forecast, 1 day" agent: it reads only yesterday; plain PPO reads 7 days back, so on Azure (days 1
    # to 10) it has no days before day 8 to fine-tune on
    check("forecast, 1 day: history days", tr.VARIANTS["forecast-1d"].history_days, 1)
    check("plain PPO: history days", (tr.VARIANTS["rebuild"].history_days, tr.CALIBRATED.history_days), (7, 7))
    assert {r["kind"] for r in plain} == {"rebuild-all"} and {r["forecast"] for r in runs[BASE]} == {1}
    check("Azure days", tuple(load("azure")[1]["train_days"]), EXPECT["azure_days"])
    plain_ft_days = sum(day(n) < EXPECT["first_scored_day"] for n, _ in episodes("val", "azure", 7))
    check("Azure days before day 8 with 7 history days", plain_ft_days, 0)
    readme("This agent reads only yesterday; plain PPO reads last week, so on Azure (training days 1 to 10) it has no "
           "days before day 8 to fine-tune on.")

    # ---- 4. the results: stored main scores, and every run's score recomputed (HPA at 76 targets on the validation
    # apps with evaluate.py's own functions; each app against HPA alone at the run's cost; the median over apps)
    check("HPA targets (count, first, last)", (len(ev.TARGETS), ev.TARGETS[0], ev.TARGETS[-1]), EXPECT["targets"])
    assert all(np.isclose(b - a, 0.01) for a, b in zip(ev.TARGETS, ev.TARGETS[1:]))
    check("IQM is the mean of the middle half", ev.iqm([0, 1, 2, 3, 4, 5, 6, 100]), 3.5)
    src = inspect.getsource(ev.compare)
    assert "change(point(r[i]), [point(c[i]) for c in curves[\"shared\"]])" in src and "np.nanmedian(row[p])" in src
    ft_file = json.loads((RES / FT_FILE).read_text())
    jobs = [(p, b, t) for p in PANELS for b in BOOTS for t in ev.TARGETS]
    with Pool() as pool:
        hpa = dict(pool.map(ev.hpa_eval, jobs))
    scores = {}
    for key, f in (("before", BASE), ("check", MORE), ("finetuned", FT)):
        loaded = ev.load_runs(RES / f, False)
        check(f"{f} runs", len(loaded), EXPECT["agents"])
        scores[key] = {}
        for p in PANELS:
            iq, better = [], []
            for b in BOOTS:
                k = f"{p}/boot-{b}"
                shared = {t: hpa[(p, b, t)] for t in ev.TARGETS}
                apps = sorted(shared[ev.TARGETS[0]])
                per_app = [[ev.change(ev.point(r[k]["apps"][a]), [ev.point(shared[t][a]) for t in ev.TARGETS]) for a in apps] for r in loaded]
                with np.errstate(all="ignore"):
                    s = [float(np.nanmedian(x)) for x in per_app]
                m = ft_file[f"{f}/{k}"]["main"]
                assert np.isclose(ev.iqm(s), m["iqm_pct"], atol=0.005) and np.allclose(s, m["per_run"], atol=0.005), (f, k)
                assert np.isclose(m["iqm_pct"], stored[f"{f}/{k}"]["iqm_pct"])
                iq.append(round(m["iqm_pct"], 4))   # 4 places: rounding to 2 first would turn 6.949 into 7.0 on screen
                better.append(sum(x < 0 for x in s))
                check(f"{f} {k} runs better", better[-1], m["runs_better"])
            scores[key][NAMES[p]] = {"iqm": iq, "better": better}
            check(f"{key} {p} (boots 0/3/6)", ([round(v, 1) for v in iq], better), EXPECT[key][p])
    rows = {"before": "Forecast input, 1 day of history", "check": "Check: 300,000 more steps on the training apps",
            "finetuned": "Fine-tuned on each app's days 2 to 7"}
    for key, label in rows.items():
        row = re.search(r"^\| " + re.escape(label) + r" \| (.*) \| (.*) \| (.*) \|$", README, re.M)
        assert row, f"README table has no row {label!r}"
        for p, cell in zip(PANELS, row.groups()):
            check(f"README row {label} {p}", [float(x.replace("**", "")) for x in cell.split(" / ")],
                  [round(v, 1) for v in scores[key][NAMES[p]]["iqm"]])
    S = {k: {n: v["iqm"] for n, v in d.items()} for k, d in scores.items()}
    h = S["finetuned"]["Huawei 2023"]
    check("Huawei 2023 fine-tuned: 11 to 16% fewer late", (round(-max(h)), round(-min(h))), (11, 16))
    hb = S["before"]["Huawei 2023"]
    check("Huawei 2023 before: 4 to 9% fewer late", (round(-max(hb)), round(-min(hb))), (4, 9))
    check("Huawei 2023 fine-tuned runs ahead: 14 or 15 of 15", scores["finetuned"]["Huawei 2023"]["better"], [14, 15, 14])
    assert all(m_["passes"] for m_ in (ft_file[f"{FT}/huawei/val/boot-{b}"]["main"] for b in BOOTS))
    readme("Fine-tuning meets the criteria on Huawei 2023 at every boot delay (14, 15 and 14 of 15 runs better than HPA)")
    for n in ("Azure", "Huawei 2025"):   # closer to HPA than before at every boot, still behind (above zero)
        assert all(0 < a < b for a, b in zip(S["finetuned"][n], S["before"][n])), n
    readme("brings Azure and Huawei 2025 closer to HPA, still above it")
    # the check: fine-tuning beats it in every cell; on Huawei 2023 the check gains at most 1.5 points over before,
    # fine-tuning more than 7
    assert all(f_ < c for n in S["check"] for f_, c in zip(S["finetuned"][n], S["check"][n]))
    check("Huawei 2023: the check's largest gain over before (points)",
          round(max(b - c for b, c in zip(hb, S["check"]["Huawei 2023"])), 1), 1.3)
    assert min(b - f_ for b, f_ in zip(hb, h)) > 7, "STOP: fine-tuning gains less than 7 points on Huawei 2023"
    readme("The check row barely moves, so the gain comes from the app's own past, not from training longer.")

    # ---- 5. next
    readme("Then: final tests, report, `SKILL.md`.")

    sources = (["README.md", "scripts/evaluate.py", "scripts/modal_train.py", "src/rl_autoscaler/env.py",
                "src/rl_autoscaler/data.py", "src/rl_autoscaler/train.py", "src/rl_autoscaler/policies.py",
                "tests/test_train.py"]
               + [str(f.relative_to(REPO)) for f in files]
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.json"))
               + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.csv.gz"))
               + sorted(str(p.relative_to(REPO)) for f in VERSIONS + [MORE, FT] for p in (RES / f).glob("*.json")))
    extra = {str(PREV_EV.relative_to(Path.home())): sha(PREV_EV)} if PREV_EV.exists() else {}
    evidence = {
        "source": source, "base_commit": base, "base_subject": subject, "uncommitted": len(dirty),
        "input_sha256": {p: sha(REPO / p) for p in sources} | extra,
        "headroom": [round(t * 100) for t in tr.HEADROOM_TARGETS],
        "targets": [len(ev.TARGETS), round(ev.TARGETS[0] * 100), round(ev.TARGETS[-1] * 100)],
        "penalties": len(EXPECT["penalties"]), "seeds": len(EXPECT["seeds"]), "agents": EXPECT["agents"],
        "versions": len(VERSIONS), "runs_total": run_count, "grid": grid, "order": VERSIONS, "ahead_cells": ahead,
        "best_huawei2023": round(best, 2), "previous_evidence": prev,
        "val_apps": {k: len(v) for k, v in val_apps.items()}, "apps": n_apps, "copies": copies,
        "steps": EXPECT["steps"], "first_scored_day": EXPECT["first_scored_day"], "finetune_days": list(EXPECT["finetune_days"]),
        "finetune_days_per_app": 6, "azure_days": list(EXPECT["azure_days"]), "plain_days_before_8": plain_ft_days,
        "scored_days_per_app": scored_days,
        "scores": scores, "boots": list(BOOTS),
        "pytest": f"{pm.group(1)} passed",
    }
    (HERE / "evidence.json").write_text(json.dumps(evidence, indent=1))
    slim = {k: v for k, v in evidence.items() if k not in ("input_sha256", "base_subject")}
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(slim, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    text = (REEL / "scenes.py").read_text()
    (REEL / "scenes.py").write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, text, flags=re.S))
    print(json.dumps({k: evidence[k] for k in ("ahead_cells", "best_huawei2023", "previous_evidence", "val_apps", "copies",
                                               "scored_days_per_app", "plain_days_before_8")}))
    print(json.dumps(S, indent=0))
    print(f"rl-autoscaler @ {source} (base {base}, {len(dirty)} uncommitted paths), {len(evidence['input_sha256'])} "
          f"inputs hashed; every expected number matches")
