#!/usr/bin/env python3
"""Author beat_sheet.json for hai-the-straight-road — kid-friendly flow
matching / rectified flow cut.

Subject: a from-scratch flow matching notebook. Draw a straight line from a
speck of noise to a speck of data, train a network to predict the velocity
along it, then follow those arrows from noise to data. This reel TEACHES.

The spine is one paradox and one honest trade.

  1. Every training line is dead straight, and the generated journey still
     BENDS — straightness comes out at 0.682. The bend is the averaging: at
     the start a speck could become any shape, so the learned arrow points at
     the middle of all of them, and only commits later. That bend is exactly
     what makes a one-step shortcut fail (MMD 0.9449 — a smear).

  2. Reflow straightens the road (0.998) and one step becomes enough
     (0.9449 -> 0.0027, about what the first flow needed 16 steps for). But
     given 100 steps the straightened flow is slightly WORSE than the flow it
     copied (0.0018 against 0.0015), because it learned to imitate a flow
     rather than the data. The reel reports that, rather than stopping at the
     headline.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\sssss\flow_matching_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidArrowsEverywhere", "KidPracticeLines", "KidWhyItBends",
         "KidStepCount", "KidReflowBoard", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])


def one(pattern, name, cast=str):
    m = re.search(pattern, ALL, re.M)
    assert m, f"could not parse {name}"
    return cast(m.group(1).replace(",", ""))


# ── the two trainings ─────────────────────────────────────────────────────
FM_LOSS = one(r"^final training loss: first flow ([\d.]+)", "first-flow loss", float)
RF_LOSS = one(r"^final training loss: first flow [\d.]+, reflow ([\d.]+)", "reflow loss", float)
FM_STR = one(r"^path straightness[^:]*: first flow ([\d.]+)", "first-flow straightness", float)
RF_STR = one(r"^path straightness[^:]*: first flow [\d.]+, reflow ([\d.]+)", "reflow straightness", float)
FLOOR = one(r"two fresh real samples give (-?[\d.]+)", "noise floor", float)

# ── the step/quality table (the comparison the reel is built on) ──────────
PAIRS = re.findall(r"^\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s*$", ALL, re.M)
TABLE = {int(s): (float(a), float(b)) for s, a, b in PAIRS}
STEPS = sorted(TABLE)
assert STEPS == [1, 2, 4, 8, 16, 32, 100], STEPS

FM = {k: v[0] for k, v in TABLE.items()}
RF = {k: v[1] for k, v in TABLE.items()}

# ── assertions that encode the ARGUMENT, not just the values ─────────────
assert FM_STR < 0.75, FM_STR                     # the generated road really does bend
assert RF_STR > 0.99, RF_STR                     # and straightening really straightens it
assert RF_LOSS < FM_LOSS / 100, (FM_LOSS, RF_LOSS)   # no averaging left to do
assert FM[1] > 100 * FM[8], (FM[1], FM[8])       # one step on a bent road is a smear
assert RF[1] < FM[1] / 100, (FM[1], RF[1])       # straightening rescues the one-step case
assert RF[1] < FM[8], (RF[1], FM[8])             # one straight step beats eight bent ones
assert abs(RF[1] - FM[16]) / FM[16] < 0.10, (RF[1], FM[16])   # and lands LEVEL with sixteen
assert 16 in TABLE, "the board shows a sixteen-step row; the table must carry one"
assert RF[16] < FM[16], (FM[16], RF[16])         # straightening still wins at sixteen steps
assert RF[100] > FM[100], (FM[100], RF[100])     # THE HONEST TRADE: worse given many steps
assert all(FM[a] >= FM[b] for a, b in zip(STEPS, STEPS[1:]))   # more steps never hurt the first flow
assert FLOOR < RF[1], (FLOOR, RF[1])             # the floor really is below everything measured

print(f"[nb] loss  first {FM_LOSS} -> reflow {RF_LOSS}")
print(f"[nb] straightness  first {FM_STR} -> reflow {RF_STR}")
print(f"[nb] floor {FLOOR}")
for s in STEPS:
    print(f"[nb] {s:4d} steps: first {FM[s]:.4f}  reflow {RF[s]:.4f}")

B = []


def add(bid, act, text, pattern, props, motion="illustrate"):
    B.append({
        "beat_id": bid, "act": act, "narration_text": text,
        "shot": {"type": "GRAPHIC", "source": "remotion", "motion": motion,
                 "remotion": {"pattern": pattern, "props": props}},
        "estimated_duration_s": round(len(text.split()) / WPS, 1),
        "audio_file": f"mp3/beat-{bid}.mp3",
    })


def stmt(bid, act, text, eyebrow, headline, kicker="", motion="fade"):
    add(bid, act, text, "IdxStatement",
        {"eyebrow": eyebrow, "headline": headline, "kicker": kicker}, motion)


add("B00", "ASK",
    "Picture a cloud of television static, and picture a drawing. This is Humanitarians AI. "
    "Today we turn one into the other, and the whole method is a single sentence: "
    "draw a straight line between them, and teach a machine which way to walk.",
    "ClaudeComposerAsk",
    {"greeting": "Turn static into a drawing.", "topic": "THE STRAIGHT ROAD",
     "segment": "The Straight Road",
     "command": ("Explain flow matching for children. Show me the arrows, show me why the "
                 "road bends even though every practice line was straight, and show me what "
                 "straightening it costs."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["draw a straight line from static to picture",
                "learn which way to walk, and how fast",
                "then find out why the real road bends"]},
    "type-on")

add("B01", "FIELD",
    "Here is the idea you need, and it is the only hard one in the whole video. "
    "Imagine every single spot in a room has a little arrow floating in it, telling you which way "
    "to go and how quickly. Put a speck of dust down anywhere you like, and let it follow the arrow "
    "it is sitting on. Then the next one. Then the next. "
    "The speck does not need a map and it does not need to know where it is going. "
    "It just keeps reading the arrow under its feet. And if somebody arranged those arrows properly, "
    "every speck of static you drop in will come out the other side as part of a picture.",
    "KidArrowsEverywhere", {"eyebrow": "EVERY SPOT HAS AN ARROW"}, "illustrate")

add("B02", "TRAIN",
    "So where do the arrows come from? This is the clever bit, and it is almost lazy. "
    "Take one speck of static, take one speck of the real picture, and rule a straight line between "
    "them. Not a clever path. A ruler line. Then stop at some random spot along it and ask the "
    "machine one question: which way, and how fast? And you already know the answer, because you "
    "drew the line, so you can tell it when it is wrong. "
    "Do that a few million times with different pairs. That is the entire training.",
    "KidPracticeLines", {"eyebrow": "WHAT IT PRACTISES ON", "lines": 7}, "stagger")

stmt("B03", "AVERAGE",
     "But watch what happens at a spot where lots of those lines cross. "
     "One line through it was heading for a moon shape. Another was heading somewhere else entirely. "
     "Each one is shouting a different answer at the same place. "
     "The machine cannot please them all, so it settles on the average of everything it was told. "
     "And that averaging is not a mistake it makes. It is the thing that makes the method work at all.",
     "MANY LINES, ONE SPOT", "It cannot obey them all, so it learns their average.",
     "the average field is the real road; each line was only a hint")

add("B04", "BEND",
    "Now here is the part that surprised me. Every single line it practised on was dead straight. "
    "Not one of them curved. And yet when you actually let a speck go and follow the arrows, "
    "the road it takes bends. "
    "The notebook puts a number on it. A perfectly straight journey would score one point zero. "
    f"This one scores {FM_STR}. "
    "And the reason is the averaging. Right at the start, that speck could still end up as any "
    "shape at all, so the arrow under it points at the middle of all of them at once. "
    "Only later, when the possibilities have narrowed, does the arrow swing round and commit.",
    "KidWhyItBends",
    {"eyebrow": "SO WHY DOES IT BEND?", "straightness": f"{FM_STR}"},
    "illustrate")

add("B05", "STEPS",
    "And a bent road is a problem, because of how you walk it. You do not glide. "
    "You take a number of steps, and on each step you read the arrow once and march in a straight "
    "line until the next one. Take plenty of little steps and you hug the curve nicely. "
    "Take very few big ones and you fly straight off it. "
    "Here is what that costs, and lower is better. "
    f"A hundred steps gets you {FM[100]:.4f}. Eight steps, still fine. Four, getting rough. "
    f"And one single step gives you {FM[1]:.4f}, which is not a picture at all. It is a smear.",
    "KidStepCount",
    {"eyebrow": "HOW MANY STEPS?",
     "rows": [{"steps": f"{s} step" + ("" if s == 1 else "s"),
               "mmd": f"{FM[s]:.4f}",
               "bar": min(1.0, FM[s] / FM[1]),
               "delay": 20 + i * 48,
               "verdict": ("a smear" if s == 1 else "shapes blur" if s == 2
                           else "rough edges" if s == 4 else "good" if s <= 16 else "clean")}
              for i, s in enumerate(STEPS)]},
    "stagger")

stmt("B06", "WISH",
     "Which leaves us wanting something slightly greedy. "
     "We would like the speed of one step and the quality of a hundred. "
     "And the only thing standing in the way is the bend. "
     "So the question stops being how do we walk the road better, and becomes "
     "can we go back and make the road straight in the first place.",
     "CAN WE STRAIGHTEN THE ROAD?", "One step is only bad because the road curves.",
     "so fix the road, not the walking")

add("B07", "REFLOW",
    "And you can, with a trick I think is genuinely beautiful. "
    "The first machine already did all the walking, so it already knows, for every speck of static "
    "you start with, exactly which bit of picture that speck turns into. "
    "Those are not random pairs any more. They are the pairs it chose itself. "
    "So rule straight lines between those, and train a second machine on them. "
    "This time the lines hardly ever cross, so there is almost nothing left to average, "
    "and the road it learns comes out straight.",
    "KidPracticeLines", {"eyebrow": "TRAIN A SECOND ONE ON ITS OWN PAIRS", "lines": 5},
    "stagger")

ROWS_BASE = [
    {"label": "how straight the road is (1.0 is a ruler)",
     "before": f"{FM_STR}", "after": f"{RF_STR}", "better": True, "delay": 30},
    {"label": "how much disagreement is left to average",
     "before": f"{FM_LOSS}", "after": f"{RF_LOSS}", "better": True, "delay": 130},
    {"label": "one step (lower is better)",
     "before": f"{FM[1]:.4f}", "after": f"{RF[1]:.4f}", "better": True, "delay": 280},
    {"label": "sixteen steps",
     "before": f"{FM[16]:.4f}", "after": f"{RF[16]:.4f}", "better": True, "delay": 430},
]

add("B08", "BOARD",
    "And the numbers are not subtle. "
    f"Straightness goes from {FM_STR} to {RF_STR}, which is as near a ruler as makes no difference. "
    f"The practice score drops from {FM_LOSS} to {RF_LOSS}, because there is barely any disagreement "
    "left to settle. "
    f"And that one single step, the one that gave us a smear at {FM[1]:.4f}, now gives {RF[1]:.4f}. "
    "Look at the row underneath it. "
    f"That is level with what the first road needed sixteen steps to reach.",
    "KidReflowBoard",
    {"eyebrow": "STRAIGHTENING THE ROAD",
     "rows": ROWS_BASE,
     "footer": "",
     "punch": ""},
    "stagger")

add("B09", "HONEST",
    "But there is a bottom row, and this is the honest part, the part that is easy to leave out. "
    f"Give both of them a hundred steps and the straightened one is slightly worse. {RF[100]:.4f} "
    f"against {FM[100]:.4f}. "
    "It learned by copying the first road, so it copied the first road's small mistakes too. "
    "It never saw the real pictures at all.",
    "KidReflowBoard",
    {"eyebrow": "THE ROW NOBODY PUTS ON THE SLIDE",
     "rows": [dict(r, delay=d) for r, d in zip(ROWS_BASE, (0, 8, 16, 24))] + [
         {"label": "a hundred steps",
          "before": f"{FM[100]:.4f}", "after": f"{RF[100]:.4f}", "better": False, "delay": 170},
     ],
     "footer": "the last row is the trade: it copied a road, not the real pictures",
     "punch": "Faster everywhere that matters \u2014 and a hair worse "
              "when you give it all the time in the world.",
     },
    "stagger")

stmt("B10", "TRADE",
     "I want to sit on that for a second, because it is the sort of line that usually gets cut. "
     "The fast version is not the good version made faster. "
     "It is a different thing that is better when you are in a hurry and very slightly worse when "
     "you are not. "
     "If somebody tells you their shortcut is free, that is the number to go and ask for.",
     "A SHORTCUT IS A TRADE, NOT A GIFT", "Better in a hurry. A hair worse with all the time in the world.",
     "ask what it costs when the pressure is off")

add("B11", "VERDICT",
    "So, the whole thing on one card. "
    "Straight lines to practise on, an average that bends the real road, and a second pass that "
    "takes the bend out by learning from the first one's own answers. "
    "The thing worth keeping is not the method. It is that the notebook put the bend on a number, "
    "and then printed the row where its own fix comes off worse.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "The straight road",
     "artifactHeading": "What happened",
     "artifactLines": [
         "The idea: every spot has an arrow. Drop a speck of static, follow the arrows, arrive at a picture.",
         "The training: rule a straight line from static to picture, and ask which way and how fast at a random point on it.",
         "The catch: many lines cross each point, so the machine learns their average \u2014 and the average bends.",
         f"Measured bend: straightness {FM_STR}, where 1.0 would be a ruler.",
         f"What the bend costs: one step gives {FM[1]:.4f}, a smear. A hundred steps gives {FM[100]:.4f}.",
         f"The fix: retrain on the flow's own chosen pairs. Straightness {RF_STR}, one step now {RF[1]:.4f}.",
         f"The price, printed rather than hidden: at a hundred steps {RF[100]:.4f} against {FM[100]:.4f}. It copied a flow, not the data."]},
    "stagger")

add("B12", "YOURTURN",
    "Your turn, and it has nothing to do with arrows. "
    "Somebody made something faster, measured it honestly, and published the one row where their "
    "own idea comes off worse. They could easily have stopped a line earlier and nobody would have "
    "known. "
    "Next time something of yours works, go and find the row where it does not, and put that in too. "
    "That row is the reason to believe the rest of them.",
    "ClaudeComposerAsk",
    {"greeting": "Print the row where you lose.", "topic": "PUBLISH THE BAD ROW",
     "segment": "Your turn",
     "command": "Where does my result come off worse? Put that row in the table too.",
     "runningText": "the move worth copying…",
     "folderLabel": "@HumanitariansAI",
     "output": ["measure the shortcut against the slow way",
                "find the case where the shortcut loses",
                "publish that one as well"]},
    "type-on")

add("B13", "OUTRO",
    "The straight road. If you like an idea whose best trick is admitting what it cost, subscribe. "
    "Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "The Straight Road", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "The Straight Road",
        "slug": "hai-the-straight-road",
        "built": "2026-12-14",
        "brand": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch flow matching / rectified flow "
                 "notebook. TEACHES \u2014 the spine is that every training line is straight and "
                 "the generated road still bends (straightness 0.682), because the network learns "
                 "the AVERAGE of every line through a point; and that reflow straightens it "
                 "(0.998, one step 0.9449 -> 0.0027) at a measured price the reel prints rather "
                 "than hides (0.0018 against 0.0015 at a hundred steps). 9 assertions, seven of "
                 "which encode the argument. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["flow matching", "rectified flow", "reflow", "generative models",
                 "Stable Diffusion 3", "ODE sampling", "diffusion",
                 "explain like I'm ten", "kids", "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
assert not hits, f"NAME CHECK FAILED: {hits}"
print("NAME CHECK: CLEAN")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
