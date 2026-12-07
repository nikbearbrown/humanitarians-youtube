#!/usr/bin/env python3
"""Author beat_sheet.json for hai-the-sticker — the kid-friendly LoRA cut.

Subject: a from-scratch LoRA notebook. A small GPT learns restaurant reviews,
then is adapted to hotel complaints two ways: retraining everything, and
training a tiny frozen-base adapter.

The notebook's honest surprise is the spine of this reel: LoRA did NOT forget
less than full fine-tuning here, which contradicts the large-model literature,
and the notebook says so and explains why rather than burying it.

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\lora_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00          # measured across the two previous Bella reels
DENSE_MIN_S = 13.0
DENSE = {"KidTwoStyles", "KidRepaintVsSticker", "KidPeelOff",
         "KidForgettingSurprise", "KidWherePlaced", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])

N_PARAMS = re.search(r"model has ([\d,]+) parameters", ALL).group(1)
BASE_A, BASE_B = re.search(r"loss on domain A ([\d.]+), on domain B ([\d.]+)", ALL).groups()
N_B = re.search(r"only (\d+) domain-B reviews", ALL).group(1)

# the comparison table
def trow(name):
    m = re.search(rf"^{name}\s+([\d,]+)\s+([\d.]+)%\s+([\d.]+)\s+([\d.]+)\s*$", ALL, re.M)
    assert m, name
    return m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))


FULL_N, FULL_PCT, FULL_B, FULL_A = trow("full fine-tuning")
RANKS = {}
for r in (1, 2, 4, 8):
    n, pct, b, a = trow(rf"LoRA rank {r}")
    RANKS[r] = dict(n=n, pct=pct, b=b, a=a)

MERGE_DIFF = re.search(r"merged model: ([\d.e+-]+)", ALL).group(1)
MODEL_KB = re.search(r"base model (\d+) KB", ALL).group(1)
ADAPTER_KB = re.search(r"adapter ([\d.]+) KB", ALL).group(1)

# placement table
def prow(name):
    m = re.search(rf"^{name}\s+([\d,]+)\s+([\d.]+)\s+([\d.]+)\s*$", ALL, re.M)
    assert m, name
    return m.group(1), float(m.group(2)), float(m.group(3))


ATT_N, ATT_B, ATT_A = prow("attention only")
MLP_N, MLP_B, MLP_A = prow("MLP only")
ALLL_N, ALL_B, ALL_A = prow(r"all blocks \+ head")

# ── guards: these carry the argument ──────────────────────────────────────
assert float(BASE_B) > 5 and float(BASE_A) < 1.5, (BASE_A, BASE_B)   # it knows A, not B
assert FULL_B < 0.6 and FULL_A > float(BASE_A) * 2, (FULL_B, FULL_A)  # learns B, forgets A
assert RANKS[8]["b"] <= FULL_B + 0.01, RANKS[8]                       # rank 8 matches on the new job
assert RANKS[1]["pct"] < 3.0, RANKS[1]                                # tiny adapter
# THE HONEST FINDING: every LoRA run forgot MORE than full fine-tuning
assert all(v["a"] > FULL_A for v in RANKS.values()), (FULL_A, {k: v["a"] for k, v in RANKS.items()})
assert MLP_A < FULL_A, (MLP_A, FULL_A)                                # MLP-only forgot least
assert ALL_B < MLP_B and ALL_A > MLP_A, (ALL_B, MLP_B, ALL_A, MLP_A)  # learn/forget trade-off
print(f"[nb] {N_PARAMS} params · base A {BASE_A} B {BASE_B} · {N_B} new examples")
print(f"[nb] full FT: B {FULL_B} A {FULL_A}")
for r, v in RANKS.items():
    print(f"[nb]   rank {r}: {v['n']} ({v['pct']}%) B {v['b']} A {v['a']}")
print(f"[nb] merge diff {MERGE_DIFF} · {ADAPTER_KB} KB vs {MODEL_KB} KB")
print(f"[nb] placement: att {ATT_B}/{ATT_A} · mlp {MLP_B}/{MLP_A} · all {ALL_B}/{ALL_A}")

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
    "Here is a machine that is already good at one thing, and we want it to do a second thing — "
    "without wrecking the first. This is Humanitarians AI. "
    "The clever trick is to freeze the whole machine and stick something tiny on top. "
    "And today we find out whether it actually protects what it already knew. Spoiler: not here.",
    "ClaudeComposerAsk",
    {"greeting": "Add the sticker.", "topic": "TEACHING AN OLD MACHINE A NEW JOB",
     "segment": "The Sticker",
     "command": "Explain LoRA: freezing a pretrained model and training a tiny low-rank adapter instead. Then test honestly whether it forgets the original skill less than full fine-tuning does.",
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["freeze everything, train a sticker",
                "peel it off and the original is back",
                "but it did not forget less — and that matters"]},
    "type-on")

add("B01", "STYLES",
    "The machine writes restaurant reviews. It has seen thousands of them and it is good at it. "
    "Now we want hotel complaints instead — a different style, different words, different shape of sentence. "
    f"And we have only {N_B} examples of the new thing, which is pretty typical.",
    "KidTwoStyles", {"nExamples": N_B}, "stagger")

stmt("B02", "RETRAIN",
     f"The obvious move is to retrain the whole machine on the new examples. And it works — "
     f"it gets properly good at hotel complaints. "
     f"But check what happened to restaurant reviews. Before, it scored {BASE_A}. Afterwards, {FULL_A}. "
     "Lower is better here, so that is much worse. It learned the new job by writing over the old one.",
     "THE OBVIOUS WAY", "It learned the new job and damaged the old one.",
     f"{N_B} examples were enough to overwrite thousands")

add("B03", "STICKER",
    "So here is the other idea, and it is lovely. Do not touch the machine at all. "
    "Freeze every single one of its numbers — all hundred and nine thousand of them — so none can move. "
    "Then add one tiny extra piece on top, like a sticker over a page, and train only the sticker. "
    "The machine underneath stays exactly as it was, forever.",
    "KidRepaintVsSticker",
    {"total": N_PARAMS, "adapter": RANKS[1]["n"], "pct": f"{RANKS[1]['pct']:.1f}%"},
    "stagger")

stmt("B04", "ZERO",
     "And there is one lovely detail in how the sticker starts. It is set up so that it does absolutely "
     "nothing at first — add it on and the machine behaves exactly as before. "
     "So the very first thing it learns is a change from where it already was, never a jolt away from it.",
     "IT STARTS AS NOTHING", "Day one, the sticker changes nothing at all.",
     "so training begins exactly where the old machine left off")

stmt("B05", "WORKS",
     f"Make the sticker a bit bigger and it genuinely learns the new style. "
     f"The biggest one here scores {RANKS[8]['b']} on hotel complaints — "
     f"which is the same as retraining the entire machine, at {FULL_B}. "
     f"And it did that by training about {RANKS[8]['pct']:.0f} percent of the numbers.",
     "IT REALLY WORKS", f"The same result, from {RANKS[8]['pct']:.0f}% of the numbers.",
     "and the other ninety-odd percent never moved")

add("B06", "PEEL",
    "Now the part that makes this genuinely useful, and it has nothing to do with scores. "
    "Because the machine underneath was never altered, you can simply take the sticker off again. "
    "Watch: no sticker, and it writes about dessert. Sticker on, and it is complaining about a clerk. "
    "Sticker off, and it is back to dessert — exactly the same sentence as before.",
    "KidPeelOff",
    {"kb": f"{ADAPTER_KB} KB", "modelKb": f"{MODEL_KB} KB", "diff": MERGE_DIFF},
    "stagger")

stmt("B07", "SWAP",
     f"One machine, and a drawer full of little stickers — one per job. "
     f"Each sticker is about {ADAPTER_KB} kilobytes against {MODEL_KB} for the machine. "
     "You can also press a sticker permanently into the machine if you want, and the result is "
     "identical to the sticker version down to about the fifth decimal place.",
     "SWAP THEM LIKE HATS", "One machine. Many stickers. Pick one per job.",
     "this is how one server hosts hundreds of custom models")

add("B08", "SURPRISE",
    "So far, so good. Now the question everybody actually cares about, and the reason this idea "
    "has the reputation it has. Does the sticker protect the old skill better than retraining "
    "everything did? Here are all five attempts side by side. The left bar is how well each one "
    "learned hotel complaints. The right bar is how much damage it did to restaurant reviews.",
    "KidForgettingSurprise",
    {"rows": [
        {"label": "retrained everything", "newJob": f"{FULL_B:.2f}", "oldJob": f"{FULL_A:.2f}",
         "newN": FULL_B / 2.0, "oldN": FULL_A / 8.5, "hero": True},
        *[{"label": f"sticker, size {r}", "newJob": f"{v['b']:.2f}", "oldJob": f"{v['a']:.2f}",
           "newN": v["b"] / 2.0, "oldN": v["a"] / 8.5, "hero": False}
          for r, v in RANKS.items()],
    ], "baseline": BASE_A},
    "stagger")

stmt("B09", "NOPE",
     f"And the answer is no. Every single sticker forgot more than retraining the whole thing did. "
     f"Retraining everything left the old skill at {FULL_A}. The stickers land between "
     f"{min(v['a'] for v in RANKS.values()):.1f} and {max(v['a'] for v in RANKS.values()):.1f}. "
     "That is the opposite of what the famous result says, and the notebook prints it anyway.",
     "THE ANSWER IS NO", "Every sticker forgot more, not less.",
     "the opposite of the expected result, reported plainly")

stmt("B10", "WHY",
     "There are good reasons, and they are worth knowing. The two styles are fighting over the very same "
     "opening words, so anything that learns one well must push down on the other. "
     "The sticker was also placed on the part that chooses words, which is the most direct way to change them. "
     "And at this small size the numbers jump around a lot between runs.",
     "WHY IT HAPPENED", "The two jobs are competing for the same words.",
     "and at this size, one run tells you very little")

stmt("B11", "STILLWINS",
     "But notice what still survives. The original machine was never altered, so the forgetting only "
     "exists while the sticker is attached. Peel it off and the old skill is perfectly intact. "
     "The retrained machine has no way back. That advantage is real even when the scores are not.",
     "THE REAL ADVANTAGE", "The forgetting is reversible. That is the point.",
     "one of these can be undone, the other cannot")

add("B12", "WHERE",
    "One last thing, and it is the practical one that people actually tune. It turns out that where "
    "you put the sticker matters far more than how big you make it. There are three sensible places: "
    "on the parts that do the thinking, on the parts that decide what to pay attention to, "
    "or absolutely everywhere including the bit that picks the actual words.",
    "KidWherePlaced",
    {"rows": [
        {"label": "on the thinking parts", "learn": f"{MLP_B:.2f}", "forget": f"{MLP_A:.2f}",
         "learnN": min(1, MLP_B / 2.3), "forgetN": min(1, MLP_A / 6.0), "note": f"{MLP_N} numbers"},
        {"label": "on the attention parts", "learn": f"{ATT_B:.2f}", "forget": f"{ATT_A:.2f}",
         "learnN": min(1, ATT_B / 2.3), "forgetN": min(1, ATT_A / 6.0), "note": f"{ATT_N} numbers"},
        {"label": "everywhere, plus the word chooser", "learn": f"{ALL_B:.2f}", "forget": f"{ALL_A:.2f}",
         "learnN": min(1, ALL_B / 2.3), "forgetN": min(1, ALL_A / 6.0), "note": f"{ALLL_N} numbers"},
    ]},
    "stagger")

stmt("B13", "TRADEOFF",
     f"Put it only on the thinking parts and it forgets least of all — {MLP_A}, which is actually better "
     f"than retraining everything. But it also barely learns the new style. "
     f"Put it everywhere including the word chooser and it learns beautifully, {ALL_B}, "
     f"and forgets the most. You are choosing between those, every time.",
     "THERE IS NO FREE SPOT", "The placement that learns best forgets most.",
     "you are picking a point on a line, not finding a trick")

add("B14", "VERDICT",
    "So here is the whole thing. A machine frozen solid, a tiny sticker on top, and a brand new skill "
    "learned from a couple of hundred examples. A genuinely useful idea that does most of what it promises — "
    "and one clear result that went the opposite way to the headline, reported anyway rather than quietly dropped.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "The sticker",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The setup: a machine good at restaurant reviews ({BASE_A}) and hopeless at hotel complaints ({BASE_B}), with only {N_B} new examples.",
         f"Retraining everything learned the new job ({FULL_B}) but damaged the old one, {BASE_A} becoming {FULL_A}.",
         f"The sticker: freeze all {N_PARAMS} numbers, train about {RANKS[1]['pct']:.0f}–{RANKS[8]['pct']:.0f}% instead. It starts as nothing, so day one changes nothing.",
         f"It works: the biggest sticker reaches {RANKS[8]['b']} on the new job, matching full retraining's {FULL_B}.",
         f"The honest surprise: every sticker forgot MORE than full retraining — {FULL_A} versus {min(v['a'] for v in RANKS.values()):.2f} to {max(v['a'] for v in RANKS.values()):.2f}. The opposite of the famous result.",
         f"What still holds: the base was never touched, so peeling the sticker off restores it exactly. And placement is a real trade-off — thinking-parts-only forgets least ({MLP_A}) but learns least ({MLP_B})."]},
    "stagger")

add("B15", "HANDOFF",
    "Your turn. Next time you read that some technique protects against a problem, ask one question: "
    "was that measured on something the size of my thing, or something a thousand times bigger? "
    "This notebook ran the famous experiment at small scale and got the opposite answer. "
    "That is not a mistake. That is why you measure.",
    "ClaudeComposerAsk",
    {"greeting": "Your turn.", "topic": "YOUR TURN", "segment": "Measure it yourself",
     "command": "Here is a technique I read protects against a known failure. Tell me what scale and setup that claim was measured at, and what I would need to check before assuming it holds for mine.",
     "runningText": "checking the claim…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a tendency at one scale is not a guarantee at another",
                "the only way to know is to measure your own case"]},
    "type-on")

add("B16", "OUTRO",
    "The sticker. If you like results that refuse to agree with the headline, subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "The Sticker", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "The Sticker",
        "slug": "hai-the-sticker",
        "topic": "TEACHING AN OLD MACHINE A NEW JOB",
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
        "note": ("KID-FRIENDLY explainer of a from-scratch LoRA notebook. TEACHES, with the "
                 "notebook's own contradicted expectation as the spine: every LoRA run forgot "
                 "MORE than full fine-tuning here, against the large-model literature, and the "
                 "notebook reports it and explains why. 8 assertions, four of which encode the "
                 "argument including the forgetting reversal. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["LoRA", "fine-tuning", "catastrophic forgetting", "adapters",
                 "parameter-efficient", "explain like I'm ten", "kids", "Humanitarians AI"],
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
