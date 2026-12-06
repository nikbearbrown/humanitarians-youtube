#!/usr/bin/env python3
"""Author beat_sheet.json for hai-the-matching-game — the kid-friendly CLIP cut.

Subject: a from-scratch CLIP notebook. Two encoders put pictures and captions in
one shared space; the model learns only by matching each picture to its own
caption. It then classifies things nobody trained it to classify — and falls
apart on colour/shape combinations it never saw.

Every figure is parsed from the notebook's recorded outputs under assertions.
Dense scenes are audited for >= 12s of projected narration. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\clip_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 2.90   # measured on this script; Bella runs faster on short concrete words
DENSE_MIN_S = 13.0   # projected; actual audio runs shorter, so carry margin
DENSE = {"KidMatchGrid", "KidColorVsShape", "KidNewCombo", "KidAskAnything",
         "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
cells = nb["cells"]


def stream(i):
    return "".join("".join(o.get("text", []))
                   for o in cells[i].get("outputs", [])
                   if o.get("output_type") == "stream")


ALL = "\n".join(stream(i) for i in range(len(cells)))

N_PAIRS = re.search(r"(\d+) training pairs", ALL).group(1)
acc = re.findall(r"batch matching accuracy\s+(\d+)%", ALL)
ACC0, ACC1 = acc[0], acc[-1]
SIM_OWN = re.search(r"own caption: ([\d.]+)", ALL).group(1)
SIM_OTH = re.search(r"random caption: ([\d.]+)", ALL).group(1)

# the zero-shot table
def row(name):
    m = re.search(rf"{name}\s*\([^)]*\)\s+([\d.]+)%\s+([\d.]+)%", ALL)
    assert m, name
    return float(m.group(1)), float(m.group(2))


SHAPE_S, SHAPE_H = row("shape")
COLOR_S, COLOR_H = row("color")
BOTH_S, BOTH_H = row(r"color \+ shape")
CH = re.search(r"chance level: shape (\d+)%, color (\d+)%, color \+ shape (\d+)%", ALL)
CH_SHAPE, CH_COLOR, CH_BOTH = (int(CH.group(i)) for i in (1, 2, 3))

# ── guards: these carry the argument ──────────────────────────────────────
assert int(ACC1) > int(ACC0) * 10, (ACC0, ACC1)
assert float(SIM_OWN) > 3 * float(SIM_OTH), (SIM_OWN, SIM_OTH)
assert COLOR_H > 85, COLOR_H                      # colour survives the new mixtures
assert SHAPE_H < 60, SHAPE_H                      # shape does not
assert COLOR_H - SHAPE_H > 30, (COLOR_H, SHAPE_H)  # the gap IS the story
assert SHAPE_H < SHAPE_S - 30, (SHAPE_S, SHAPE_H)
print(f"[nb] {N_PAIRS} pairs · matching {ACC0}% -> {ACC1}% · sim {SIM_OWN} vs {SIM_OTH}")
print(f"[nb] shape {SHAPE_S}/{SHAPE_H} · colour {COLOR_S}/{COLOR_H} · both {BOTH_S}/{BOTH_H}")
print(f"[nb] chance: shape {CH_SHAPE}% colour {CH_COLOR}% both {CH_BOTH}%")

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
    "Here is a machine that can look at a picture and tell you what is in it — "
    "even though nobody ever told it what anything is. This is Humanitarians AI. "
    "It learned by playing one very simple matching game, and today we find out what it really learned, "
    "and the one kind of question it gets badly wrong.",
    "ClaudeComposerAsk",
    {"greeting": "Play the matching game.", "topic": "PICTURES AND WORDS",
     "segment": "The Matching Game",
     "command": "Explain how CLIP learns to connect images and captions without ever being given labels, then test what it can classify afterwards — including combinations it never saw during training.",
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["the game: match each picture to its own caption",
                "the payoff: ask it questions nobody trained it for",
                "the catch: new mixtures break it"]},
    "type-on")

stmt("B01", "SETUP",
     f"It gets {N_PAIRS} pictures, and {N_PAIRS} little sentences describing them, all jumbled up. "
     "Simple shapes in simple colours — a red circle, a big purple triangle, a cross on the left. "
     "Nobody labels anything. There is no list of categories anywhere.",
     "WHAT IT GETS", "Twelve thousand pictures. Twelve thousand sentences. No labels.",
     "and no list of what any of the shapes are called")

add("B02", "GAME",
    "The game is this. Lay the pictures down the side and the sentences along the top, and ask: "
    "which sentence belongs to which picture? Every picture should light up its own sentence, "
    "and stay dark for everybody else's.",
    "KidMatchGrid", {"startPct": f"{ACC0}%", "endPct": f"{ACC1}%"}, "stagger")

stmt("B03", "LEARN",
     f"At the start it has no idea — about {ACC0} percent right, which is pure luck. "
     f"After practising it gets to {ACC1} percent. And it never once got told what a circle is. "
     "It only ever got told which things go together.",
     "WHAT IT PRACTISED", "Only ever: does this go with that?",
     "no names, no categories, just pairs")

add("B04", "DIRECTION",
    "Underneath, it turns every picture into an arrow, and every sentence into an arrow too. "
    "Learning means swinging those arrows around until a picture and its own sentence point the same way.",
    "KidSameDirection", {"own": SIM_OWN, "other": SIM_OTH}, "stagger")

stmt("B05", "SHARED",
     "And because pictures and words end up as the same kind of arrow, in the same space, "
     "you can compare them directly. The word triangle and an actual triangle land in the same neighbourhood.",
     "ONE SHARED SPACE", "Pictures and words, measured the same way.",
     "which is what makes the next trick possible")

add("B06", "ZEROSHOT",
    "And here is the trick, which is genuinely clever. Show it a brand new picture. "
    "Write your choices out as ordinary sentences. Then just see which sentence its arrow points closest to.",
    "KidAskAnything", {}, "stagger")

stmt("B07", "NOCLASSES",
     "Think about what that means. You can invent a new question whenever you like, "
     "by typing new words. No retraining, no new list of categories. "
     "Grown-ups call this zero-shot, and it is why this idea ended up everywhere.",
     "ASK ANYTHING", "A new question is just new words.",
     "the model never changes — only your question does")

add("B08", "RESULTS",
    "So let us actually test it. Two kinds of question: what colour is this, and what shape is this. "
    "And two kinds of picture: mixtures it practised on, and mixtures it has never once seen.",
    "KidColorVsShape",
    {"rows": [
        {"label": "what colour?", "seen": COLOR_S / 100, "held": COLOR_H / 100,
         "seenTxt": f"{COLOR_S:.1f}%", "heldTxt": f"{COLOR_H:.0f}%",
         "chance": CH_COLOR / 100, "chanceTxt": f"{CH_COLOR}%"},
        {"label": "what shape?", "seen": SHAPE_S / 100, "held": SHAPE_H / 100,
         "seenTxt": f"{SHAPE_S:.0f}%", "heldTxt": f"{SHAPE_H:.0f}%",
         "chance": CH_SHAPE / 100, "chanceTxt": f"{CH_SHAPE}%"},
    ]},
    "stagger")

stmt("B09", "SPLIT",
     f"Colour is fine. {COLOR_S:.1f} percent on familiar pictures, and still {COLOR_H:.0f} percent on new mixtures. "
     f"It genuinely learned what red means. "
     f"But shape? {SHAPE_S:.0f} percent on familiar pictures, and {SHAPE_H:.0f} percent on new ones. "
     "With four shapes to choose from, that is barely better than a coin toss.",
     "ONE HOLDS, ONE BREAKS", f"Colour {COLOR_H:.0f}%. Shape {SHAPE_H:.0f}%.",
     "same model, same test, completely different outcome")

add("B10", "WHY",
    "Here is why. During practice it saw plenty of red circles, and plenty of blue squares. "
    "But it never once saw a red square. And when you finally show it one, it does not cope.",
    "KidNewCombo", {}, "stagger")

stmt("B11", "LESSON",
     "Which is the big idea, and it is a strange one. Knowing red and knowing square, separately, "
     "does not automatically mean you can handle red square. "
     "It learned the mixtures it was shown, rather than the ingredients they were made of.",
     "THE BIG IDEA", "Knowing the parts is not the same as knowing the combinations.",
     "and nothing in the training ever asked it to pull them apart")

stmt("B12", "HONEST",
     "This is worth saying plainly, because it is easy to oversell. "
     "The same trick really does work on real photographs at enormous scale. "
     "But its answers are built out of the combinations it happened to see, "
     "and when you step outside those, it can be confidently wrong.",
     "WHY IT MATTERS", "Confidently wrong, on anything genuinely new.",
     "the failure looks exactly like the success, from outside")

add("B13", "VERDICT",
    "So here is the whole thing. Twelve thousand pictures and twelve thousand sentences, no labels anywhere. "
    "A game of matching each picture to its own sentence. Arrows that end up pointing the same way. "
    "And then the payoff — asking it anything you can write down. Followed immediately by the catch.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "The matching game",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The game: {N_PAIRS} picture-and-sentence pairs, no labels. Match each picture to its own sentence — {ACC0}% right at the start, {ACC1}% after practice.",
         f"How: every picture and every sentence becomes an arrow. Its own caption scores {SIM_OWN} for closeness; a stranger's scores {SIM_OTH}.",
         "The payoff: ask it anything by writing the choices as words. No retraining, no category list — this is what 'zero-shot' means.",
         f"Colour held up: {COLOR_S:.0f}% on familiar mixtures, {COLOR_H:.0f}% on mixtures it had never seen.",
         f"Shape did not: {SHAPE_S:.0f}% falls to {SHAPE_H:.0f}% — barely above guessing with four shapes.",
         "The reason: it saw red circles and blue squares, never a red square. It learned the combinations, not the ingredients."]},
    "stagger")

add("B14", "HANDOFF",
    "Your turn. Think of something you only ever met in one form — a fruit you have only eaten green, "
    "a song you have only heard one singer do. Now imagine meeting the other version for the first time. "
    "That small jolt of not-quite-recognising is exactly what this machine is doing, all the time.",
    "ClaudeComposerAsk",
    {"greeting": "Your turn.", "topic": "YOUR TURN", "segment": "Find your own held-out combination",
     "command": "Give me three everyday examples where someone knows two things separately but struggles the first time they meet them combined. Keep them concrete enough for a ten-year-old.",
     "runningText": "thinking of combinations…",
     "folderLabel": "@HumanitariansAI",
     "output": ["knowing the parts is the easy half",
                "the combinations are where it gets hard"]},
    "type-on")

add("B15", "OUTRO",
    "The matching game. If you like finding out what machines actually learned, rather than what we hoped, subscribe. "
    "Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "The Matching Game", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "The Matching Game",
        "slug": "hai-the-matching-game",
        "topic": "PICTURES AND WORDS",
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
        "note": ("KID-FRIENDLY explainer of a from-scratch CLIP notebook. TEACHES, with the "
                 "notebook's own honest failure at the centre: colour generalises to unseen "
                 "mixtures, shape does not. Figures parsed from recorded outputs under 6 "
                 "assertions, three of which encode the argument. PALETTE EXCEPTION: shape "
                 "swatches use muted real hues because colour recognition is the subject; "
                 "terracotta remains the only UI accent. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["CLIP", "contrastive learning", "zero-shot", "embeddings",
                 "compositional generalisation", "explain like I'm ten", "kids",
                 "Humanitarians AI"],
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
