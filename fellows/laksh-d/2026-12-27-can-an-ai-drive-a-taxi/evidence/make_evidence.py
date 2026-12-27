"""Evidence for can-an-ai-drive-a-taxi: every number on screen, checked against its source, then embedded in scenes.py.

Reads ~/code/rl-taxi-driver (README.md, data/first_look.json), read only. No network, no single trips, no driver data.
Usage: python3 evidence/make_evidence.py [--preview FILE]
  --preview FILE  stand-in for first_look.json while it is still being written; never for a final render.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REEL = HERE.parent
REPO = Path.home() / "code" / "rl-taxi-driver"
HOURS = ("Wednesday 8:00", "Wednesday 19:00", "Saturday 23:00")
# the values the narration and the screen were written for
EXPECT = {"trips_2013": 173_179_759, "hours": {19: 29_997, 5: 4_757}, "ratio": 6, "zones": 263,
          "busiest": {"Wednesday 8:00": [4075, -7399], "Wednesday 19:00": [4076, -7397], "Saturday 23:00": [4073, -7399]}}
DOWNTOWN, UPTOWN = 4073, 4077      # rows at or below about 14th Street; rows at or above about 65th Street
LATS, LONS = (4070, 4082), (-7402, -7393)   # the window scenes.py draws


def check(what, got, want):
    assert got == want, f"STOP: {what}: got {got!r}, the reel says {want!r}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", type=Path)
    preview = ap.parse_args().preview
    source = preview or REPO / "data" / "first_look.json"
    raw, readme = source.read_text(), (REPO / "README.md").read_text()
    d = json.loads(raw)
    flat = " ".join(readme.split())

    # 1. the totals
    check("trips in 2013", d["trips_2013"], EXPECT["trips_2013"])
    v = d["mean_trips_by_hour"]
    check("hours", len(v), 24)
    hi, lo = v.index(max(v)), v.index(min(v))
    check("busiest and quietest hour", {hi: v[hi], lo: v[lo]}, EXPECT["hours"])
    check("busiest / quietest", round(v[hi] / v[lo]), EXPECT["ratio"])

    # 2. the maps: share of each hour's pickups per square; squares under 0.1% are not drawn
    check("map hours", tuple(d["pickup_maps"]), HOURS)
    maps, area = {}, {}
    for name, cells in d["pickup_maps"].items():
        total = sum(n for _, _, n in cells)
        sq = [(round(la * 100), round(lo_ * 100), n) for la, lo_, n in cells]
        best = max(sq, key=lambda c: c[2])
        check(f"busiest square, {name}", [best[0], best[1]], EXPECT["busiest"][name])
        inside = [c for c in sq if LATS[0] <= c[0] <= LATS[1] and LONS[0] <= c[1] <= LONS[1]]
        maps[name] = {"busiest": [best[0], best[1]],
                      "cells": [[a, b, round(100 * n / total, 3)] for a, b, n in inside if 100 * n / total >= 0.1]}
        area[name] = {"downtown": 100 * sum(n for a, _, n in inside if a <= DOWNTOWN) / total,
                      "uptown": 100 * sum(n for a, _, n in inside if a >= UPTOWN) / total,
                      "window": 100 * sum(n for _, _, n in inside) / total,
                      "top_two": [[a, b] for a, b, _ in sorted(sq, key=lambda c: -c[2])[:2]]}
    w8, w19, s23 = (area[h] for h in HOURS)
    assert w8["uptown"] > w19["uptown"] > s23["uptown"], "STOP: uptown share"
    assert s23["downtown"] > 1.5 * max(w8["downtown"], w19["downtown"]), "STOP: Saturday is not more downtown"
    assert all(a <= DOWNTOWN for a, _ in s23["top_two"]), "STOP: the busiest Saturday squares are not downtown"
    assert all(DOWNTOWN < a < UPTOWN for a, _ in w19["top_two"]), "STOP: the busiest evening squares are not in Midtown"

    # 3. the plan: the README still says what the reel says
    for phrase in ("No simulator or agent yet", "173,179,759 trips in 2013", "19:00 has about 6 times the trips of 5:00 (29,997 against 4,757",
                   "The Open Data copy has no driver ID. The shifts need the public-records release.", "| Yes, hashed |", "(263)",
                   "| Agent chooses | Stay, or drive to a neighbouring zone |", "| Reward | Fare plus recorded tip, minus driving cost |",
                   "time left in the shift", "January to October 2013 for training", "November and December are opened once, at the end",
                   "same start zone, start time and shift length",
                   "make the simulated driver follow real drivers' own zone choices", "The records show rides that happened"):
        assert phrase in flat, f"STOP: README no longer says {phrase!r}"

    # 4. the words
    sheet = json.loads((REEL / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    for bid, phrase in (("B00", "Hi, I am Laksh D., and this video is about "), ("B00", "artificial intelligence, or AI"),
                        ("B00", "The voice is an AI voice; the project is my own work, built with help from Claude Code."),
                        ("B02", "a hundred and seventy-three million yellow taxi trips"), ("B02", "A public-records release of that year adds a coded ID"),
                        ("B03", "seven in the evening is the busiest"), ("B03", "five in the morning is the quietest"), ("B03", "about six times"),
                        ("B04", "Pickups are rides that happened"), ("B05", "reinforcement learning, or RL"),
                        ("B06", "January to October. November and December are the test, opened only once"),
                        ("B08", "There is no agent yet, and no results."), ("B11", "At Humanitarians AI.")):
        assert phrase in said[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (REEL / "scenes.py").read_text(), flags=re.S)
    shown = json.dumps(sheet, ensure_ascii=False) + scenes_src
    docs = "".join((REEL / f"{n}.md").read_text() for n in ("FACTCHECK", "SOURCES", "PROMPTS", "SHOTLIST", "BUILD-PROMPT", "BUILD-LOG") if (REEL / f"{n}.md").exists()) + Path(__file__).read_text()
    assert chr(0x2014) not in shown + docs, "STOP: an em dash"
    for banned in ("Dham" + "ija", "dham" + "ija", "/Us" + "ers/"):
        assert banned not in shown + docs, f"STOP: {banned!r}"
    assert not re.search(r"\blast week|\bweek \d|first (ever|to)\b", shown, flags=re.I), "STOP: a week number or a first claim"

    sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
    ev = {"source": "PREVIEW" if preview else "data/first_look.json", "input_sha256": {"first_look": sha(raw), "README.md": sha(readme)},
          "trips_2013": d["trips_2013"], "mean_trips_by_hour": v, "busiest_hour": hi, "quietest_hour": lo,
          "hour_ratio": round(v[hi] / v[lo]), "zones": EXPECT["zones"], "maps": maps,
          "area_share_percent": {k: {a: (round(x, 1) if isinstance(x, float) else x) for a, x in s.items()} for k, s in area.items()}}
    (HERE / "evidence.json").write_text(json.dumps(ev, indent=1) + "\n")
    slim = {k: x for k, x in ev.items() if k not in ("input_sha256", "area_share_percent", "source")}
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(slim, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for f in (REEL / "scenes.py", REEL / "vertical" / "scenes.py"):
        if f.exists():
            f.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, f.read_text(), flags=re.S))
    print(ev["source"], "every number matches;", json.dumps(ev["area_share_percent"]))


if __name__ == "__main__":
    main()
