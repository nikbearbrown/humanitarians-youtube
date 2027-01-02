"""Evidence for "Building a City for an AI Taxi Driver": the made-up taxi example, computed exactly, then embedded in scenes.py.

The three-zone city below is invented for this video. Averages come from listing both outcomes of a choice (a ride, or no ride)
with exact fractions. Reads ~/code/rl-taxi-driver/README.md, read only, for the plan. No network, no data.
Usage: python3 evidence/make_evidence.py
"""
import hashlib
import json
import re
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
REEL = HERE.parent
REPO = Path.home() / "code" / "rl-taxi-driver"

# MADE UP. From the station: driving cost in dollars, chance of a ride (in 10), fare in dollars.
WORLD = {"park": {"drive": 4, "chance": 8, "fare": 10},
         "station": {"drive": 0, "chance": 5, "fare": 12},
         "airport": {"drive": 12, "chance": 2, "fare": 40}}
EASY_AIRPORT = 8                                    # the same world, with airport rides too easy to find
STEPS = (("park", True), ("station", False))    # the two steps shown: place, and whether a ride came
# what the narration and the screen say
EXPECT = {"rides": {"station": F(1, 2), "park": F(4, 5), "airport": F(1, 5)},
          "money": {"station": 6, "park": 4, "airport": -4},
          "easy_money": {"station": 6, "park": 4, "airport": 20},
          "totals": [6, 6]}


def check(what, got, want):
    assert got == want, f"STOP: {what}: got {got!r}, the reel says {want!r}"


def average(world, reward):
    """Exact average reward of each choice: every outcome (ride, no ride) times its chance."""
    out = {}
    for place, z in world.items():
        p = F(z["chance"], 10)
        out[place] = sum(chance * reward(z, ride) for ride, chance in ((1, p), (0, 1 - p)))
    return out


def per_ride(z, ride):
    return ride


def fare_minus_cost(z, ride):
    return ride * z["fare"] - z["drive"]


def best(values):
    top = [k for k, v in values.items() if v == max(values.values())]
    assert len(top) == 1, f"STOP: a tie: {top}"
    return top[0]


def best_first_choice(world, reward, steps):
    """The best first choice from the station in a shift of this many steps, looking ahead exactly.

    A ride ends at the station; with no ride the taxi is still where it waited, and waiting there again costs nothing.
    From the park or the airport it can wait or go back to the station (same driving cost); the example has no other road.
    """
    value = {place: F(0) for place in world}
    first = None
    for _ in range(steps):
        def q(at, to):
            z = dict(world[to], drive=0 if at == to else world[to if at == "station" else at]["drive"])
            p = F(z["chance"], 10)
            return p * (reward(z, 1) + value["station"]) + (1 - p) * (reward(z, 0) + value[to])
        first = best({to: q("station", to) for to in world})
        value = {at: max(q(at, to) for to in (world if at == "station" else {at, "station"})) for at in world}
    return first


