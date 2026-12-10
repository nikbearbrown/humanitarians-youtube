# FACTCHECK — Compared To What?

Commissioned topic: **"How AI is used to predict forest fires"**, retitled.

Two primary sources, read directly. SOURCES.md holds the verbatim quotes.

---

## Every on-screen figure

| Figure | Beat | Source | Status |
|---|---|---|---|
| Neural network AUC-PR 28.4 | B03, B04 | Huot et al., Table II | ✓ verbatim |
| Random forest 22.5 | B03 | Table II | ✓ |
| Logistic regression 19.8 | B03 | Table II | ✓ |
| Persistence 11.5 | B03 | Table II | ✓ |
| +8.6 over logistic regression | B04 | 28.4 − 19.8, my arithmetic | ✓ stated as a difference |
| +16.9 over persistence | B04 | 28.4 − 11.5, my arithmetic | ✓ |
| precision 33.6 vs 32.5 | B04 | Table II | ✓ and the paper's "nearly the same precision" |
| 18,545 samples · 1 km · CONUS 2012–2020 | B03 | §II-A, §II-C | ✓ |
| F1 0.259 default | B05 | Bennett et al., Abstract + Table 1 | ✓ |
| F1 0.498 burn duration | B05 | Abstract + Table 1 | ✓ |
| F1 0.539 duration + wind | B05 | Abstract + Table 1 | ✓ |
| 19,848 burn days · 2,210 fires · 2014–2024 | B05 | Abstract, Methods | ✓ |
| "perfectly known beforehand" | B06 | Methods, scenario 2 | ✓ quoted, attributed |
| "known ahead of time" | B06 | Methods, scenario 3 | ✓ quoted |
| 204 candidate perimeters per burn day | B06 | Methods, scenario 3 | ✓ verbatim |
| "maximizes F1 score" per burn day | B06 | Methods, scenario 3 | ✓ verbatim |
| "potential upper-bound for performance" | B06 | Methods, scenario 3 | ✓ quoted |
| "using future information" | B06 | Methods | ✓ quoted |
| "at least 6%" vs 28.4 − 22.5 = 5.9 | B07 | Huot §V-A + Table II | ✓ both from the same paper |

**All percentages in B03/B04 are AUC-PR**, which is what the paper reports, and
the narration says so. **All F1 figures in B05/B06 are the Table 1 per-burn-day
averages**, not the Table 2 per-fire averages (0.284 / 0.504 / 0.553), and the
citation strip says which.

---

## The three limits, all on screen in B07

### 1. A source I could not finish reading

The W.I.S.E. article page was readable to roughly **78,900 of 129,271
characters**. The rest of the Discussion and the entire Conclusion were not
readable.

Two claims that appeared **only in a non-verbatim summary** have therefore been
cut from the reel entirely:

- that scenarios 2 and 3 are "unrealistically high compared to operational use"
- advice on how users should weigh W.I.S.E. predictions in decision-making

Both would have strengthened the reel's argument. Neither is in it. B07 says
this on screen, because a source you cannot finish reading is a limit on the
claim, not a detail for the paperwork.

### 2. The benchmark paper's own arithmetic

Huot et al. §V-A states the simpler baselines are "as least 6% lower than the
neural network". Their Table II gives 28.4 (NN) and 22.5 (RF) — a gap of
**5.9**, not 6 or more. The gap over logistic regression is 8.6, so the
*sentence* is true of logistic regression and not of random forest.

This is minor and does not change the paper's conclusion. It is on screen
because it is their number against their own sentence, and because the reel's
whole subject is reading comparisons carefully.

### 3. No base rate, so no coin-flip comparison

How rare a next-day fire cell actually is **is not stated in the readable part**
of Huot et al. The paper says only that the data "contains more 'no fire' than
'fire' samples" and that it uses AUC-PR "because AUC PR is a more effective
diagnostic metric for imbalanced binary classification".

So the reel makes **no claim** about what a random, always-negative, or
coin-flip predictor would score — which is the natural next question after
seeing 28.4%, and the reel says plainly that it cannot answer it.

---

## What the reel deliberately does NOT claim

- **That these numbers describe wildfire prediction in general.** B01 exists to
  prevent exactly that: fire danger, ignition, detection and spread are four
  different problems, and both sources measure only next-day spread.
- **That AI does not work here.** B04 states the win is real and quantifies it;
  B08's excitement line is specific about what both papers represent — a public
  benchmark that includes a persistence baseline, and an operational assessment
  across nearly 20,000 burn days rather than a handful of case studies.
- **That W.I.S.E. is an AI model.** It is a fire-behaviour simulation engine.
  The reel uses it as the operational comparison point and never calls it
  machine learning. Conflating simulation with AI would be the central error
  available in this topic.
- **That 0.539 is a forecast score.** It is the paper's own "potential
  upper-bound", selected per burn day against the observed perimeter. That is
  the hero beat.
- **Anything about a specific fire, agency, vendor or product.** None named.

---

## Scope decision, recorded before anything was built

The brief asked how AI is used to predict forest fires. A tour of techniques
would be filler and would date quickly. The reel instead gives the viewer the
question that determines whether any such number means anything — compared to
what — and answers it twice with real figures: once against a persistence
baseline on a public benchmark, and once against a system's own hindsight.
