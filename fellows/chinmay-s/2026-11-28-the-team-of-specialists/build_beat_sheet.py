#!/usr/bin/env python3
"""Author beat_sheet.json for hai-the-team-of-specialists — kid-friendly MoE cut.

Subject: a from-scratch Mixture-of-Experts notebook. A router sends each input to
one of eight experts, buying a big model's knowledge at a small model's cost —
except the router collapses onto two experts unless the rule forces it to spread
the work. The notebook runs the collapse deliberately. This reel TEACHES.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\mixture_of_experts_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidOneOrMany", "KidReceptionist", "KidRouterCollapse", "KidSpreadWork",
         "KidMoEBoard", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])


def brow(name):
    m = re.search(rf"^{name}\s+([\d.]+)%\s+([\d,]+)\s+([\d,]+)\s", ALL, re.M)
    assert m, name
    return float(m.group(1)), m.group(2), m.group(3)


SMALL_A, SMALL_P, SMALL_F = brow("dense small")
BIG_A, BIG_P, BIG_F = brow("dense big")
RAW_A, MOE_P, MOE_F = brow("MoE top-1, no balancing")
BAL_A, _, _ = brow("MoE top-1, balanced")
TOP2_A, _, TOP2_F = brow("MoE top-2, balanced")

shares = re.findall(r"share of inputs sent to each expert: \[([^\]]+)\]", ALL)
assert len(shares) >= 2, shares
COLLAPSED = [float(x) for x in shares[0].split()]
BALANCED = [float(x) for x in shares[1].split()]
N_USED_C = sum(1 for s in COLLAPSED if s > 0.01)
N_USED_B = sum(1 for s in BALANCED if s > 0.01)

# ── guards: these carry the argument ──────────────────────────────────────
assert BIG_A > SMALL_A, (SMALL_A, BIG_A)
assert int(BIG_F.replace(",", "")) > 20 * int(SMALL_F.replace(",", "")), (SMALL_F, BIG_F)
assert int(MOE_F.replace(",", "")) < 1.2 * int(SMALL_F.replace(",", "")), (MOE_F, SMALL_F)
assert int(MOE_P.replace(",", "")) > 5 * int(SMALL_P.replace(",", "")), (MOE_P, SMALL_P)
assert N_USED_C <= 3, (N_USED_C, COLLAPSED)        # the router really did collapse
assert N_USED_B > N_USED_C, (N_USED_B, N_USED_C)    # balancing really did spread it
assert BAL_A > RAW_A, (RAW_A, BAL_A)                # and it helped accuracy
assert TOP2_A > BAL_A, (BAL_A, TOP2_A)
print(f"[nb] small {SMALL_A}% ({SMALL_P} params, {SMALL_F} work) · big {BIG_A}% ({BIG_P}, {BIG_F})")
print(f"[nb] MoE {MOE_P} params but {MOE_F} work · raw {RAW_A}% -> balanced {BAL_A}% -> top-2 {TOP2_A}%")
print(f"[nb] collapsed shares {COLLAPSED} ({N_USED_C} used) · balanced ({N_USED_B} used)")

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
    "How do you make a machine much cleverer without making it much slower? "
    "This is Humanitarians AI. The answer is a team of specialists and a receptionist — "
    "and the interesting part is what the receptionist does when nobody is watching.",
    "ClaudeComposerAsk",
    {"greeting": "Build the team.", "topic": "BIGGER WITHOUT SLOWER",
     "segment": "The Team of Specialists",
     "command": "Explain mixture-of-experts: many expert sub-networks, a router that picks one per input. Then show me what the router does without a balancing rule, and whether fixing it actually helps.",
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a team of eight, one answers each question",
                "the router collapses onto two of them",
                "fix the rule and six get used"]},
    "type-on")

stmt("B01", "PROBLEM",
     "The machine has to answer four quite different kinds of question: "
     "something about computer code, a bit of maths, a line of poetry, and something legal. "
     "Four subjects that have very little to do with each other, all arriving at the same door.",
     "FOUR DIFFERENT JOBS", "Code, maths, poetry and law — one machine.",
     "none of them helps you with any of the others")

add("B02", "TWOWAYS",
    "The usual choice is between two bad options. A small machine is cheap to run but not very good. "
    "A big machine is much better, and does every single one of its numbers for every single question, "
    "whether that question needs them or not.",
    "KidOneOrMany",
    {"rows": [
        {"label": "a small machine", "acc": f"{SMALL_A}%", "work": SMALL_F,
         "accN": SMALL_A / 100, "workN": 0.04, "hero": False, "note": f"{SMALL_P} numbers inside"},
        {"label": "a big machine", "acc": f"{BIG_A}%", "work": BIG_F,
         "accN": BIG_A / 100, "workN": 1.0, "hero": False, "note": f"{BIG_P} numbers inside"},
    ]},
    "stagger")

stmt("B03", "IDEA",
     "So here is the idea. Instead of one big brain that does everything, hire eight specialists. "
     "Put somebody on the front desk whose only job is to look at each question and decide "
     "which single specialist should answer it. Everybody else stays sitting down.",
     "THE IDEA", "Eight specialists. One answers. Seven rest.",
     "the knowledge of a big team, the effort of one person")

add("B04", "ROUTING",
    "Watch it work. A question about code arrives, and the receptionist sends it to one desk. "
    "A sum arrives, and it goes somewhere else. Each question wakes up exactly one specialist, "
    "and the other seven never even find out it happened.",
    "KidReceptionist", {}, "stagger")

stmt("B05", "SAVING",
     f"And that is the whole trick. The team between them hold {MOE_P} numbers, "
     f"which is far more than the small machine's {SMALL_P}. "
     f"But answering one question only costs {MOE_F} units of work — "
     f"barely more than the small machine's {SMALL_F}, and a tiny fraction of the big one's {BIG_F}.",
     "THE WHOLE TRICK", "Lots of knowledge stored. Very little of it used at once.",
     "this is how the big modern models stay fast")

add("B06", "COLLAPSE",
    "Except when you actually run it and go and look at who is getting the work, something has gone "
    "badly wrong. Here is the share of questions that reached each of the eight desks over the whole run. "
    "Not roughly an eighth each, which is what you would hope for. Have a proper look at how many of "
    "those desks have anything on them at all.",
    "KidRouterCollapse",
    {"shares": COLLAPSED, "used": str(N_USED_C), "total": "8"},
    "stagger")

stmt("B07", "WHY",
     "And it is nobody's fault. Early on, one or two specialists happen to be very slightly better. "
     "So the receptionist sends them a bit more work. So they get more practice. "
     "So they get better. So they get sent even more. It snowballs, and the other six never get a turn "
     "to become good at anything.",
     "WHY IT HAPPENS", "Slightly better early becomes the only one used.",
     "the rich get richer, and the rest never start")

add("B08", "FIX",
    "The fix is not to replace anybody. It is to change what the receptionist is rewarded for. "
    "As well as being praised for picking a specialist who answers well, it now gets told off "
    "for leaving anyone sitting idle all day. One extra line in the rules, nothing else. "
    "Watch what happens to the work.",
    "KidSpreadWork",
    {"before": COLLAPSED, "after": BALANCED,
     "accBefore": f"{RAW_A}%", "accAfter": f"{BAL_A}%"},
    "stagger")

stmt("B09", "TOP2",
     f"And it genuinely helps: {RAW_A} percent becomes {BAL_A} percent, with {N_USED_B} of the eight now doing real work. "
     f"You can also ask two specialists per question instead of one, which nudges it up again to {TOP2_A} percent — "
     f"but now every question costs {TOP2_F} units instead of {MOE_F}. You are buying that last bit with effort.",
     "IT HELPS, AND IT COSTS", f"{RAW_A}% to {BAL_A}% by changing the rule alone.",
     "asking a second specialist costs double the work")

add("B10", "BOARD",
    "So here they all are together, and the thing to look at is not any single bar on its own. "
    "It is each pair of bars side by side. The left one is how often that machine gets the answer right. "
    "The right one is how much work it burns through to answer one single question. "
    "Follow the bottom two rows across.",
    "KidMoEBoard",
    {"rows": [
        {"label": "small machine", "acc": f"{SMALL_A}%", "work": SMALL_F,
         "accN": SMALL_A / 100, "workN": 0.023, "hero": False},
        {"label": "big machine", "acc": f"{BIG_A}%", "work": BIG_F,
         "accN": BIG_A / 100, "workN": 1.0, "hero": False},
        {"label": "team, no sharing rule", "acc": f"{RAW_A}%", "work": MOE_F,
         "accN": RAW_A / 100, "workN": 0.024, "hero": False},
        {"label": "team, sharing the work", "acc": f"{BAL_A}%", "work": MOE_F,
         "accN": BAL_A / 100, "workN": 0.024, "hero": True},
        {"label": "team, asking two each time", "acc": f"{TOP2_A}%", "work": TOP2_F,
         "accN": TOP2_A / 100, "workN": 0.047, "hero": True},
    ]},
    "stagger")

stmt("B11", "LESSON",
     f"Look at the gap. The big machine gets {BIG_A} percent and does {BIG_F} units of work every time. "
     f"The team gets {BAL_A} percent for {MOE_F}. "
     "Almost the same answers, for about one fortieth of the effort — "
     "because the trick was never to think harder. It was to stop waking everybody up.",
     "THE BIG IDEA", "Know a lot. Use only the bit you need.",
     "that is how a model can grow without getting slower")

stmt("B12", "HONEST",
     "One honest note before the end. This is a small test on a tidy problem, and the real versions "
     "have hundreds of experts and far messier questions. "
     "What carries over is not the exact numbers. It is the shape of the problem — "
     "that a router left to its own devices will quietly pick favourites.",
     "WHAT CARRIES OVER", "The failure generalises. The numbers do not.",
     "every real system of this kind needs a balancing rule")

add("B13", "VERDICT",
    "So here is the whole thing. Four kinds of question, eight specialists, and a receptionist "
    "who decides who answers. A clever way to be big and fast at the same time — "
    "which quietly breaks itself unless you make it share.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "The team of specialists",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The choice: a small machine is cheap and {SMALL_A}% right. A big one is {BIG_A}% right and does {BIG_F} units of work for every single question.",
         f"The idea: eight specialists and a router. Store {MOE_P} numbers, but spend only {MOE_F} units answering any one question.",
         f"The failure: without a balancing rule the router sent everything to {N_USED_C} of the 8. Six specialists were paid for and never used.",
         "Why: whoever is slightly better early gets picked more, practises more, gets better. It snowballs.",
         f"The fix: reward the router for not leaving anyone idle. {N_USED_B} of 8 get real work, and accuracy rises {RAW_A}% to {BAL_A}%.",
         f"The result: {BAL_A}% against the big machine's {BIG_A}%, for {MOE_F} units of work instead of {BIG_F}."]},
    "stagger")

add("B14", "HANDOFF",
    "Your turn. Think about any group you have been in where the same two people ended up doing "
    "everything — a class project, a team at work, a game. "
    "Nobody decided that on purpose. It happened because whoever started slightly ahead kept getting asked. "
    "Machines do it too, and they need the same fix: a rule that makes the work go round.",
    "ClaudeComposerAsk",
    {"greeting": "Your turn.", "topic": "YOUR TURN", "segment": "Who ends up doing everything?",
     "command": "In a team where work is assigned to whoever seems best at it, explain how that becomes self-reinforcing, and what rule would keep the rest of the team developing.",
     "runningText": "looking at who gets picked…",
     "folderLabel": "@HumanitariansAI",
     "output": ["picking the best each time narrows the team",
                "a balancing rule is not fairness, it is capacity"]},
    "type-on")

add("B15", "OUTRO",
    "The team of specialists. If you like machines that break in exactly the way people do, subscribe. "
    "Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "The Team of Specialists", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "The Team of Specialists",
        "slug": "hai-the-team-of-specialists",
        "topic": "BIGGER WITHOUT SLOWER",
        "register": "Teardown",
        "audience": "HAI",
        "brand": "claude",
        "voice": "HumanitariansAI",
        "engine": "kokoro",
        "palette": "claude",
        "style_preset": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch Mixture-of-Experts notebook. TEACHES — "
                 "the notebook deliberately runs the unbalanced router to show collapse onto 2 of "
                 "8 experts, then measures the fix. 8 assertions, three of which encode the "
                 "argument (collapse happens, balancing spreads it, balancing helps accuracy). "
                 "Cast: the Grader plays the receptionist. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["mixture of experts", "MoE", "routing", "load balancing",
                 "sparse models", "explain like I'm ten", "kids", "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
print("NAME CHECK:", "CLEAN" if not hits else f"FAIL {hits}")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
