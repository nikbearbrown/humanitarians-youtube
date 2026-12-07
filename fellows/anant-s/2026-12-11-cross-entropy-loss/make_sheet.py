"""Builds beat_sheet.json for "Cross-Entropy Loss, How a Model Gets Graded".

On-screen numbers are read from demo/evidence.json (produced by demo/ce_demo.py), never typed.
Narration speaks numbers as words; make_sheet asserts each spoken figure still matches the evidence.
Re-running this OVERWRITES beat_sheet.json (drops measured audio fields) — rerun audio after.
"""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ev = json.loads((HERE / "demo" / "evidence.json").read_text(encoding="utf-8"))
Q = ev["question"]
T3 = ev["three"]
PU = ev["push"]
TR = ev["train"]
ML = ev["mislabel"]

TITLE = "Cross-Entropy Loss, How a Model Gets Graded"
SLUG = "claude-liam-cross-entropy"
TOPIC = "MACHINE LEARNING · CROSS-ENTROPY"
GREETING = "Hello, Liam"


def f(x, nd=3):
    return f"{x:.{nd}f}".rstrip("0").rstrip(".") if x else "0"


# ---- guard the spoken figures against the evidence (numbers-as-words drift check) ----
assert Q["probs"] == [0.7, 0.2, 0.1] and round(Q["loss"], 3) == 0.357               # "zero point three five seven"
assert [round(t["loss"], 3) for t in T3] == [0.105, 1.099, 4.605]
assert round(ev["ratio_wrong_vs_right"]) == 44                                       # "about forty-four times"
assert ev["squared_bound"] == 2.0                                                    # "can never go above two"
assert round(-PU["grad_ce"][0], 2) == 0.99 and round(-PU["grad_sq"][0], 3) == 0.039  # "0.99" / "0.039"
assert 25 < PU["ratio"] < 26                                                         # "more than twenty-five times"
assert TR["n"] == 150 and TR["classes"] == 3 and abs(TR["loss"][0] - math.log(3)) < 1e-4
assert TR["plateau_step"] == 24 and round(TR["final_acc"] * 100) == 85               # "step twenty-four", "85%"
assert round(TR["loss_at_plateau"], 2) == 0.37 and round(TR["final_loss"], 2) == 0.34
assert round(1 / ML["p_new_label"], -3) == 76000                                     # "one in seventy-six thousand"
assert round(ML["loss_point"], 1) == 11.2 and round(ML["as_many_typical_points"], -1) == 180
assert round(ML["share_of_total_after"] * 100) == 18


def manim(bid, cls, act, content_type, narration, show, visual_intent, motion_claim):
    return {"beat_id": bid, "act": act, "content_type": content_type, "lane": "manim",
            "narration_text": narration,
            "shot": {"type": "GRAPHIC", "source": "own", "motion": "drawon",
                     "manim": {"class": cls, "file": "scenes.py"},
                     "show": show, "visual_intent": visual_intent, "motion_claim": motion_claim}}


def remotion(bid, act, pattern, props, narration, show, motion, **extra):
    b = {"beat_id": bid, "act": act, "lane": "remotion", "narration_text": narration,
         "shot": {"type": "GRAPHIC", "source": "remotion", "motion": motion, "show": show,
                  "remotion": {"pattern": pattern, "props": props}}}
    b.update(extra)
    return b


beats = []

# ---------------------------------------------------------------- B00 cold open
ask = "When a model trains, what number is it actually shrinking? Show me with real numbers."
beats.append(remotion("B00", "ASK", "ClaudeComposerAsk", {
    "greeting": GREETING, "topic": TOPIC, "segment": TITLE, "command": ask,
    "runningText": "scoring three answers…",
    "output": [f"right answer given 0.9: loss {f(T3[0]['loss'])}",
               f"right answer given 0.01: loss {f(T3[2]['loss'])}",
               "the loss is minus the log of the right answer's probability"],
    "folderLabel": "@NikBearBrown", "modelLabel": "Claude"},
    "Hello, this is Liam, in for Bear. The ask: when a model trains, what number is it actually "
    "shrinking? Show me with real numbers.",
    [{"at": 0.02, "event": "composer card fades in on cream"},
     {"at": 0.10, "event": "greeting 'Hello, Liam' types above the composer"},
     {"at": 0.30, "event": "the ask types in"},
     {"at": 0.72, "event": "runningText 'scoring three answers…' appears"},
     {"at": 0.84, "event": "three result lines cascade in"}],
    "type-on", role_note="COLD OPEN LAW — ask lands answered; Liam introduced in first breath."))