def main():
    easy = {k: dict(v) for k, v in WORLD.items()}
    easy["airport"]["chance"] = EASY_AIRPORT

    # 1. the averages for one choice
    rides, money, easy_money = average(WORLD, per_ride), average(WORLD, fare_minus_cost), average(easy, fare_minus_cost)
    check("average rides", rides, EXPECT["rides"])
    check("average fare minus driving cost", money, EXPECT["money"])
    check("the same, airport too easy", easy_money, EXPECT["easy_money"])

    # 2. the two rewards pick different actions, and the easy world picks a losing one
    picks = {"per_ride": best(rides), "money": best(money), "easy_money": best(easy_money)}
    check("best choices", picks, {"per_ride": "park", "money": "station", "easy_money": "airport"})
    assert picks["per_ride"] != picks["money"], "STOP: both rewards pick the same action"
    assert money[picks["easy_money"]] < 0, "STOP: the easy world's choice does not lose money"

    # 3. looking ahead over a whole shift does not change any of the three picks
    for n in range(1, 21):
        got = {"per_ride": best_first_choice(WORLD, per_ride, n), "money": best_first_choice(WORLD, fare_minus_cost, n),
               "easy_money": best_first_choice(easy, fare_minus_cost, n)}
        check(f"best first choice in a shift of {n} steps", got, picks)

    # 4. the two steps on screen
    steps, total = [], 0
    for place, ride in STEPS:
        z = WORLD[place]
        total += fare_minus_cost(z, ride)
        steps.append({"place": place, "drive": z["drive"], "ride": z["fare"] * ride, "total": total})
    check("running totals", [s["total"] for s in steps], EXPECT["totals"])

    # 5. the idea still matches the project's plan
    readme = (REPO / "README.md").read_text()
    flat = " ".join(readme.split())
    for phrase in ("No simulator or agent yet", "| Agent sees | Its zone, the time, the day of week, time left in the shift |",
                   "| Agent chooses | Stay, or drive to a neighbouring zone |", "| Reward | Fare plus recorded tip, minus driving cost |",
                   "| Rides | Replayed from the real trips of that day |", "| Episode | One shift |", "| Yes, hashed |",
                   "They are used only to group trips into shifts", "Simulator check, before any agent result:",
                   "make the simulated driver follow real drivers' own zone choices", "Its earnings must match what those drivers really earned"):
        assert phrase in flat, f"STOP: README no longer says {phrase!r}"

    # 6. the words
    sheet = json.loads((REEL / "beat_sheet.json").read_text())
    said = {b["beat_id"]: b["narration_text"] for b in sheet["beats"]}
    word = {2: "two", 4: "four", 6: "six", 8: "eight", 10: "ten", 20: "twenty"}
    d, a = WORLD["park"], WORLD["airport"]
    for bid, phrase in (("B00", "Hi, I am Laksh D., and this video is about building a city for an artificial intelligence, or AI, taxi driver."),
                        ("B00", "The voice is an AI voice; the project is my own work, built with help from Claude Code."),
                        ("B02", "We will rebuild New York from the taxi trips of 2013."), ("B03", "reinforcement learning, or RL, environment"),
                        ("B03", "fare and recorded tip, minus the driving cost"), ("B04", "Here is a tiny, made-up city."),
                        ("B05", f"Pay {word[d['drive']]} dollars, then earn {word[d['fare']]}. The total is {word[steps[0]['total']]}."),
                        ("B05", f"No passenger comes. Still {word[steps[1]['total']]}."),
                        ("B06", "the park is best: it has the most rides"),
                        ("B06", f"waiting at the station is best: {word[int(money['station'])]} dollars on average, against {word[int(money['park'])]}"),
                        ("B07", f"{word[EASY_AIRPORT]} in ten, not {word[a['chance']]} in ten"),
                        ("B07", f"The airport looks best: {word[int(easy_money['airport'])]} dollars on average"),
                        ("B07", f"that choice loses {word[-int(money['airport'])]}"), ("B08", "Coded driver IDs will let us rebuild real shifts."),
                        ("B11", "Building a City for an AI Taxi Driver. At Humanitarians AI.")):
        assert phrase in said[bid], f"STOP: {bid} no longer says {phrase!r}"
    scenes_src = re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", "", (REEL / "scenes.py").read_text(), flags=re.S)
    for cls in ("B04_Toy", "B05_Steps", "B06_Reward", "B07_TooEasy"):
        body = scenes_src.split(f"class {cls}(")[1].split("\nclass ")[0]
        assert "made_up(" in body, f"STOP: {cls} has no made-up label"
        assert not re.search(r"\$\d|\d in 10", body), f"STOP: {cls} has a typed number; use EVIDENCE"
    shown = json.dumps(sheet, ensure_ascii=False) + scenes_src
    docs = "".join((REEL / f"{n}.md").read_text() for n in ("FACTCHECK", "SOURCES", "PROMPTS", "SHOTLIST", "BUILD-PROMPT", "BUILD-LOG") if (REEL / f"{n}.md").exists()) + Path(__file__).read_text()
    assert chr(0x2014) not in shown + docs, "STOP: an em dash"
    for banned in ("Dham" + "ija", "dham" + "ija", "/Us" + "ers/"):
        assert banned not in shown + docs, f"STOP: {banned!r}"
    assert not re.search(r"what is an rl env|anonym", shown, flags=re.I), "STOP: the old title, or 'anonymous'"
    assert not re.search(r"\blast week|\bweek \d|first (ever|to)\b", shown, flags=re.I), "STOP: a week number or a first claim"

    num = lambda v: {k: (int(x) if x.denominator == 1 else float(x)) for k, x in v.items()}
    ev = {"made_up": True, "world": WORLD, "easy_airport_chance": EASY_AIRPORT, "steps": steps,
          "average_rides": num(rides), "average_money": num(money), "average_money_easy": num(easy_money), "best": picks}
    (HERE / "evidence.json").write_text(json.dumps(
        {"README_sha256": hashlib.sha256(readme.encode()).hexdigest(), "shift_lengths_checked": "1 to 20 steps", **ev}, indent=1) + "\n")
    block = "# >>> EVIDENCE (generated by evidence/make_evidence.py; do not edit)\nEVIDENCE = json.loads(r'''" + \
            json.dumps(ev, separators=(",", ":")) + "''')\n# <<< EVIDENCE"
    for f in (REEL / "scenes.py", REEL / "vertical" / "scenes.py"):
        if f.exists():
            f.write_text(re.sub(r"# >>> EVIDENCE.*?# <<< EVIDENCE", lambda _: block, f.read_text(), flags=re.S))
    print("every number matches;", json.dumps({k: ev[k] for k in ("average_rides", "average_money", "average_money_easy", "best")}))


if __name__ == "__main__":
    main()
