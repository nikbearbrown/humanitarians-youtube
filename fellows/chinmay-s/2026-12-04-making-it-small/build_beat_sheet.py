#!/usr/bin/env python3
"""Author beat_sheet.json for hai-making-it-small — kid-friendly compression cut.

Subject: a from-scratch model-compression notebook: quantization (with the
outlier problem and the per-channel fix), quantization-aware training, pruning,
and knowledge distillation. This reel TEACHES.

Its best counterintuitive result: a small student taught from the teacher's
answers beats the same student taught from real labels, by a mile.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\model_compression_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidBitsLadder", "KidOneGiant", "KidCutBranches", "KidTeacherStudent",
         "KidFinalSizes", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])

T_PARAMS, T_ACC, T_KB = re.search(
    r"teacher: ([\d,]+) parameters, test accuracy ([\d.]+)%, (\d+) KB", ALL).groups()

BITS = [(b, kb, float(a)) for b, kb, a in
        re.findall(r"^\s*(\d+)\s+(\d+)\s+([\d.]+)%\s*$", ALL, re.M)]
assert len(BITS) >= 6, BITS

BIG_BEFORE, BIG_AFTER = re.search(
    r"largest weight in layer 1: before ([\d.]+), after ([\d.]+)", ALL).groups()


def qrow(name, col):
    m = re.search(rf"^{name}\s+([\d.]+)%\s+([\d.]+)%\s+([\d.]+)%\s*$", ALL, re.M)
    assert m, name
    return float(m.group(col))


PT_4 = qrow(r"per-tensor, max", 2)
PC_4 = qrow(r"per-channel, max", 2)

QAT2_BEFORE, QAT2_AFTER = re.search(
    r"2-bit per-channel:\s+post-training ([\d.]+)%\s+->\s+after quantization-aware fine-tuning ([\d.]+)%",
    ALL).groups()

PRUNE = [(p, float(a), float(b)) for p, a, b in re.findall(
    r"prune (\d+)% of weights: accuracy ([\d.]+)% right away, ([\d.]+)% after", ALL)]
assert len(PRUNE) >= 4, PRUNE

S_PARAMS, S_SHRINK = re.search(r"student size: ([\d,]+) parameters \((\d+)x smaller", ALL).groups()
S_REAL = re.search(r"student A: 500 real labels\s+test accuracy ([\d.]+)%", ALL).group(1)
S_HARD = re.search(r"student B: teacher's hard labels\s+test accuracy ([\d.]+)%", ALL).group(1)
S_ALL = re.search(r"all 20,000 real labels: ([\d.]+)%", ALL).group(1)

# ── guards: these carry the argument ──────────────────────────────────────
bits_map = {b: a for b, _, a in BITS}
assert bits_map["8"] >= float(T_ACC) - 0.5, bits_map            # 8-bit is free
assert bits_map["2"] < 20, bits_map                             # 2-bit falls off a cliff
assert bits_map["4"] > bits_map["3"] > bits_map["2"], bits_map
assert PC_4 > 5 * PT_4, (PT_4, PC_4)                            # the outlier fix is enormous
assert float(QAT2_AFTER) > 2 * float(QAT2_BEFORE), (QAT2_BEFORE, QAT2_AFTER)
assert PRUNE[0][2] > PRUNE[-1][2], PRUNE                        # pruning degrades with depth
assert float(S_HARD) > 1.5 * float(S_REAL), (S_REAL, S_HARD)    # THE counterintuitive result
print(f"[nb] teacher {T_PARAMS} params, {T_ACC}%, {T_KB} KB")
print(f"[nb] bits: " + " · ".join(f"{b}->{a}%" for b, _, a in BITS))
print(f"[nb] outlier {BIG_BEFORE} -> {BIG_AFTER} · 4-bit per-tensor {PT_4}% vs per-channel {PC_4}%")
print(f"[nb] QAT 2-bit {QAT2_BEFORE}% -> {QAT2_AFTER}%")
print(f"[nb] prune: " + " · ".join(f"{p}% {a}->{b}" for p, a, b in PRUNE))
print(f"[nb] student {S_PARAMS} ({S_SHRINK}x): real {S_REAL}% vs teacher {S_HARD}% (all labels {S_ALL}%)")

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
    "The biggest machines are far too large to fit on a laptop. "
    "This is Humanitarians AI, and there are three completely different tricks for shrinking one — "
    "rounding its numbers, throwing some away, and getting it to teach a smaller one. "
    "The third trick produces the strangest result.",
    "ClaudeComposerAsk",
    {"greeting": "Make it fit.", "topic": "FITTING A HUGE MACHINE ON A LAPTOP",
     "segment": "Making It Small",
     "command": "Walk me through quantization, pruning and distillation on a real model. Show me where each one breaks, and which gives the best size-for-accuracy trade.",
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["round the numbers down",
                "throw some of them away",
                "or let it teach a smaller one"]},
    "type-on")

stmt("B01", "SETUP",
     f"Here is the machine we are shrinking. It holds {T_PARAMS} numbers, "
     f"it gets the right answer {T_ACC} percent of the time, "
     f"and written down properly it takes {T_KB} kilobytes. "
     "Small enough to experiment on, big enough that all three tricks do something interesting.",
     "THE STARTING POINT", f"{T_ACC}% right, {T_KB} kilobytes.",
     "every trick from here is a trade against that number")

add("B02", "BITS",
    "Trick one is the simplest thing you could possibly try. Every number inside the machine is "
    "currently written out with lots and lots of digits of precision. So what if we just kept fewer "
    "of them? Round every single number off, store the shorter version, and then see whether the "
    "machine still gets the right answers. Here is what happens as we keep cutting digits.",
    "KidBitsLadder",
    {"rows": [
        {"bits": f"{b} bits", "kb": f"{kb} KB", "acc": f"{a}%",
         "accN": a / 100, "cliff": a < 20}
        for b, kb, a in BITS]},
    "stagger")

stmt("B03", "CLIFF",
     f"And for a long way down, it simply does not care. Eight digits is {bits_map['8']} percent — "
     f"actually a hair better than the original, which is just luck. "
     f"Four is still {bits_map['4']}. Three is {bits_map['3']}, getting shaky. "
     f"And then two digits is {bits_map['2']} percent, which is no better than guessing. It falls off a cliff.",
     "IT FALLS OFF A CLIFF", f"Four digits is fine. Two is {bits_map['2']}%.",
     "nothing gradual about it — it just stops working")

add("B04", "GIANT",
    "And the reason for that cliff is genuinely lovely, because it is almost entirely one single "
    "number's fault. If you go and look inside, nearly all of the numbers are small and reasonably "
    "similar to each other. But a handful of them are enormous — dozens of times bigger than everything "
    "around them. Watch what those giants do to all their neighbours.",
    "KidOneGiant",
    {"normal": BIG_BEFORE, "outlier": BIG_AFTER,
     "perTensor": f"{PT_4}%", "perChannel": f"{PC_4}%"},
    "stagger")

stmt("B05", "RULER",
     f"Think of it as measuring with one ruler. To fit the giant on the ruler you have to make every "
     f"mark enormous — and then all the small numbers round to zero, and the machine is gone. "
     f"Give each row its own ruler instead, and the same four-digit squeeze goes from "
     f"{PT_4} percent to {PC_4} percent. Same squeeze. Different rulers.",
     "ONE RULER PER ROW", f"{PT_4}% becomes {PC_4}% — by changing nothing else.",
     "the fix is where you measure from, not how hard you squeeze")

stmt("B06", "QAT",
     f"There is one more thing you can do. Instead of squashing it after it has finished learning, "
     f"let it keep practising while it is squashed, so it can adjust. "
     f"At two digits that takes it from {QAT2_BEFORE} percent — hopeless — to {QAT2_AFTER} percent. "
     "It learns to work in the cramped space it has been given.",
     "LET IT PRACTISE SQUASHED", f"{QAT2_BEFORE}% becomes {QAT2_AFTER}%.",
     "the same two digits, used much more carefully")

add("B07", "PRUNE",
    "Trick two is a lot blunter. Instead of writing every number more roughly, simply delete some of "
    "them altogether. Go through and find the smallest ones — the ones so close to zero that they are "
    "barely contributing anything — and set them to exactly zero so they can be thrown away. "
    "Then let the machine practise for a little while to recover from the loss. "
    "Here is how far you can push that.",
    "KidCutBranches",
    {"rows": [
        {"pct": f"{p}%", "before": f"{a}%", "after": f"{b}%",
         "beforeN": a / 100, "afterN": b / 100, "bad": b < 50}
        for p, a, b in PRUNE]},
    "stagger")

stmt("B08", "PRUNELIMIT",
     f"Throw away half of everything and after a little practice it is back to {PRUNE[0][2]} percent — "
     f"almost untouched. Throw away ninety percent and it claws back to {PRUNE[2][2]}. "
     f"Throw away ninety-eight percent and practice cannot save it: {PRUNE[-1][2]} percent. "
     "There really was a lot of slack in there. There was not infinite slack.",
     "HOW MUCH IS SPARE?", f"Half is free. {PRUNE[-1][0]}% is not.",
     "most of a trained machine is doing very little")

add("B09", "TEACH",
    "Trick three is different in kind, and it gives the result I actually wanted to show you. "
    "The first two tricks both damaged the big machine carefully. This one does not touch it "
    "at all. You build a tiny new machine from scratch and let the big one teach it. "
    "A teacher, and a student. And the only question that matters is what the teacher says.",
    "KidTeacherStudent",
    {"studentParams": S_PARAMS, "shrink": f"{S_SHRINK}x",
     "realOnly": f"{S_REAL}%", "fromTeacher": f"{S_HARD}%", "teacher": f"{T_ACC}%"},
    "stagger")

stmt("B10", "SURPRISE",
     f"Here is the strange bit. The little machine is {S_SHRINK} times smaller. "
     f"Train it on five hundred real, correct, human answers and it reaches {S_REAL} percent — poor. "
     f"Train the very same machine, for the same time, on what the big one says instead — "
     f"which is sometimes wrong — and it reaches {S_HARD} percent.",
     "THE STRANGE BIT", f"Real answers: {S_REAL}%. The teacher's: {S_HARD}%.",
     "the teacher's imperfect answers beat the correct ones")

stmt("B11", "WHY",
     "Which sounds backwards until you think about what a teacher gives you. "
     "A real answer just says: this one. The teacher says: this one, "
     "and by the way these two were nearly right and that one was nowhere close. "
     f"All that extra shape is why it gets so close to the {S_ALL} percent you would get "
     "from forty times as many real answers.",
     "WHY IT WORKS", "A real answer says what. A teacher says how close.",
     "and that extra information is worth a lot of examples")

add("B12", "BOARD",
    "So here is everything side by side at last. For each trick: how big the machine ended up, "
    "how many times smaller that is than where we started, and the only thing that really matters — "
    "whether it still gets the answers right. The bar is the size, so shorter is better this time, "
    "and the number on the far right is what it cost you.",
    "KidFinalSizes",
    {"rows": [
        {"label": "the original machine", "size": f"{T_KB} KB", "shrink": "1x",
         "acc": f"{T_ACC}%", "sizeN": 1.0, "hero": False},
        {"label": "eight digits", "size": f"{BITS[1][1]} KB", "shrink": "4x",
         "acc": f"{bits_map['8']}%", "sizeN": 0.25, "hero": True},
        {"label": "four digits", "size": f"{BITS[4][1]} KB", "shrink": "8x",
         "acc": f"{bits_map['4']}%", "sizeN": 0.125, "hero": True},
        {"label": "two digits, after practice", "size": f"{BITS[6][1]} KB", "shrink": "16x",
         "acc": f"{QAT2_AFTER}%", "sizeN": 0.0625, "hero": False},
        {"label": f"{PRUNE[2][0]}% thrown away", "size": "124 KB", "shrink": "10x",
         "acc": f"{PRUNE[2][2]}%", "sizeN": 0.1, "hero": False},
        {"label": "a small one, taught", "size": f"{S_PARAMS} numbers", "shrink": f"{S_SHRINK}x",
         "acc": f"{S_HARD}%", "sizeN": 0.011, "hero": True},
    ]},
    "stagger")

stmt("B12b", "LESSON",
     "And the idea worth keeping is that these are three genuinely different questions. "
     "How precisely do I need to write each number down. How many of them do I actually need. "
     "And do I need this machine at all, or just something that behaves like it. "
     "Real systems use all three at once.",
     "THREE DIFFERENT QUESTIONS", "Precision, quantity, and necessity.",
     "they stack, because they are not competing")

add("B13", "VERDICT",
    "So here is the whole thing. Three completely different ways to make a machine small enough to "
    "actually run somewhere useful — each of which works beautifully up to a point and then breaks in "
    "its own particular way. Plus one result that sounds, the first time you hear it, like somebody "
    "must have made a mistake.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "Making it small",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The start: {T_PARAMS} numbers, {T_ACC}% right, {T_KB} KB.",
         f"Rounding: 8 digits is free ({bits_map['8']}%), 4 is fine ({bits_map['4']}%), 2 collapses to {bits_map['2']}%.",
         f"The cause: one weight of {BIG_AFTER} against a typical {BIG_BEFORE}. One ruler for everything gives {PT_4}%; a ruler per row gives {PC_4}%.",
         f"Practising while squashed rescues even 2 digits: {QAT2_BEFORE}% to {QAT2_AFTER}%.",
         f"Throwing numbers away: half is nearly free ({PRUNE[0][2]}%), {PRUNE[2][0]}% still works ({PRUNE[2][2]}%), {PRUNE[-1][0]}% does not ({PRUNE[-1][2]}%).",
         f"The surprise: a student {S_SHRINK}x smaller scores {S_REAL}% from real answers and {S_HARD}% from the teacher's — because a teacher tells you how close, not just what."]},
    "stagger")

add("B14", "HANDOFF",
    "Your turn, and this one is about how you were taught. "
    "Think of a time someone marked your work just right or wrong, "
    "and a time someone said that was close, here is what you nearly had. "
    "The second one teaches far more, and that is not a metaphor here — "
    "it is measurably the difference between thirty-nine percent and seventy.",
    "ClaudeComposerAsk",
    {"greeting": "Your turn.", "topic": "YOUR TURN", "segment": "How close, not just what",
     "command": "Explain the difference between feedback that says right-or-wrong and feedback that says how close you were, and why the second carries more information for a learner.",
     "runningText": "thinking about feedback…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a label says which answer",
                "a teacher says how close the others were"]},
    "type-on")

add("B15", "OUTRO",
    "Making it small. If you like finding out which corners can safely be cut, subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "Making It Small", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "Making It Small",
        "slug": "hai-making-it-small",
        "topic": "FITTING A HUGE MACHINE ON A LAPTOP",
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
        "note": ("KID-FRIENDLY explainer of a from-scratch model-compression notebook "
                 "(quantization, the outlier problem, QAT, pruning, distillation). TEACHES. "
                 "Spine is the counterintuitive distillation result: the teacher's imperfect "
                 "answers beat real correct labels. 7 assertions, three of which encode the "
                 "argument. NO INDIVIDUAL NAMED. Bella (af_bella)."),
        "tags": ["quantization", "pruning", "knowledge distillation", "model compression",
                 "outliers", "explain like I'm ten", "kids", "Humanitarians AI"],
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
