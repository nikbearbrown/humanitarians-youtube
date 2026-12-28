"""Compute every number the video shows, from the rl-autoscaler working tree (read only).

Run from the rl-autoscaler checkout, in its venv:
  cd ~/code/rl-autoscaler && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=scripts:src .venv/bin/python <reel>/evidence/make_evidence.py
The source is the clean checkout of SOURCE_COMMIT (asserted), with the SHA-256 of every input file. The selection
rule before the fix is read from BEFORE_FIX (git show), the commit the fix was built on. Nothing in the repo is written: no results file, no cache (PYTHONDONTWRITEBYTECODE).

What it reads, and what it never reads:
- the selection code and metadata, now and at BEFORE_FIX (git show, read only): the leak and its fix;
- the README lines the narration quotes;
- validation results only: results/evaluate-val.json, recomputed here from the run files with evaluate.py's own
  functions (HPA re-run on the validation apps, training days only). The test sets are never opened or scored: no evaluate.py --test, no *.test.json, results/test-log.tsv is
  only checked for existence, never read.
Any difference from the values the narration was written for stops with an error. Writes evidence.json next to this
file and embeds it into ../scenes.py and ../vertical/scenes.py between the EVIDENCE markers.
"""

import hashlib
import json
import re
import subprocess
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import evaluate as ev
from rl_autoscaler.data import DATASETS

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "code" / "rl-autoscaler"
SOURCE_COMMIT = "c1b4565"   # "Calibrated servers, rebuilt data with a validation group, Huawei 2025"
BEFORE_FIX = "67df2c1"      # its parent: "Correct the BurstGPT note: ...", app selection still read every day
VAL_FILE = REPO / "results/evaluate-val.json"
RUNS = "ppo-rebuild-all"

# The numbers and words the narration was written for.
EXPECTED = {
    "azure": {"apps": 67, "train": 35, "val": 12, "test": 20, "train_days": [1, 10], "test_days": [11, 14]},
    "huawei": {"functions": 49, "train": 26, "val": 8, "test": 15, "unseen_days": 7},
    "ranges": {"huawei": [-12.7, -20.4, -7.5], "azure": [-0.3, -1.7, 10.4]},
    "samples": 1000, "runs_3pen": 9,
}
README_LIMIT = ("The Huawei steadiness check looked at every day, including the unseen days, and dropped one function "
                "only for a spike on those days.")
README_FIX = "judged on the training days only"
README_GUARD = ("The test sets are scored once, at the end (`modal_train.py --final`, then `evaluate.py --test`), and "
                "every look at them is logged in `results/test-log.tsv`.")
README_CHOICES = "every design choice (late penalty, tuning, algorithm) is made on the validation apps, on training days only"


def sh(*args):
    return subprocess.run(args, cwd=REPO, capture_output=True, text=True, check=True).stdout


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def splits():
    """Group sizes from the data metadata (lists of names and day ranges; no traffic is read)."""
    meta = {k: json.loads((REPO / f"data/{DATASETS[k]}.json").read_text()) for k in ("azure", "huawei-public", "huawei-private")}
    a = meta["azure"]
    hw = [meta["huawei-public"], meta["huawei-private"]]
    out = {"azure": {"apps": sum(len(a[k]) for k in ("train_apps", "val_apps", "test_apps")), "train": len(a["train_apps"]),
                     "val": len(a["val_apps"]), "test": len(a["test_apps"]), "train_days": a["train_days"],
                     "test_days": a["test_days"]},
           "huawei": {"functions": sum(len(m[k]) for m in hw for k in ("train_apps", "val_apps", "test_apps")),
                      "train": sum(len(m["train_apps"]) for m in hw), "val": sum(len(m["val_apps"]) for m in hw),
                      "test": sum(len(m["test_apps"]) for m in hw)}}
    unseen = {m["test_days"][1] - m["test_days"][0] + 1 for m in hw}
    assert len(unseen) == 1, unseen
    out["huawei"]["unseen_days"] = unseen.pop()
    return out, meta


