"""Builds beat_sheet.json for "Dropout, Training With Missing Pieces".

On-screen numbers are read from demo/evidence.json (produced by demo/dropout_demo.py), never typed.
Narration speaks numbers as words; make_sheet asserts each spoken figure still matches the evidence.
Re-running this OVERWRITES beat_sheet.json (drops measured audio fields) — rerun audio after.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ev = json.loads((HERE / "demo" / "evidence.json").read_text(encoding="utf-8"))
S = ev["setup"]
SC = ev["scaling"]
M = ev["main"]
SH = M["show"]
EN = ev["ensemble"]
SW = {r["p"]: r for r in ev["sweep"]}

TITLE = "Dropout, Training With Missing Pieces"
SLUG = "claude-liam-dropout"
TOPIC = "MACHINE LEARNING · DROPOUT"
GREETING = "Hello, Liam"


def f(x, nd=3):
    return f"{x:.{nd}f}".rstrip("0").rstrip(".") if x else "0"


# ---- guard the spoken figures against the evidence (numbers-as-words drift check) ----
assert S["n_train"] == 20 and S["n_test"] == 1000 and S["hidden"] == [100, 100] and S["weights"] > 10000
assert round(SH["no_dropout"]["train_mse"], 4) == 0.0063 and round(SH["no_dropout"]["test_mse"], 2) == 0.58
assert round(SH["dropout"]["train_mse"], 3) == 0.012 and round(SH["dropout"]["test_mse"], 3) == 0.083
assert SC["h"] == 0.8 and SC["p"] == 0.5 and round(SC["kept_value"], 1) == 1.6 and round(SC["mean_of_200k_draws"], 1) == 0.8
assert round(M["no_dropout"]["median_test_mse"], 3) == 0.106 and round(M["dropout"]["median_test_mse"], 3) == 0.069
assert M["seeds_where_dropout_wins"] == 7 and M["n_seeds"] == 10
assert round(EN["mean_abs_gap_full_vs_avg"], 3) == 0.033 and round(EN["mean_abs_spread_single_thinned"], 2) == 0.14
assert all(0.065 <= SW[p]["median_test_mse"] <= 0.075 for p in (0.1, 0.3, 0.5, 0.7))        # "around zero point zero seven"
assert round(SW[0.9]["median_test_mse"], 3) == 0.147 and SW[0.9]["median_test_mse"] > SW[0.0]["median_test_mse"]
assert all(SW[p]["median_train_mse"] > SW[0.0]["median_train_mse"] for p in (0.1, 0.3, 0.5, 0.7, 0.9))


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
no_m, do_m = M["no_dropout"], M["dropout"]

# ---------------------------------------------------------------- B00 cold open
ask = "How can switching off random neurons make a network better? Show me with real numbers."
beats.append(remotion("B00", "ASK", "ClaudeComposerAsk", {
    "greeting": GREETING, "topic": TOPIC, "segment": TITLE, "command": ask,
    "runningText": "training twenty networks…",
    "output": [f"no dropout: training error {f(no_m['median_train_mse'], 4)}, test error {f(no_m['median_test_mse'])}",
               f"dropout 0.5: training error {f(do_m['median_train_mse'], 3)}, test error {f(do_m['median_test_mse'])}",
               f"dropout won on {M['seeds_where_dropout_wins']} of {M['n_seeds']} datasets"],
    "folderLabel": "@NikBearBrown", "modelLabel": "Claude"},
    "Hello, this is Liam, in for Bear. The ask: how can switching off random neurons make a network "
    "better? Show me with real numbers.",
    [{"at": 0.02, "event": "composer card fades in on cream"},
     {"at": 0.10, "event": "greeting 'Hello, Liam' types above the composer"},
     {"at": 0.30, "event": "the ask types in"},
     {"at": 0.72, "event": "runningText 'training twenty networks…' appears"},
     {"at": 0.84, "event": "three result lines cascade in (medians over 10 datasets)"}],
    "type-on", role_note="COLD OPEN LAW — ask lands answered; Liam introduced in first breath."))

# ---------------------------------------------------------------- B01 BLUF
beats.append(remotion("B01", "BLUF", "BrutalistHesitantWriter", {
    "text": "Switching off neurons\nmakes a network worse.",
    "triggerWords": "makes a network worse", "replacementWords": "helps a network generalize",
    "seed": "claude-liam-dropout-b01", "face": "serif", "fontSize": 160,
    "lineSpacing": 3.1, "align": "center", "charMs": 28, "jitter": 18,
    "mistakeRate": 0, "hesitateWithin": 0, "hesitateBetween": 0},
    "Switching off random neurons during training helps a network generalize. No neuron can count on "
    "its neighbours, so the network learns sturdier features, and fits the pattern instead of the noise.",
    [{"at": 0.0, "event": "cream page holds; caret blinks"},
     {"at": 0.12, "event": "types 'Switching off neurons / makes a network worse.'"},
     {"at": 0.50, "event": "'makes a network worse' turns terracotta, hesitates, backspaces"},
     {"at": 0.65, "event": "types 'helps a network generalize'"},
     {"at": 0.90, "event": "final lines settle: 'Switching off neurons / helps a network generalize.'"}],
    "hesitant-type", lead_silence_s=0.8,
    role_note="EXECUTIVE-SUMMARY LAW — misconception corrected: knocking out neurons sounds like damage; "
              "during training it is a regularizer that improves test performance (usually, not always)."))

# ---------------------------------------------------------------- body
beats.append(manim("B02", "B02_TooBig", "FRAMEWORK", "structure",
    "Start with the problem from the overfitting episode. Twenty noisy points from a smooth curve, and "
    "a network far too big for them: two layers of a hundred neurons, over ten thousand weights. "
    "Trained to the end, it nearly memorizes the points: training error zero point zero zero six. On a "
    "thousand fresh points, the error is zero point five eight. It learned the noise.",
    [{"at": 0.03, "event": "left: a network drawn as two columns of 8 neuron circles (standing in for 100 each), "
                           "with a chip '1 → 100 → 100 → 1 · 10,401 weights'"},
     {"at": 0.18, "event": "right: axes; the dashed true curve draws on; 20 ink dots drop off it by their noise"},
     {"at": 0.45, "event": "the trained network's curve draws through the dots, swinging between them"},
     {"at": 0.65, "event": f"counter 'training error {f(SH['no_dropout']['train_mse'], 4)}'"},
     {"at": 0.80, "event": f"counter 'test error · 1,000 fresh points {f(SH['no_dropout']['test_mse'], 2)}', "
                           "ringed by a terracotta box"}],
    "A 10,401-weight network fitted to 20 noisy points (seed 0, fixed in advance): near-zero training error, large test error.",
    "The fitted curve visibly swings between the dots it threads."))

beats.append(manim("B03", "B03_CoinFlips", "MECHANISM", "mechanism",
    "Dropout changes one thing in training. At every step, each hidden neuron is switched off with "
    "probability one half, its output set to zero for that step. On the next step, fresh coin flips "
    "pick a different set. So the network never trains as one fixed machine. Each step is a different "
    "thinned network, and no neuron can rely on a particular partner being there.",
    [{"at": 0.03, "event": "the network from B02, full size, every neuron solid"},
     {"at": 0.20, "event": "step 1: half the hidden neurons go hollow and their connections vanish (mask from the evidence)"},
     {"at": 0.45, "event": "step counter ticks 2, 3, 4…; a different hollow set each step"},
     {"at": 0.65, "event": "coin-flip chip 'each neuron: on with probability 1 − p = 0.5'"},
     {"at": 0.82, "event": "two neurons that were always lit together: one drops out, its partner lights in a terracotta ring "
                           "'no fixed partner'"}],
    "Dropout masks drawn on the network step by step (6 recorded masks from the demo).",
    "Each step visibly switches a different half of the neurons off."))

beats.append(manim("B04", "B04_Bookkeeping", "MECHANISM", "equation",
    "Here's the bookkeeping. Each neuron's output h is multiplied by a mask, one or zero, and divided "
    "by one minus p. Why divide? So the average stays put. With h at zero point eight and p at one half, "
    "the neuron sends either one point six or zero. Over two hundred thousand draws, the mean is zero "
    "point eight. At test time, every neuron is on: no mask, no division.",
    [{"at": 0.04, "event": "MathTex typesets: out = m · h / (1 − p)"},
     {"at": 0.14, "event": "box spotlight on m: chip 'mask: 1 (kept) or 0 (dropped)'"},
     {"at": 0.28, "event": "box spotlight on (1 − p): chip 'scale up what survives'"},
     {"at": 0.48, "event": f"worked: h = 0.8, p = 0.5 → kept {f(SC['kept_value'], 1)}, dropped 0; 'average: 0.8, unchanged'"},
     {"at": 0.66, "event": f"running-mean curve over draws (log scale) settles at {f(SC['mean_of_200k_draws'], 4)}"},
     {"at": 0.86, "event": "chip 'test time: all neurons on · no mask · no division'; terracotta box on the mean"}],
    "Inverted dropout, typeset, with one worked neuron and an executed running mean.",
    "The two outcome tiles alternate while the running mean converges to 0.8."))

beats.append(manim("B05", "B05_WithDropout", "WORKED_EXAMPLE", "data",
    "Same twenty points, same network, now trained with dropout at one half. Training error rises to "
    "zero point zero one two: it can't memorize as tightly. Test error falls from zero point five "
    "eight to zero point zero eight three. Across ten different datasets, the median test error fell "
    "from zero point one zero six to zero point zero six nine, and dropout won on seven of the ten.",
    [{"at": 0.03, "event": "two panels side by side: 'no dropout' (B02's swinging curve) and 'dropout 0.5'"},
     {"at": 0.15, "event": "right panel: the dropout network's curve draws, hugging the dashed truth"},
     {"at": 0.30, "event": f"counters under each panel: train {f(SH['no_dropout']['train_mse'], 4)} | "
                           f"{f(SH['dropout']['train_mse'], 4)}"},
     {"at": 0.45, "event": f"test {f(SH['no_dropout']['test_mse'], 2)} | {f(SH['dropout']['test_mse'], 3)}"},
     {"at": 0.62, "event": "below the panels, a strip of 10 datasets on a log scale: a pair of dots per dataset "
                           "(no dropout, dropout), joined by a line"},
     {"at": 0.80, "event": f"median ticks {f(no_m['median_test_mse'])} → {f(do_m['median_test_mse'])}; "
                           f"the {M['seeds_where_dropout_wins']} winning pairs in terracotta"}],
    "Executed with/without comparison on the fixed seed, then the 10-dataset paired result with medians.",
    "The two fits are held side by side; then all ten paired results land, losses included."))

beats.append(manim("B06", "B06_ManyNetworks", "MECHANISM", "data",
    "Why does it work? Two hundred hidden neurons give two to the two hundred possible thinned "
    "networks, all sharing one set of weights. Dropout trains a crowd. At test time, the full network "
    "stands in for the crowd's average. Check it: average a thousand thinned networks, and the full one "
    "lands within zero point zero three three of that average, about a quarter of one thinned network's spread.",
    [{"at": 0.03, "event": f"chip '2^200 ≈ 10^{round(EN['subnetworks_log10'])} thinned networks · one set of weights'"},
     {"at": 0.20, "event": "five thin grey curves draw: five random thinned networks, each a little different"},
     {"at": 0.45, "event": f"the average of {EN['k']} thinned networks draws in ink"},
     {"at": 0.62, "event": "the full network (no mask) draws over it, nearly on top; terracotta outline on the overlap"},
     {"at": 0.80, "event": f"'gap from the average' bars: 'full network {f(EN['mean_abs_gap_full_vs_avg'])}' and "
                           f"'one thinned net {f(EN['mean_abs_spread_single_thinned'], 2)}'"}],
    "The ensemble view, executed: thinned networks, their average, and the full network nearly on it.",
    "The five thinned curves scatter, the average settles, and the full network lands on it."))

beats.append(manim("B07", "B07_HowMuch", "FALSIFIABILITY", "data",
    "Dropout isn't free, and it isn't magic. Training error goes up, by design. The amount "
    "matters less than you'd think: from zero point one to zero point seven, test error stayed around "
    "zero point zero seven. At zero point nine, the network underfits: test error zero point one four "
    "seven, worse than no dropout at all. And on three of ten datasets, dropout lost.",
    [{"at": 0.03, "event": "axes: x 'dropout rate p' 0 to 0.9, y 'median error'; dashed noise floor 0.04"},
     {"at": 0.15, "event": "training-error dots land rate by rate, rising"},
     {"at": 0.35, "event": "test-error dots land: high at p = 0, flat from 0.1 to 0.7"},
     {"at": 0.62, "event": f"the p = 0.9 test dot jumps to {f(SW[0.9]['median_test_mse'])}, above the p = 0 dot; "
                           "terracotta box on it"},
     {"at": 0.82, "event": f"chip 'dropout lost on {M['n_seeds'] - M['seeds_where_dropout_wins']} of {M['n_seeds']} datasets'"}],
    "Executed sweep of the dropout rate (median over 10 datasets) with the noise floor, plus the losses.",
    "Train rises with p; test flattens, then breaks upward at 0.9."))

# ---------------------------------------------------------------- closing block
vdt = ["Dropout switches off a random set of neurons at every training step.",
       "Each step trains a different thinned network that shares the same weights.",
       "What survives is scaled up, so each neuron's average output stays the same.",
       "At test time every neuron is on, with no mask and no scaling at all.",
       "It trades higher training error for lower test error, on most datasets.",
       "With too much dropout, the network underfits and test error rises again."]
beats.append(remotion("BVDT", "VERDICT", "ClaudeVerdictArtifact", {
    "artifactTitle": "Verdict", "artifactHeading": "Dropout, in six lines", "artifactLines": vdt},
    "Let's recap with Claude. Dropout switches off a random set of neurons at every training step. Each "
    "step trains a different thinned network that shares the same weights. What survives is scaled up, "
    "so each neuron's average output stays the same. At test time every neuron is on, with no mask and "
    "no scaling at all. It trades higher training error for lower test error, on most datasets. And with "
    "too much dropout, the network underfits and test error rises again.",
    [{"at": 0.05, "event": "verdict artifact card in on cream"},
     {"at": 0.15, "event": "heading types"},
     {"at": 0.25, "event": "lines 1–6 land on their spoken cue"}],
    "artifact-in", lead_silence_s=0.5))

prompt = ("Using only Python and NumPy, draw 20 points from y = sin(pi x) with noise of standard "
          "deviation 0.2. Train a network with two hidden layers of 100 ReLU neurons, with and without "
          "dropout of 0.5, for 10000 Adam steps. Print the training and test error of both on 1000 "
          "fresh points. Repeat for five seeds, and tell me how often dropout helped.")
prompt_spoken = ("Using only Python and NumPy, draw twenty points from y equals sine of pi x with noise "
                 "of standard deviation zero point two. Train a network with two hidden layers of a "
                 "hundred ReLU neurons, with and without dropout of zero point five, for ten thousand "
                 "Adam steps. Print the training and test error of both on a thousand fresh points. "
                 "Repeat for five seeds, and tell me how often dropout helped.")
beats.append(remotion("BHTF", "YOUR_TURN", "ClaudeComposerAsk", {
    "greeting": "Your turn.", "topic": "YOUR TURN · DROPOUT",
    "segment": "Test dropout yourself", "command": prompt,
    "runningText": "paste this into Claude…",
    "output": ["check: dropout's training error is higher",
               "check: its test error is lower on most seeds, not all",
               "check: no mask and no scaling at test time"],
    "folderLabel": "@NikBearBrown", "modelLabel": "Claude"},
    "Your turn. Paste this into Claude: " + prompt_spoken + " "
    "Here's what to check. Dropout's training error should be higher. Its test error should be lower "
    "on most seeds, but maybe not all. And at test time there should be no mask and no scaling. If "
    "Claude's code still drops neurons when it tests, ask it to fix that.",
    [{"at": 0.02, "event": "composer card in on cream"},
     {"at": 0.08, "event": "greeting 'Your turn.' types"},
     {"at": 0.15, "event": "the prompt types into the composer"},
     {"at": 0.62, "event": "runningText 'paste this into Claude…'"},
     {"at": 0.72, "event": "three check lines cascade in as each is spoken"}],
    "type-on", role_note="HANDOFF LAW — prompt read aloud verbatim (numbers spoken as words), "
                         "then a 3-point rubric tied to B04, B05 and B07."))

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
    "folderLabel": "@NikBearBrown", "captions": False, "series_index": 10,
    "evidence": "demo/dropout_demo.py -> demo/evidence.json, demo/RUN-LOG.txt",
    "pronounce": {},
    "tags": ["dropout", "regularization", "overfitting", "neural networks", "machine learning",
             "generalization", "ensembles"]},
    "beats": beats}

# ---- spine / length guards --------------------------------------------------------------
wc = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
assert 20 <= wc["B01"] <= 35, wc["B01"]
for b in beats:
    if b["beat_id"].startswith("B0") and b["beat_id"] not in ("B00", "B01"):
        assert 45 <= wc[b["beat_id"]] <= 70, (b["beat_id"], wc[b["beat_id"]])
assert len(vdt) == 6
assert beats[0]["narration_text"].startswith("Hello, this is Liam, in for Bear.")
assert prompt_spoken in beats[-2]["narration_text"]

(HERE / "beat_sheet.json").write_text(json.dumps(sheet, indent=1, ensure_ascii=False), encoding="utf-8")

for b in beats:
    n = wc[b["beat_id"]]
    print(f"{b['beat_id']:5} {b.get('act',''):15} {n:4} words  ~{n/3.5:5.1f}s @3.5w/s")
total = sum(wc.values())
print(f"total {total} words  ~{total/3.5/60:.2f} min (3.5 w/s)")