# ---------------------------------------------------------------- B01 BLUF
beats.append(remotion("B01", "BLUF", "BrutalistHesitantWriter", {
    "text": "A model is graded\non right or wrong.",
    "triggerWords": "on right or wrong", "replacementWords": "on its bet on the truth",
    "seed": "claude-liam-cross-entropy-b01", "face": "serif", "fontSize": 168,
    "lineSpacing": 3.0, "align": "center", "charMs": 28, "jitter": 18,
    "mistakeRate": 0, "hesitateWithin": 0, "hesitateBetween": 0},
    "A model is graded on its bet on the truth: the probability it gave the right answer. Hedging "
    "costs a little. Being confidently wrong costs a lot, and that cost is what training shrinks.",
    [{"at": 0.0, "event": "cream page holds; caret blinks"},
     {"at": 0.12, "event": "types 'A model is graded / on right or wrong.'"},
     {"at": 0.50, "event": "'on right or wrong' turns terracotta, hesitates, backspaces"},
     {"at": 0.65, "event": "types 'on its bet on the truth'"},
     {"at": 0.90, "event": "final lines settle: 'A model is graded / on its bet on the truth.'"}],
    "hesitant-type", lead_silence_s=0.8,
    role_note="EXECUTIVE-SUMMARY LAW — misconception corrected: training does not count right and "
              "wrong answers; it scores the probability placed on the right one."))

# ---------------------------------------------------------------- body
beats.append(manim("B02", "B02_OneQuestion", "FRAMEWORK", "structure",
    "Here's one question. The model reads 'The cat sat on the', and spreads its belief over three "
    "next words: mat, seventy percent. Sofa, twenty. Moon, ten. The right answer is mat. "
    "Cross-entropy ignores how the wrong words split their share. It looks at one bar only, the "
    "probability on the truth, and turns it into a cost.",
    [{"at": 0.03, "event": "serif line 'The cat sat on the …' sits across the top"},
     {"at": 0.12, "event": "three bars grow from a baseline as each word is spoken: mat 0.7, sofa 0.2, moon 0.1, "
                           "each with its probability above it"},
     {"at": 0.45, "event": "tag 'right answer' drops onto the mat bar"},
     {"at": 0.62, "event": "sofa and moon bars dim to 45% with a chip 'split ignored'"},
     {"at": 0.80, "event": "terracotta box around the mat bar; an ink arrow leads from it to a chip "
                           "'p = 0.7 → cost'"}],
    "One next-word question: three probability bars, the right answer tagged, the wrong bars dimmed.",
    "Bars grow on the spoken words; the two wrong bars visibly step back when the narration dismisses them."))

beats.append(manim("B03", "B03_TheCost", "FRAMEWORK", "equation",
    "Here's the cost. Loss equals minus the natural log of p, where p is the probability the model "
    "gave the right answer. Read it as a claim: certainty on the truth costs nothing, and the cost "
    "climbs without limit as that probability falls toward zero. For mat, at zero point seven, the "
    "loss is zero point three five seven.",
    [{"at": 0.04, "event": "MathTex typesets: L = −ln p"},
     {"at": 0.16, "event": "box spotlight on p: chip 'p = probability on the right answer'"},
     {"at": 0.30, "event": "box spotlight on −ln: chip 'minus the natural log'"},
     {"at": 0.45, "event": "small curve draws under the equation: at p = 1 the loss is 0; as p → 0 it climbs off the top"},
     {"at": 0.70, "event": f"worked line: L = −ln 0.7 = {f(Q['loss'])}; a dot lands on the curve at p = 0.7"},
     {"at": 0.88, "event": "terracotta box on the worked result"}],
    "The loss, typeset, with a spotlight per symbol, its curve, and one worked value from the B02 question.",
    "Spotlights walk the formula in narration order; the worked dot lands on the curve at 0.7."))

