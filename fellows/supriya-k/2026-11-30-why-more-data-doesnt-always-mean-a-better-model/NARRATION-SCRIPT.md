# NARRATION-SCRIPT — why-more-data-doesnt-always-mean-a-better-model

**Format:** CLI-explainer, 15-beat spine (required 12 + three explain/output beats; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none — direct author attribution, visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism
stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16
is full-length.

**GATE P PASS — signed by Supriya 2026-12-05 (flags G, H: no change).** Every number spoken or shown traces to the saved output of
a script in `py/` (each run twice on 2026-12-05, byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** real outcomes mix a real pattern with noise. A model flexible enough to fit every
training case learns the noise as if it were a rule, so it looks perfect on what it has seen and fails on what
it hasn't. More data helps a model that has to find the pattern; a model that can memorise everything mostly
memorises more.

**Approved (your decisions):** the scikit-learn diabetes data; title kept, narration says "barely"/"about two
points" with real numbers; the 50-split medians carry every "more data" claim, and the single split (seed 6)
is used only for the picture (B04) and B01.

**Plain words for the voice:** "average miss" for mean absolute error; "the patients it learned from" /
"new patients" for training and test sets; "middle value" for median; "a tree … yes-or-no questions" for a
decision tree; "limit it" for regularisation. "Overfitting" is said once, after it has been shown (B05).

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why a model can ace the data it learned from, fail on new data, and why more data doesn't always fix it.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "why does my model score perfectly in training and badly on new data?"`;
output lines "it memorised the noise" / "test it on data it never saw".

**B01 — PROBLEM**
> Four hundred forty-two real patients, each with a diabetes progression score a year later. One model learned from thirty of them and predicts their scores perfectly. On patients it hasn't seen, it misses by seventy-one points.

*On screen:* "442 patients · 10 measurements · progression score 25–346" (`data.out`). Then one model, two numbers
(`more_data.out`, 30 patients, the picture's split): "on the 30 it learned from: average miss **0.0**" → "on 412 new
patients: **71.4**". Chip "scikit-learn diabetes data · Efron et al. 2004".

**B02 — CLI**
> The ask. Fit two models to thirty patients' BMI, then test both on everyone else.

*On screen:* greeting "The ask,", `claude "fit a straight line and an unlimited tree to 30 patients' BMI, then test both on everyone else"`.

**B03 — CODE**
> One is a straight line. The other is a tree: it sorts patients with yes-or-no questions, and with no limit it keeps going until each patient has their own answer.

*On screen:* `py/models.py` verbatim (`models()` with the three models, and `score()`, which scores each model on
its own training patients and on new ones).

**B04 — OUTPUT (the picture)**
> Here they are, really fitted. The line follows the trend; the unlimited tree is a staircase through the dots. On its own thirty patients it misses by eleven points, the line by fifty-three. On four hundred twelve new patients, the line misses by fifty-two, the tree by about seventy.

*On screen:* the real fit (`fit_bmi.out`): BMI across, score up; the 30 training patients as dots; the straight line;
the tree's staircase through the dots. Then the 412 held-back patients fade in behind. Two score cards: line **53.0 →
52.1**, unlimited tree **10.7 → 70.5** ("learned from → new").

**B05 — WHY (noise)**
> Look at three patients with exactly the same BMI: scores of two hundred seventy-seven, sixty-seven, and one hundred nine. BMI can't explain that; it's noise. A flexible enough model learns the noise as a rule, and new patients don't follow it. That's overfitting.

*On screen:* the three real patients at BMI 27.0 (`fit_bmi.out`), scores 277 · 67 · 109, highlighted on the scatter.
Quote chip, ISLR: "picking up some patterns that are just caused by random chance".

**B06 — THE HONEST TEST**
> So the only honest test is patients the model never saw. A score on its own training data measures memory, not skill.

*On screen:* "learned from" vs "never saw" as two piles. Quote chip, scikit-learn: "would have a perfect score but
would fail to predict anything useful on yet-unseen data".

**B07 — CLI (the change)**
> The change. Give the models more data: thirty, then a hundred, then three hundred patients, using all ten measurements, over fifty different random splits.

*On screen:* greeting "The change,", `claude "give each model 30, 100, then 300 patients, all ten measurements, and test on the rest; repeat over 50 splits"`,
running "updating…".

**B08 — CODE (revised)**
> Fifty splits, so no lucky draw decides the result. We keep the middle value for each model.

*On screen:* `py/more_data.py` verbatim (`medians()`).

**B09 — OUTPUT**
> The unlimited tree is perfect on its own patients every time: a miss of zero. On new patients: sixty-six, then sixty-four, then sixty-three. The straight line: fifty-five, forty-six, forty-five.

*On screen:* three groups of bars from `more_data.out` (medians of 50): unlimited tree "learned from 0.0 · 0.0 · 0.0",
"new 65.8 · 63.6 · 63.4"; straight line "new 55.1 · 46.3 · 44.6".

**B10 — THE CATCH**
> Here's the catch. Ten times the data made the tree only about two points better, and it still missed by more than the straight line trained on just thirty.

*On screen:* "30 → 300 patients: 65.8 → 63.4 (about 2 points)" for the unlimited tree; then "tree with 300: 63.4 >
line with 30: 55.1".

**B11 — WHY, AND THE FIX**
> The line can't memorize, so more patients pull it toward the real trend. The unlimited tree memorizes the new patients too, noise and all. The fix is to limit it: stopped at three questions, it misses by fifty.

*On screen:* the line's gap closing (learned-from vs new: 34.8 vs 55.1 → 42.9 vs 44.6); the unlimited tree's gap
staying (0.0 vs 63.4). Then "tree, 3 levels: 61.7 → 54.0 → 50.2". Chip, scikit-learn: "setting the maximum depth of
the tree [is] necessary to avoid this problem".

**B12 — SUMMARY**
> So judge a model on data it hasn't seen. More data helps a model that has to find the pattern. A model that can memorize everything mostly memorizes more.

*On screen:* three lines: "test on data it never saw" · "more data helps a model that must find the pattern" · "a
model that can memorise everything mostly memorises more".

**B13 — NEXT STEPS**
> Your turn. Paste this into Claude: split my data, fit a simple and a flexible model, and show each one's error on the training part and on the held-back part. Watch for the gap.

*On screen:* greeting "Your turn.", `claude "split my data, fit a simple and a flexible model, and show each one's error on the training part and on the held-back part"`,
running "paste this into Claude…".

**B14 — OUTRO**
> Why more data doesn't always mean a better model. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "Why More Data Doesn't Always Mean a Better Model" with full-size "Supriya".

---

**Word count:** 438 spoken words. The last reel ran about 2.58 words a second, so this should land near 170s. If measured audio passes ~172s, I tighten wording (not beats) and re-measure
before rendering.
