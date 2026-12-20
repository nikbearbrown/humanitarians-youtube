"""Compute every number the video shows or says, from the rl-autoscaler checkout, and assert it.

Run inside the rl-autoscaler venv, from the repo (paths are relative to it):
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
The fine-tuning work is committed as 1cc0a23 (on top of aea2690). The source is the HEAD commit when the tree is clean
("PENDING" when it is not, and then this stops); the SHA-256 of every input file is recorded. Read only: `git status
--porcelain --ignored` is the same before and after (asserted); nothing is written inside the repo.
Validation only: it never opens a *.test.json, never scores a test set (it only checks that none exists). It reads the
results file of the fine-tuning comparison, the three run folders it was made from (the 15 "forecast, 1 day" agents,
their check runs and their fine-tuned copies), data/*.json and the Huawei 2023 traffic, README.md and the code
(scripts/modal_train.py is read as text: importing it needs Modal). It runs HPA itself at all 76 targets on the three
validation sets with scripts/evaluate.py's own functions and recomputes every main score (nothing is trained).
Writes evidence.json next to this file and embeds it into ../scenes.py and ../vertical/scenes.py between the EVIDENCE
markers. Every number is checked against EXPECT and every phrase the beat sheet uses for them: on any difference it stops.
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
from rl_autoscaler.data import DATASETS, episodes, load

HERE = Path(__file__).resolve().parent
REEL = HERE.parent
REPO = Path.home() / "code" / "rl-autoscaler"
RES = REPO / "results"
SOURCE_COMMIT, BASE_COMMIT = "1cc0a23", "aea2690"
BOOTS = (0, 3, 6)
PANELS = ("huawei/val", "azure/val", "huawei2025/val")
NAMES = {"huawei/val": "Huawei 2023", "azure/val": "Azure", "huawei2025/val": "Huawei 2025"}
FOLDERS = {"original": "ppo-forecast-1d", "check": "ppo-forecast-1d-more", "finetuned": "ppo-forecast-1d-finetuned"}
RESULTS = "evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json"
APP, APP_DATASET, READ_BOOT, DAYS_SHOWN = "pri-60", "huawei-private", 3, 10   # the example app (B03 to B05)

EXPECT = {
    "pytest": 31,
    "steps": 3_000_000, "finetune_steps": 300_000, "first_scored_day": 8,
    "penalties": (0.01, 0.03, 0.1, 0.3, 1.0), "seeds": (0, 1, 2), "agents": 15,
    "val_apps": {"Azure": 12, "Huawei 2023": 8, "Huawei 2025": 7}, "copies": 405, "train_apps": 61,
    "finetune_days": [2, 7],
    "scored_days": {"azure": [8, 10], "huawei-public": [8, 19], "huawei-private": [8, 26], "huawei2025": [8, 24]},
    "targets": (76, 0.2, 0.95),
    # main score (IQM over 15 runs of the median over apps), boots 0 / 3 / 6, rounded as shown
    "scores": {"original": {"Huawei 2023": [-8.7, -5.6, -3.5], "Azure": [2.9, 9.1, 10.1], "Huawei 2025": [21.3, 29.2, 13.7]},
               "check": {"Huawei 2023": [-6.8, -6.9, -3.6], "Azure": [2.8, 6.9, 6.8], "Huawei 2025": [29.0, 28.0, 9.5]},
               "finetuned": {"Huawei 2023": [-16.3, -15.2, -11.0], "Azure": [0.9, 2.9, 3.6], "Huawei 2025": [13.9, 10.1, 3.1]}},
    "finetuned_better_huawei2023": [14, 15, 14],
    "words": {"finetuned": (11, 16), "check": (4, 7)},
    "peak_hours": (8, 9), "peak_days": (24, 26),
}


def check(name, got, want):
    if got != want:
        sys.exit(f"STOP: {name}: computed {got!r}, expected {want!r}")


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


def days_of(split, dataset, history):
    """Day numbers per app of a split, from data.episodes' own episode names ("{app} day {d}")."""
    out = {}
    for name, _ in episodes(split, dataset, history, cost=False):
        app, d = name.rsplit(" day ", 1)
        out.setdefault(app, []).append(int(d))
    return out