def leak(meta):
    """The selection rule before the fix (BEFORE_FIX) and now: which days it reads."""
    old = {f: sh("git", "show", f"{BEFORE_FIX}:{f}") for f in ("scripts/prepare_azure.py", "scripts/prepare_huawei.py",
                                                         "data/azure2019_http_apps.json", "data/huawei2023_public.json",
                                                         "data/huawei2023_private.json")}
    new = {f: (REPO / f).read_text() for f in old}
    code = {"azure_old": "x = series.to_numpy()", "azure_new": "x = series.to_numpy()[:, :TRAIN_DAYS * 1440]",
            "huawei_old": "days = x.shape[1] // 1440", "huawei_new": ["days = x.shape[1] // 1440 - TEST_DAYS",
                                                                       "x = x[:, :days * 1440]"]}
    az_old, az_new = old["scripts/prepare_azure.py"], new["scripts/prepare_azure.py"]
    hw_old, hw_new = old["scripts/prepare_huawei.py"], new["scripts/prepare_huawei.py"]
    sel = lambda src: src[src.index("def select"):src.index("def main")]
    # before: select() reads the whole series; now: training days only
    assert f"    {code['azure_old']}\n" in sel(az_old) and "TRAIN_DAYS" not in az_old
    assert f"    {code['azure_new']}\n" in sel(az_new) and "TRAIN_DAYS = 10  # days 11-14 are the unseen days" in az_new
    assert f"    {code['huawei_old']}\n" in sel(hw_old) and "x = x[:," not in sel(hw_old)
    assert all(f"    {c}\n" in sel(hw_new) for c in code["huawei_new"]) and "TEST_DAYS = 7" in hw_new
    assert "Every check reads the training days only" in sel(az_new) and "Every check reads the training days only" in sel(hw_new)
    # the steadiness check (99th percentile of every day vs the median day) is in both versions; only its days changed
    steady = "keep &= (ratio.max(1) <= 5) & (ratio.min(1) >= 0.05)"
    assert steady in sel(hw_old) and steady in sel(hw_new)
    sel_old = {k: json.loads(old[f"data/{v}.json"])["selection"] for k, v in
               (("azure", "azure2019_http_apps"), ("huawei_public", "huawei2023_public"), ("huawei_private", "huawei2023_private"))}
    sel_new = {"azure": meta["azure"]["selection"], "huawei_public": meta["huawei-public"]["selection"],
               "huawei_private": meta["huawei-private"]["selection"]}
    assert sel_old["azure"].startswith("HTTP traffic on all 14 days") and sel_old["huawei_public"].startswith("traffic on all 26 days")
    assert all(v.startswith("measured on the training days only") for v in sel_new.values()), sel_new
    readme = (REPO / "README.md").read_text()
    assert README_LIMIT in readme, "README Limits line changed"
    assert README_FIX in readme
    count = {"one": 1}[re.search(r"dropped (\w+) function only", README_LIMIT).group(1)]
    return {"code": code, "selection_old": sel_old, "selection_new": sel_new, "readme_limit": README_LIMIT,
            "readme_fix": README_FIX, "dropped_for_test_spike": count, "steadiness": "every day's 99th percentile "
            "within 0.05x-5x of the function's median day"}


def guard():
    """The test sets are locked: the commands that score them, and that nothing has scored them yet.
    The log is checked for existence only; it is never opened."""
    readme = (REPO / "README.md").read_text()
    assert README_GUARD in readme and README_CHOICES in readme
    mt, evs = (REPO / "scripts/modal_train.py").read_text(), (REPO / "scripts/evaluate.py").read_text()
    assert '--final FOLDER: score the saved models of a rebuild folder once on the test sets' in mt
    assert 'with open(ROOT / "results/test-log.tsv", "a") as log:  # every look at the test sets is on record' in mt
    assert 'assert not any("test" in p for p in panels), "test sets are scored only by --final"' in mt
    assert 'with open("results/test-log.tsv", "a") as log:' in evs and "if args.test:" in evs
    log = REPO / "results/test-log.tsv"
    test_files = list((REPO / "results").rglob("*.test.json"))   # names only, never opened
    return {"final": "modal_train.py --final", "test": "evaluate.py --test", "log": "results/test-log.tsv",
            "log_exists": log.exists(), "looks": 0 if not log.exists() else None, "test_json_files": len(test_files)}