beats.append(manim("B04", "B04_ThreeAnswers", "WORKED_EXAMPLE", "mechanism",
    "Put three answers on that curve. Confident and right, p of zero point nine: loss zero point one "
    "zero five. Pure guessing among three words, a third each: one point zero nine nine. Confident "
    "and wrong, giving the truth just zero point zero one: four point six zero five. That last miss "
    "costs about forty-four times the first.",
    [{"at": 0.03, "event": "full-width axes: x 'probability on the right answer' 0 to 1, y 'loss' 0 to 5; "
                           "the −ln p curve draws on"},
     {"at": 0.05, "event": "right column: three row titles 'confident and right', 'guessing among three', "
                           "'confident and wrong'"},
     {"at": 0.15, "event": f"dot lands on the curve at p = 0.9 with a drop line; row 1 fills 'p = 0.9  {f(T3[0]['loss'])}'"},
     {"at": 0.42, "event": f"second dot at p = 1/3; row 2 'p = 1/3  {f(T3[1]['loss'])}'"},
     {"at": 0.65, "event": f"third dot at p = 0.01, high on the curve; row 3 'p = 0.01  {f(T3[2]['loss'])}'"},
     {"at": 0.86, "event": f"terracotta box on row 3; line '{f(T3[2]['loss'])} ÷ {f(T3[0]['loss'])} ≈ "
                           f"{round(ev['ratio_wrong_vs_right'])}'"}],
    "Three answers placed on the loss curve, each with its probability and executed loss.",
    "Dots ride the curve to each probability as it is spoken; the confident-wrong loss towers over the others."))

beats.append(manim("B05", "B05_WhyTheLog", "MECHANISM", "mechanism",
    "Why the log, and not squared error? Squared error on the three probabilities can never go above "
    "two. The log has no ceiling, and that matters for learning. Take a confidently wrong model. "
    "Through softmax, cross-entropy's slope on the right word's score is zero point nine nine. "
    "Squared error's is zero point zero three nine, more than twenty-five times smaller, just when the "
    "model most needs fixing.",
    [{"at": 0.03, "event": "left panel: −ln p curve (ink) and squared-error curve (grey) on one axis; dashed "
                           "ceiling 'squared error ≤ 2'"},
     {"at": 0.28, "event": "the −ln p curve runs past the top; chip 'no ceiling'"},
     {"at": 0.40, "event": "right panel: 'a confidently wrong model' — 'mat 0.01 · sofa 0.98 · moon 0.01'"},
     {"at": 0.58, "event": f"cross-entropy bar for the slope on the right word's score fills to {f(-PU['grad_ce'][0], 2)}; "
                           "chip 'slope = p − y'"},
     {"at": 0.75, "event": f"squared-error bar below it fills to {f(-PU['grad_sq'][0], 3)}, a stub"},
     {"at": 0.90, "event": f"terracotta box on the cross-entropy bar; chip '× {PU['ratio']:.1f}'"}],
    "Bounded vs unbounded penalty, then the executed gradient on a confidently wrong model, both losses side by side.",
    "The two curves split at low p; the two slope bars are drawn one above the other and held."))

beats.append(manim("B06", "B06_TrainingRun", "WORKED_EXAMPLE", "data",
    "Now a real training run: a hundred and fifty points, three classes, a model that starts knowing "
    "nothing. Its first loss is exactly the natural log of three, one point zero nine nine, the "
    "score for guessing. Gradient descent lowers it every step. By step twenty-four, accuracy settles "
    "near eighty-five percent. The loss keeps falling, zero point three seven to zero point three "
    "four, because it grades confidence.",
    [{"at": 0.03, "event": "left: 150 points in three clusters (three ink shapes), drawn from the evidence"},
     {"at": 0.20, "event": f"right: loss axis 0–1.2 over 300 steps; dashed line 'ln 3 = {f(TR['ln3'])} · guessing'; "
                           "the loss curve starts on it"},
     {"at": 0.40, "event": "the loss curve draws step by step, falling"},
     {"at": 0.55, "event": "accuracy curve draws below on its own axis, 33% up to a flat line"},
     {"at": 0.70, "event": f"marker at step {TR['plateau_step']}: accuracy flat from here at "
                           f"{round(TR['final_acc'] * 100)}%"},
     {"at": 0.85, "event": f"loss keeps falling past the marker: {f(TR['loss_at_plateau'], 2)} → "
                           f"{f(TR['final_loss'], 2)}; terracotta box on the falling stretch"}],
    "An executed softmax-regression run: loss from ln 3 down, accuracy plateauing while loss keeps falling.",
    "Loss and accuracy draw together over the steps, so the plateau and the continued fall are seen at once."))