if __name__ == "__main__":
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, check=True).stdout
    status_before = git("status", "--porcelain", "--ignored")
    head, subject = git("rev-parse", "--short", "HEAD").strip(), git("log", "-1", "--format=%s").strip()
    dirty = git("status", "--porcelain").splitlines()
    source = "PENDING" if dirty else head
    check("source commit (clean tree)", source, SOURCE_COMMIT)
    check("parent commit", git("rev-parse", "--short", "HEAD~1").strip(), BASE_COMMIT)
    assert not list(RES.glob("**/*.test.json")) and not (RES / "test-log.tsv").exists(), "a test set has been scored"
    README = (REPO / "README.md").read_text()
    MT = (REPO / "scripts/modal_train.py").read_text()

    # ---- 1. what fine-tuning is here (B02, B06): a copy of a trained agent, more steps of the same PPO on one app's
    # earlier days; the check: the same extra steps on the training apps
    num = lambda name: int(re.search(rf"^{name} = ([\d_]+)", MT, re.M).group(1).replace("_", ""))
    check("STEPS", num("STEPS"), EXPECT["steps"])
    check("FINETUNE_STEPS", num("FINETUNE_STEPS"), EXPECT["finetune_steps"])
    check("FIRST_SCORED_DAY", num("FIRST_SCORED_DAY"), EXPECT["first_scored_day"])
    for phrase in ('meta, model = load_model(folder, name)',
                   'if app_name(n) == app_id and int(n.rsplit(" ", 1)[1]) < FIRST_SCORED_DAY]',
                   'model = finetune(model, days, meta["penalty"], meta["seed"], FINETUNE_STEPS, config)',
                   'traffic = real_traffic(tuple(DOMAINS[d] for d in TRAIN_ON["all"]), config.history_days, cost=True)',
                   'model = finetune(model, traffic, meta["penalty"], meta["seed"], FINETUNE_STEPS, config)',
                   'assert VARIANTS[variant].history_days == 1, "fine-tuning needs a variant that reads only yesterday"',
                   'return replace(VARIANTS[variant], boot_delays=(boot,), history_days=7)',
                   'TRAIN_ON = {"all": ("azure", "huawei"),',
                   "on the training apps the model was trained on (Azure and Huawei 2023) instead of one app"):
        assert " ".join(phrase.split()) in " ".join(MT.split()), f"STOP: modal_train.py no longer says {phrase!r}"
    fsrc = inspect.getsource(tr.finetune)
    assert "Same PPO settings as the shared run" in fsrc and "model.learn(total_timesteps=steps)" in fsrc
    assert "config = replace(config, late_penalty=late_penalty)" in fsrc
    check("forecast-1d reads one history day", tr.VARIANTS["forecast-1d"].history_days, 1)
    check("HPA scored with 7 history days", tr.CALIBRATED.history_days, 7)
    train_apps = sum(len(load(d)[1]["train_apps"]) for k in ("azure", "huawei") for d in tr.DOMAINS[k])
    check("training apps of the original (Azure + Huawei 2023)", train_apps, EXPECT["train_apps"])

    # ---- 2. the days (B04): each copy trains on its app's days before day 8, and every policy is scored on days 8 onward
    val_apps, ft_days, scored = {}, set(), {}
    for panel in PANELS:
        data = panel.split("/")[0]
        val_apps[NAMES[panel]] = 0
        for d in ev.DATA[data]:
            one = days_of("val", d, tr.VARIANTS["forecast-1d"].history_days)
            seven = days_of("val", d, 7)
            check(f"{d} validation apps", sorted(one), sorted(load(d)[1]["val_apps"]))
            val_apps[NAMES[panel]] += len(one)
            for app, days in one.items():
                ft_days.add(tuple(x for x in days if x < EXPECT["first_scored_day"]))
            spans = {(min(v), max(v), len(v)) for v in seven.values()}
            assert len(spans) == 1, d
            lo, hi, n = spans.pop()
            assert n == hi - lo + 1
            scored[d] = [lo, hi]
    check("validation apps", val_apps, EXPECT["val_apps"])
    check("fine-tuning days (every app)", sorted(ft_days), [tuple(range(EXPECT["finetune_days"][0], EXPECT["finetune_days"][1] + 1))])
    check("scored days", scored, EXPECT["scored_days"])
    copies = sum(val_apps.values()) * EXPECT["agents"]
    check("copies", copies, EXPECT["copies"])

    # ---- 3. the run folders: 15 agents each; the copies and the check runs are made from them
    runs = {}
    for role, folder in FOLDERS.items():
        rs = [json.loads(p.read_text()) for p in run_files(folder)]
        check(f"{folder}: penalties x seeds", (tuple(sorted({r["penalty"] for r in rs})), tuple(sorted({r["seed"] for r in rs})),
                                              len(rs)), (EXPECT["penalties"], EXPECT["seeds"], EXPECT["agents"]))
        runs[role] = ev.load_runs(RES / folder, False)
        check(f"{folder}: run files", len(runs[role]), EXPECT["agents"])
    for r in runs["original"]:
        check("original steps", r["steps"], EXPECT["steps"])
        assert r["forecast"] == 1
    for r in runs["finetuned"]:
        assert r["finetune_steps"] == EXPECT["finetune_steps"] and r["base"] == FOLDERS["original"] and r["variant"] == "forecast-1d"
        n = {p: len(r[f"{p}/boot-0"]["apps"]) for p in PANELS}
        check("apps per fine-tuned model", sum(n.values()), sum(EXPECT["val_apps"].values()))
    for r in runs["check"]:
        assert r["more_steps"] == EXPECT["finetune_steps"] and r["base"] == FOLDERS["original"]
    check("copies on file", sum(len(r[f"{p}/boot-0"]["apps"]) for r in runs["finetuned"] for p in PANELS), EXPECT["copies"])

    # ---- 4. every main score, recomputed: HPA at 76 targets on the validation apps (evaluate.py's own functions),
    # each app against HPA alone at the policy's own cost, the median over apps per run, the IQM over the 15 runs
    check("HPA targets (count, first, last)", (len(ev.TARGETS), ev.TARGETS[0], ev.TARGETS[-1]), EXPECT["targets"])
    stored = json.loads((RES / RESULTS).read_text())
    jobs = [(p, b, t) for p in PANELS for b in BOOTS for t in ev.TARGETS]
    with Pool() as pool:
        hpa = dict(pool.map(ev.hpa_eval, jobs))
    scores, better, per_run = {}, {}, {}
    for role, folder in FOLDERS.items():
        scores[role], better[role], per_run[role] = {}, {}, {}
        for p in PANELS:
            iq, bt, pr = [], [], []
            for b in BOOTS:
                key, shared = f"{p}/boot-{b}", {t: hpa[(p, b, t)] for t in ev.TARGETS}
                apps = sorted(shared[ev.TARGETS[0]])
                for r in runs[role]:
                    check(f"{folder} {key} apps", sorted(r[key]["apps"]), apps)
                    for a in apps:   # rule two: the same app, the same days, the same requests as HPA
                        assert np.allclose(r[key]["apps"][a][3:], shared[ev.TARGETS[0]][a][3:], rtol=1e-9), (folder, key, a)
                with np.errstate(all="ignore"):
                    s = [float(np.nanmedian([ev.change(ev.point(r[key]["apps"][a]), [ev.point(shared[t][a]) for t in ev.TARGETS])
                                             for a in apps])) for r in runs[role]]
                m = stored[f"{folder}/{key}"]["main"]
                assert np.isclose(ev.iqm(s), m["iqm_pct"], atol=1e-9), (folder, key, ev.iqm(s), m["iqm_pct"])
                assert np.allclose(s, m["per_run"], atol=1e-9) and sum(x < 0 for x in s) == m["runs_better"], (folder, key)
                iq.append(m["iqm_pct"])
                bt.append(m["runs_better"])
                pr.append([round(x, 2) for x in s])
            scores[role][NAMES[p]], better[role][NAMES[p]], per_run[role][NAMES[p]] = iq, bt, pr
        for p in PANELS:
            check(f"{role} {NAMES[p]} (boots 0/3/6)", [round(v, 1) for v in scores[role][NAMES[p]]], EXPECT["scores"][role][NAMES[p]])
    check("fine-tuned runs better of 15, Huawei 2023", better["finetuned"]["Huawei 2023"], EXPECT["finetuned_better_huawei2023"])
    assert all(stored[f"{FOLDERS['finetuned']}/huawei/val/boot-{b}"]["main"]["passes"] for b in BOOTS)
    h = scores["finetuned"]["Huawei 2023"]
    check("fine-tuned, Huawei 2023: fewer late requests, in %", (round(-max(h)), round(-min(h))), EXPECT["words"]["finetuned"])
    c = scores["check"]["Huawei 2023"]
    check("check, Huawei 2023: fewer late requests, in %", (round(-max(c)), round(-min(c))), EXPECT["words"]["check"])
    o = scores["original"]["Huawei 2023"]
    moved_check = [abs(x - y) for x, y in zip(c, o)]
    moved_ft = [y - x for x, y in zip(h, o)]
    assert max(moved_check) < 2 and min(moved_ft) > 7, (moved_check, moved_ft)   # "the check barely moved"
    for p in ("Azure", "Huawei 2025"):   # closer to HPA at every boot delay, still behind it
        assert all(0 < f < g for f, g in zip(scores["finetuned"][p], scores["original"][p])), p

    # ---- 5. the example app (B03, B04): one Huawei Cloud 2023 validation app; its busiest hour repeats each day
    reqs, meta = load(APP_DATASET)
    assert APP in meta["val_apps"] and DATASETS[APP_DATASET] == "huawei2023_private"
    t1 = meta["train_days"][1]
    hourly = reqs[APP][:t1 * 1440].reshape(t1, 24, 60).mean(2)   # validation apps use training days only
    peaks = [int(x) for x in hourly.argmax(1)]
    same = sum(x in EXPECT["peak_hours"] for x in peaks)
    check("days whose busiest hour is 8:00 or 9:00 (of all)", (same, t1), EXPECT["peak_days"])
    check("busiest hour, days shown", all(x in EXPECT["peak_hours"] for x in peaks[:DAYS_SHOWN]), True)
    example_app = {"app": APP, "name": "Huawei Cloud 2023", "days_shown": DAYS_SHOWN,
                   "hourly": [int(round(v)) for v in hourly[:DAYS_SHOWN].ravel()], "peak_hours": peaks,
                   "peak_same": same, "days": t1, "scored_days": scored[APP_DATASET]}
    for r in runs["finetuned"]:
        check("example app: scored days", r[f"huawei/val/boot-{READ_BOOT}"]["apps"][APP][4], t1 - EXPECT["first_scored_day"] + 1)

    # ---- 6. the reading (B05): HPA's curve on the example app at boot 3, and the fine-tuned copy with the median score there
    key, shared = f"huawei/val/boot-{READ_BOOT}", {t: hpa[("huawei/val", READ_BOOT, t)] for t in ev.TARGETS}
    curve = [ev.point(shared[t][APP]) for t in ev.TARGETS]
    on_app = [ev.change(ev.point(r[key]["apps"][APP]), curve) for r in runs["finetuned"]]
    k = int(np.argsort(on_app)[len(on_app) // 2])
    me = ev.point(runs["finetuned"][k][key]["apps"][APP])
    at = ev.rule_late_at(me["cost_per_day"], [curve])
    assert np.isclose(100 * (me["late_pct"] / at - 1), on_app[k]) and on_app[k] < 0
    assert all(q["cost_per_day"] < p["cost_per_day"] and q["late_pct"] >= p["late_pct"] for p, q in zip(curve, curve[1:]))
    reading = {"boot": READ_BOOT, "penalty": runs["finetuned"][k]["penalty"], "seed": runs["finetuned"][k]["seed"],
               "curve": [[t, round(p["cost_per_day"] / 1440, 3), round(p["late_pct"], 4)] for t, p in zip(ev.TARGETS, curve)],
               "copy": [round(me["cost_per_day"] / 1440, 3), round(me["late_pct"], 4)], "hpa_late_at": round(at, 4),
               "change": round(on_app[k], 2), "copies_below_curve": int(sum(x < 0 for x in on_app))}

    # ---- 7. the README says the same
    readme('Each of the 15 "forecast, 1 day" agents is copied once per validation app (405 copies).')
    readme("Each copy trains 300,000 more steps on its app's days 2 to 7, then is scored on that app's days 8 onward")
    readme("The check row trains the same agents 300,000 more steps on the training apps instead of one app.")
    readme("The check row barely moves, so the gain comes from the app's own past, not from training longer.")
    readme("brings Azure and Huawei 2025 closer to HPA, still above it")
    readme("Azure traffic often does not repeat from one day to the next")
    for label, role in (("Forecast input, 1 day of history", "original"), ("Check: 300,000 more steps on the training apps", "check"),
                        ("Fine-tuned on each app's days 2 to 7", "finetuned")):
        row = re.findall(r"^\| " + re.escape(label) + r" \| (.*) \| (.*) \| (.*) \|$", README, re.M)
        assert row, label
        for p, cell in zip(("Huawei 2023", "Azure", "Huawei 2025"), row[-1]):
            check(f"README {label} {p}", [float(x.replace("**", "")) for x in cell.split(" / ")], EXPECT["scores"][role][p])

    # ---- 8. the words: the beat sheet says exactly these numbers, and nothing the brief rules out
    sheet = json.loads((REEL / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    props = {b["beat_id"]: json.dumps(b["shot"].get("remotion", {}).get("props", {}), ensure_ascii=False) for b in sheet["beats"]}
    phrases = [
        ("B00", said, "Hi, I am Laksh D., and this video is about "),
        ("B00", said, "The voice is an artificial intelligence, or AI, voice; the project is my own work, built with help from Claude Code."),
        ("B00", props, "scoring 405 fine-tuned copies"),
        ("B02", said, "copy a model trained on many examples"), ("B02", said, "Same model, same settings; only the data changes."),
        ("B02", said, "Like a new hire"),
        ("B03", said, "reinforcement learning, or RL"), ("B03", said, "at the same time each day"),
        ("B04", said, "days two to seven"), ("B04", said, "days eight onward"),
        ("B05", said, "Kubernetes Horizontal Pod Autoscaler, or HPA"), ("B05", said, "seventy-six targets"),
        ("B05", said, "same app and days"), ("B05", said, "at the same cost"),
        ("B06", said, "the same extra steps, on general data"),
        ("B07", said, "four hundred and five copies, fifteen agents times twenty-seven apps"),
        ("B07", said, "eleven to sixteen percent fewer late requests than HPA at the same cost"),
        ("B07", said, "The check barely moved: four to seven percent."),
        ("B08", said, "got closer to HPA but stayed behind"),
        ("B11", said, "At Humanitarians AI."),
    ]
    for bid, where, phrase in phrases:
        assert phrase in where[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (REEL / "scenes.py").read_text(), flags=re.S)
    docs = "".join((REEL / d).read_text() for d in ("FACTCHECK.md", "SOURCES.md", "BUILD-PROMPT.md", "BUILD-LOG.md",
                                                     "SHOTLIST.md", "PROMPTS.md") if (REEL / d).exists())
    shown = json.dumps(sheet, ensure_ascii=False) + scenes_src
    assert "\u2014" not in shown + docs + Path(__file__).read_text(), "STOP: an em dash"
    for banned in ("Dhamija", "dhamija", "Week", "last week", "Last week", "morning", "NASA", "BurstGPT", "Dhruv", "Dev S"):
        assert banned not in shown, f"STOP: the reel says {banned!r}"
    assert not re.search(r"week (of|\d)|\d+(st|nd|rd|th)? week|week (one|two|three|four|five|six)", shown, flags=re.I), "a week number"
    check("fellow", sheet["metadata"]["fellow"], "Laksh D.")

    pytest = (HERE / "pytest_stdout.txt").read_text()
    m = re.search(r"(\d+) passed", pytest)
    check("pytest", (int(m.group(1)) if m else None, " failed" in pytest), (EXPECT["pytest"], False))

    inputs = (["README.md", "scripts/evaluate.py", "scripts/modal_train.py", "src/rl_autoscaler/env.py",
               "src/rl_autoscaler/data.py", "src/rl_autoscaler/train.py", "src/rl_autoscaler/policies.py", f"results/{RESULTS}"]
              + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.json"))
              + sorted(str(p.relative_to(REPO)) for p in (REPO / "data").glob("*.csv.gz"))
              + sorted(str(p.relative_to(REPO)) for f in FOLDERS.values() for p in run_files(f)))
    evidence = {
        "source": source, "base_commit": BASE_COMMIT, "source_subject": subject,
        "input_sha256": {p: sha(REPO / p) for p in inputs},
        "steps": EXPECT["steps"], "finetune_steps": EXPECT["finetune_steps"], "first_scored_day": EXPECT["first_scored_day"],
        "train_apps": train_apps, "val_apps": val_apps, "copies": copies, "agents": EXPECT["agents"],
        "finetune_days": EXPECT["finetune_days"], "scored_days": scored,
        "targets": [len(ev.TARGETS), round(ev.TARGETS[0] * 100), round(ev.TARGETS[-1] * 100)],
        "boots": list(BOOTS), "scores": {r: {p: [round(v, 2) for v in vs] for p, vs in s.items()} for r, s in scores.items()},
        "better": better, "per_run": per_run, "example_app": example_app, "reading": reading,
        "pytest": f"{m.group(1)} passed",
    }
    assert git("status", "--porcelain", "--ignored") == status_before, "STOP: the repo changed during the run"
    (HERE / "evidence.json").write_text(json.dumps(evidence, indent=1))
    slim = {k: v for k, v in evidence.items() if k not in ("input_sha256", "source_subject", "per_run")}
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(slim, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for scenes in (REEL / "scenes.py", REEL / "vertical" / "scenes.py"):
        if scenes.exists():
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, scenes.read_text(), flags=re.S))
    print(json.dumps({r: {p: [round(v, 1) for v in vs] for p, vs in s.items()} for r, s in scores.items()}))
    print("better", json.dumps(better))
    print("example app", {k: example_app[k] for k in ("app", "peak_same", "days", "scored_days")}, "peaks", peaks)
    print("reading", {k: v for k, v in reading.items() if k != "curve"})
    print(f"rl-autoscaler @ {source} (parent {BASE_COMMIT}); {len(inputs)} inputs hashed; every expected number matches")