def hpa_reference():
    """HPA at every target on the validation panels (evaluate.py's own jobs: training days of the validation apps)."""
    first = ev.load_runs(REPO / "results" / RUNS, False)[0]
    boots = sorted({int(k.rsplit("-", 1)[1]) for k in first if "/boot-" in k})
    jobs = [(p, b, t) for p in ev.VAL_PANELS for b in boots for t in ev.TARGETS]
    with Pool() as pool:
        evals, tunes = dict(pool.map(ev.hpa_eval, jobs)), dict(pool.map(ev.hpa_tune, jobs))
    return boots, evals, tunes


def ranges(boots, evals, tunes):
    """results/evaluate-val.json recomputed exactly as evaluate.py's main loop (same rng order), without writing it.
    'ppo-rebuild-all-3pen' there is ppo-rebuild-all at the three late penalties rppo-rebuild-all was trained on."""
    saved = json.loads(VAL_FILE.read_text())
    rppo = ev.load_runs(REPO / "results/rppo-rebuild-all", False)
    pens = sorted({r["penalty"] for r in rppo})
    runs = {"ppo-rebuild-all-3pen": [r for r in ev.load_runs(REPO / "results" / RUNS, False) if r["penalty"] in pens],
            "rppo-rebuild-all": rppo}
    panels = [p for p in ev.VAL_PANELS if all(any(k.startswith(p + "/") for k in r) for g in runs.values() for r in g)]
    rng = np.random.default_rng(0)
    out = {}
    for panel in panels:
        for b in boots:
            shared = {t: evals[(panel, b, t)] for t in ev.TARGETS}
            tune_ = {t: tunes[(panel, b, t)] for t in ev.TARGETS}
            tuned = []
            for penalty in ev.PENALTIES:
                choice = ev.per_app_choice(tune_, penalty)
                tuned.append({a: shared[choice[a]][a] for a in choice})
            apps = sorted(shared[ev.TARGETS[0]])
            for name, group in runs.items():
                key = f"{panel}/boot-{b}"
                out[f"{name}/{key}"] = dict(ev.compare([r[key]["apps"] for r in group], shared, tuned, apps, rng), apps=len(apps))
    assert set(out) == set(saved), (sorted(out), sorted(saved))
    for k, v in out.items():
        for ref in ("shared", "per-app"):
            assert np.isclose(v[ref]["iqm_pct"], saved[k][ref]["iqm_pct"]) and np.allclose(v[ref]["ci95"], saved[k][ref]["ci95"]), k
            assert (v[ref]["runs_better"], v[ref]["runs_compared"]) == (saved[k][ref]["runs_better"], saved[k][ref]["runs_compared"]), k
    pick = lambda panel: out[f"ppo-rebuild-all-3pen/{panel}/val/boot-0"]
    show = {p: {"iqm": round(pick(p)["shared"]["iqm_pct"], 1), "ci95": [round(c, 1) for c in pick(p)["shared"]["ci95"]],
                "apps": pick(p)["apps"], "runs_better": pick(p)["shared"]["runs_better"]} for p in ("huawei", "azure")}
    # The first compare() call (Azure validation, boot 0, first folder) draws its resamples first from the fresh
    # default_rng(0): these are the first three of the 1,000 resamples of the 12 Azure validation apps (B06 draws them).
    assert panels[0] == "azure/val" and boots[0] == 0 and next(iter(runs)) == "ppo-rebuild-all-3pen"
    r0 = np.random.default_rng(0)
    n = pick("azure")["apps"]
    draws = [np.bincount(r0.integers(n, size=n), minlength=n).tolist() for _ in range(3)]
    return {"samples": ev.SAMPLES, "runs": len(runs["ppo-rebuild-all-3pen"]), "penalties": pens, "boot": 0,
            "first_draws_azure": draws,
            "reference": "HPA with one target for every app (shared)", **show,
            "per_app_same_panels": {p: {"iqm": round(pick(p)["per-app"]["iqm_pct"], 1),
                                        "ci95": [round(c, 1) for c in pick(p)["per-app"]["ci95"]]} for p in ("huawei", "azure")}}


