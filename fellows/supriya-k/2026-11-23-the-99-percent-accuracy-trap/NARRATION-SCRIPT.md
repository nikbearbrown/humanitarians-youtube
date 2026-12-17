# NARRATION-SCRIPT — the-99-percent-accuracy-trap

**Format:** CLI-explainer, 15-beat spine (required 12 + three explain/output beats; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none — direct author attribution, visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism
stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16
is full-length.

**GATE P PASS — signed by Supriya 2026-12-05 (flags G, H: no change).** Every number spoken or shown traces to the saved output of
a script in `py/` (each run twice on 2026-12-05, byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** when the thing you're looking for is rare, a model can be right almost every time by
never looking for it. Accuracy counts every answer equally, so it can't see the misses. Two questions can:
how many real cases were caught (recall), and how many alarms were real (precision). Catching more costs
more false alarms, and the right balance depends on what each mistake costs.

**Approved (your decisions):** the ULB/Worldline card-fraud data; counts only, no money; cutoffs 0.9, 0.5,
0.1 and 0.01.

**Plain words for the voice:** "cutoff" for threshold; "four boxes" / "four outcome counts" for the confusion
matrix (named once on screen); "a simple, standard model" for logistic regression (named on screen in the
code).

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why a model can be 99% accurate and still catch nothing, and what to measure instead.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "can a model be 99% accurate and still useless?"`;
output lines "yes, when the thing you want is rare" / "ask what it caught".

**B01 — PROBLEM**
> Here's real card data: nearly two hundred eighty-five thousand transactions, four hundred ninety-two of them fraud. A model that never says fraud scores ninety-nine point eight three percent accuracy. It catches none of it.

*On screen:* "284,807 transactions · 492 fraud" (`data.out`), a strip with the fraud share as a sliver (about
0.17%, Flag B). Then "never says fraud" → **99.83% accurate** → stamp "caught 0 of 148" (`baseline.out`).
Chip "ULB / Worldline · real transactions, Sept 2013".

**B02 — CLI**
> The ask. Score a model that never flags fraud, on the real data.

*On screen:* greeting "The ask,", `claude "score a model that never flags fraud on the real card-fraud data"`.

**B03 — CODE**
> This model ignores every input and always gives the most common answer: legitimate. We test it on thirty percent of the data we held back, with a hundred forty-eight frauds among them.

*On screen:* `py/baseline.py` verbatim (`DummyClassifier`, fit, predict). Chip "test set: 85,443 transactions ·
148 fraud" (`data.out`).

**B04 — OUTPUT (four boxes)**
> Sort its answers into four boxes. Over eighty-five thousand legitimate transactions, correctly passed. Zero false alarms. Zero frauds caught. And a hundred forty-eight frauds, every one let through.

*On screen:* the confusion matrix as four boxes (`baseline.out`): legit passed **85,295** · false alarms **0** ·
caught **0** · missed **148**, the last box in terracotta. Label "confusion matrix".

**B05 — WHY ACCURACY HIDES IT**
> Accuracy is right answers divided by all answers. Ninety-nine point eight percent of transactions are legitimate, so getting those right is almost the entire score. Accuracy never asks about the fraud.

*On screen:* accuracy = (85,295 + 0) ÷ 85,443 = 99.83%, the big box filling the numerator. "the 148 missed: 0.17%
of the score". Quote chip, Google ML Crash Course: "would score 99% on accuracy, despite being useless".

**B06 — WHAT TO MEASURE**
> Two questions do. Recall: of the real frauds, how many did it catch? Zero of a hundred forty-eight. Precision: of its alarms, how many were real fraud? It raised none, so there's nothing to measure.

*On screen:* recall = caught ÷ all real fraud = 0 ÷ 148 = **0%**; precision = real fraud among alarms ÷ alarms =
0 ÷ 0 = **undefined** (Flag D). Each question points at its boxes.

**B07 — CLI (the change)**
> The change. Train a real model that gives each transaction a fraud probability, then move the cutoff where it says fraud.

*On screen:* greeting "The change,", `claude "train a real model, then move its fraud cutoff and score each setting"`,
running "updating…".

**B08 — CODE (revised)**
> It's a simple, standard model. Above the cutoff means fraud. We try four cutoffs, from ninety percent down to one percent, and score each one.

*On screen:* `py/model.py` verbatim (fit, probabilities, the cutoff loop). Chip "logistic regression · same split".

**B09 — OUTPUT**
> Accuracy barely moves: ninety-nine point seven six to ninety-nine point nine three. But frauds caught climb from seventy to a hundred twenty-four, and false alarms from seven to a hundred seventy-eight.

*On screen:* four rows from `model.out` (cutoff · accuracy · caught of 148 · false alarms). The accuracy column
nearly frozen; the caught and false-alarm columns as growing bars.

**B10 — THE TWIST**
> Now the twist. The setting that catches the most fraud, a hundred twenty-four of a hundred forty-eight, scores lower accuracy than the model that catches none. By accuracy, the useless model wins.

*On screen:* two cards side by side: "never says fraud · 99.83% · caught 0" vs "cutoff 1% · 99.76% · caught 124".
Stamp on the first: "ranked higher by accuracy". Quote chip, ULB handbook: "an artifact of the class imbalance".

**B11 — THE TRADE-OFF**
> That's the real trade-off. Catching more fraud means more false alarms, and precision falls from ninety-one percent to forty-one. Which cutoff is right depends on what a missed fraud costs, compared with blocking an honest customer.

*On screen:* recall rising (47% → 84%) against precision falling (91% → 41%) across the four cutoffs
(`model.out`). Then the two costs: "missed fraud" ⇄ "blocked honest customer". Chip "precision and recall often show
an inverse relationship · Google ML Crash Course".

**B12 — SUMMARY**
> So for rare events, ask two questions: how many of the real cases did it catch, and how many of its alarms were real? Accuracy answers neither.

*On screen:* the two questions as chips ("recall: caught ÷ real cases", "precision: real ÷ alarms"), then
"accuracy: right ÷ all — blind to rare misses".

**B13 — NEXT STEPS**
> Your turn. Paste this into Claude: for my model, show the four outcome counts, precision and recall, and how they change as I move the cutoff. Look for the box accuracy hides.

*On screen:* greeting "Your turn.", `claude "for my model, show the four outcome counts, precision and recall, and how they change as I move the cutoff"`,
running "paste this into Claude…".

**B14 — OUTRO**
> The ninety-nine percent accuracy trap. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "The 99% Accuracy Trap" with full-size "Supriya".

---

**Word count:** 410 spoken words. The last reel ran about 2.63 words a second, so this should land near 156s.
If measured audio passes ~172s, I tighten wording (not beats) and re-measure before rendering.