beats.append(manim("B07", "B07_OneWrongLabel", "FALSIFIABILITY", "data",
    "Here's where the log bites back. Take the point the model is surest about, and flip its label "
    "to the class it rates least likely. The model gives that label about one chance in "
    "seventy-six thousand. That single point now costs eleven point two, as much as a hundred and "
    "eighty typical points, and eighteen percent of the whole loss. One wrong label can dominate the "
    "score.",
    [{"at": 0.03, "event": "the B06 clusters return; the surest point gets a box"},
     {"at": 0.20, "event": "its label flips to the least likely class: its marker changes shape"},
     {"at": 0.38, "event": f"line: 'p ≈ 1 in {round(1 / ML['p_new_label'], -3):,.0f}'"},
     {"at": 0.52, "event": f"one tall bar grows in its track: 'one point {f(ML['loss_point'], 1)}'; "
                           f"line 'loss = −ln p = {f(ML['loss_point'], 1)}'"},
     {"at": 0.70, "event": f"a grid of {round(ML['as_many_typical_points'])} typical-point squares "
                           f"('at {f(ML['median_point_loss'], 3)} each') fills beside it"},
     {"at": 0.86, "event": f"share ring: {round(ML['share_of_total_after'] * 100)}% of the total loss, in terracotta"}],
    "One flipped label measured against the whole dataset's loss (executed on the B06 model).",
    "The one tall bar and the grid of typical points are built side by side and held."))

# ---------------------------------------------------------------- closing block
vdt = ["Training shrinks one number, the loss, not a count of right answers.",
       "Cross-entropy reads only the probability given to the right answer.",
       "The loss is minus the log of that probability, and it has no upper limit.",
       "Hedging costs a little, and being confidently wrong costs a lot more.",
       "A model that knows nothing scores the log of the number of choices.",
       "One wrong label can dominate the score, so clean labels matter."]
beats.append(remotion("BVDT", "VERDICT", "ClaudeVerdictArtifact", {
    "artifactTitle": "Verdict", "artifactHeading": "Cross-entropy, in six lines", "artifactLines": vdt},
    "Let's recap with Claude. Training shrinks one number, the loss, not a count of right answers. "
    "Cross-entropy reads only the probability given to the right answer. The loss is minus the log of "
    "that probability, and it has no upper limit. Hedging costs a little, and being confidently wrong "
    "costs a lot more. A model that knows nothing scores the log of the number of choices. And one "
    "wrong label can dominate the score, so clean labels matter.",
    [{"at": 0.05, "event": "verdict artifact card in on cream"},
     {"at": 0.15, "event": "heading types"},
     {"at": 0.25, "event": "lines 1–6 land on their spoken cue"}],
    "artifact-in", lead_silence_s=0.5))

prompt = ("Using only Python and NumPy, make three clusters of 50 points in 2D and train softmax "
          "regression on them with gradient descent. Print the loss and accuracy every 25 steps, "
          "starting at step 0. Then flip the label of the point the model is most sure about, and "
          "print that point's loss and the new average loss.")
prompt_spoken = ("Using only Python and NumPy, make three clusters of fifty points in 2D and train "
                 "softmax regression on them with gradient descent. Print the loss and accuracy every "
                 "twenty-five steps, starting at step zero. Then flip the label of the point the model "
                 "is most sure about, and print that point's loss and the new average loss.")