def inputs():
    files = ["README.md", "scripts/prepare_azure.py", "scripts/prepare_huawei.py", "scripts/modal_train.py",
             "scripts/evaluate.py", "scripts/frontier.py", "src/rl_autoscaler/data.py",
             "src/rl_autoscaler/train.py", "src/rl_autoscaler/env.py", "src/rl_autoscaler/policies.py",
             "results/evaluate-val.json"]
    files += [f"data/{v}{ext}" for k, v in DATASETS.items() if k not in ("nasa", "clarknet") for ext in (".json", ".csv.gz")]
    for folder in (RUNS, "rppo-rebuild-all"):
        files += sorted(str(p.relative_to(REPO)) for p in (REPO / "results" / folder).glob("*.json")
                        if not p.name.endswith(".test.json"))
    return {f: sha(REPO / f) for f in files}


if __name__ == "__main__":
    head = sh("git", "rev-parse", "--short", "HEAD").strip()
    assert head == SOURCE_COMMIT, f"rl-autoscaler HEAD is {head!r}, expected {SOURCE_COMMIT}"
    changed = sh("git", "status", "--porcelain").splitlines()
    assert not changed, f"rl-autoscaler is not a clean checkout: {changed}"
    S, meta = splits()
    L, G = leak(meta), guard()
    boots, evals, tunes = hpa_reference()
    R = ranges(boots, evals, tunes)
    got = {"azure": S["azure"], "huawei": S["huawei"], "ranges": {p: [R[p]["iqm"], *R[p]["ci95"]] for p in ("huawei", "azure")},
           "samples": R["samples"], "runs_3pen": R["runs"]}
    diff = {k: (got[k], v) for k, v in EXPECTED.items() if got[k] != v}
    assert not diff, f"STOP: computed numbers differ from the expected ones (computed, expected): {diff}"
    assert G["log_exists"] is False and G["test_json_files"] == 0, "the test sets have been scored: the video's claim is wrong"
    assert R["huawei"]["ci95"][1] < 0 < R["azure"]["ci95"][1] and R["azure"]["ci95"][0] < 0
    evidence = {"source": f"rl-autoscaler @ {SOURCE_COMMIT} (clean checkout); Azure Functions Trace 2019 "
                          "(CC-BY 4.0); Huawei Cloud traces 2023 (CC BY 4.0)",
                "splits": S, "leak": L, "guard": G, "ranges": R}
    (HERE / "evidence.json").write_text(json.dumps({**evidence, "source_state": {
        "commit": SOURCE_COMMIT, "commit_full": sh("git", "rev-parse", "HEAD").strip(), "clean": True,
        "before_fix_commit": BEFORE_FIX}, "inputs_sha256": inputs()}, indent=1))
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(evidence, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for scenes in (HERE.parent / "scenes.py", HERE.parent / "vertical" / "scenes.py"):
        if scenes.exists():
            scenes.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, scenes.read_text(), flags=re.S))
    print("splits", S)
    print("leak: dropped for a test-day spike (README):", L["dropped_for_test_spike"], "| old selection:", L["selection_old"]["azure"][:40])
    print("guard", G)
    print("ranges (IQM, 95% range, vs shared HPA, boot 0):", {p: (R[p]["iqm"], R[p]["ci95"], R[p]["apps"]) for p in ("huawei", "azure")},
          "per-app:", R["per_app_same_panels"])
    print("evaluate-val.json reproduced exactly; inputs hashed:", len(inputs()))