beats.append(remotion("BHTF", "YOUR_TURN", "ClaudeComposerAsk", {
    "greeting": "Your turn.", "topic": "YOUR TURN · CROSS-ENTROPY",
    "segment": "Watch a loss grade confidence", "command": prompt,
    "runningText": "paste this into Claude…",
    "output": ["check: the step-0 loss is ln 3 ≈ 1.099",
               "check: loss keeps falling after accuracy stops moving",
               "check: the flipped point costs far more than any other"],
    "folderLabel": "@NikBearBrown", "modelLabel": "Claude"},
    "Your turn. Paste this into Claude: " + prompt_spoken + " "
    "Here's what to check. The step-zero loss should be the natural log of three, about one point one. "
    "The loss should keep falling after accuracy stops moving. And the flipped point should cost far "
    "more than any other. If the first number isn't one point one, ask Claude why.",
    [{"at": 0.02, "event": "composer card in on cream"},
     {"at": 0.08, "event": "greeting 'Your turn.' types"},
     {"at": 0.15, "event": "the prompt types into the composer"},
     {"at": 0.62, "event": "runningText 'paste this into Claude…'"},
     {"at": 0.72, "event": "three check lines cascade in as each is spoken"}],
    "type-on", role_note="HANDOFF LAW — prompt read aloud verbatim (numbers spoken as words), "
                         "then a 3-point rubric tied to B06 and B07."))

beats.append(remotion("BOUT", "OUTRO", "ClaudeTitleOutro", {"title": TITLE + ".", "handle": "@NikBearBrown", "slug": SLUG},
    f"{TITLE}. At Nik Bear Brown.",
    [{"at": 0.02, "event": "cream page; polarity seeded from slug"},
     {"at": 0.10, "event": "title types"}, {"at": 0.55, "event": "handle @NikBearBrown"},
     {"at": 0.70, "event": "slug-seeded mascot animates under the handle"}],
    "outro-card", kind="outro_voice", tail_silence_s=1.0,
    role_note="OUTRO-LOCK — exact title restate, hardcoded handle, spoken, no music."))

sheet = {"metadata": {
    "title": TITLE, "slug": SLUG, "topic": TOPIC, "skill": "ai-explainer",
    "brand": "claude-liam", "channel": "claude-liam", "audience": "makers and curious learners new to ML",
    "register": "Teardown", "engine": "kokoro", "voice": "am_onyx", "voice_kokoro": "am_onyx",
    "palette": "claude", "style_preset": "claude", "ground": "#FAF9F5", "aspect_ratio": "16:9",
    "greeting": GREETING, "persona": "Liam (in for Bear)", "in_for_bear": True,
    "folderLabel": "@NikBearBrown", "captions": False, "series_index": 9,
    "evidence": "demo/ce_demo.py -> demo/evidence.json, demo/RUN-LOG.txt",
    "pronounce": {},
    "tags": ["cross-entropy", "loss function", "machine learning", "softmax", "log loss",
             "training", "gradient descent"]},
    "beats": beats}

# ---- spine / length guards --------------------------------------------------------------
wc = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
assert 20 <= wc["B01"] <= 35, wc["B01"]
for b in beats:
    if b["beat_id"].startswith("B0") and b["beat_id"] not in ("B00", "B01"):
        assert 45 <= wc[b["beat_id"]] <= 70, (b["beat_id"], wc[b["beat_id"]])
assert len(vdt) == 6 and all(l in beats[-3]["narration_text"] or l[0].lower() + l[1:] in beats[-3]["narration_text"]
                             for l in vdt)
assert beats[0]["narration_text"].startswith("Hello, this is Liam, in for Bear.")
assert prompt_spoken in beats[-2]["narration_text"]

(HERE / "beat_sheet.json").write_text(json.dumps(sheet, indent=1, ensure_ascii=False), encoding="utf-8")

for b in beats:
    n = wc[b["beat_id"]]
    print(f"{b['beat_id']:5} {b.get('act',''):15} {n:4} words  ~{n/3.5:5.1f}s @3.5w/s")
total = sum(wc.values())
print(f"total {total} words  ~{total/3.5/60:.2f} min (3.5 w/s)")
