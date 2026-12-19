# SCRIPT — Your Model Can't Beat Your Labels

Week ending 2026-12-18 · `ai-` track.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:46.1** across 8 beats. Master 16:9 3840×2160 · 165.46s.

---

### B00 — ASK · 20.74s

*ClaudeComposerAsk — greeting `Zdravo, Jainil` (Serbo-Croatian)*

> Zdravo. This is Jainil. Your labelling process agrees with itself about ninety-five percent of the time, and the number on the roadmap says ninety-seven. Those two things cannot both be true, and the reason is not the model. Today: what wrong labels actually cost you, which is not the number almost anybody guesses, and the moment in training where a model quietly throws away the thing you wanted it to learn.

### B01 — BLUF · 11.48s (+0.8s lead silence)

*BrutalistHesitantWriter — types **better**, deletes it, types **worse***

> Train it to convergence and the model gets worse. Not worse at your test set. Worse at the actual job. It learns the rule early, and then it spends the rest of training learning the mistakes in your labels, one at a time.

### B02 — SETUP · 18.94s

*ClaudeBarChart — five bars, 98 down to 70*

> Start with the part that has nothing to do with training. If five percent of your test labels are wrong, then a model that is right about everything scores ninety-five. Not because it made a mistake, but because the answer key did. Ten percent wrong caps you at ninety. Twenty percent caps you at eighty. That is a ceiling on what your evaluation can report, and no amount of modelling moves it.

### B03 — BODY · 29.28s

*PairedBars — ceiling in ink, what it actually knows in terracotta*

> Now train on those labels and score the result against clean ones, so we can see what the model genuinely knows rather than what the answer key says. Two percent noise: the ceiling is ninety-eight and the model knows ninety-seven point six. Ten percent: ceiling ninety, model eighty-eight point six. Twenty percent: ceiling eighty, model seventy-six point three. Train it all the way and the model lands at, or just under, the quality of its labels — and further under as the noise climbs. Which sounds like a law of nature, and is not.

### B04 — BODY · 36.62s

*DoubleDescentCurve — two lines crossing, threshold on the peak*

> Here is the part nobody shows you. Same twenty percent noise, eight hundred and fifteen wrong labels out of four thousand, and this is what happens across training. By step one hundred the model is at ninety-three point eight percent on clean labels. It has learned the rule and it is ignoring the exceptions, and it is already far better than the eighty percent its own test set is capable of reporting. Then it keeps going. By step four thousand it has fitted ninety-eight percent of the wrong labels, and its real accuracy has fallen to seventy-six. It gave up seventeen point seven points of genuine knowledge in order to memorise eight hundred and fifteen mistakes, and it stays there all the way out to thirty thousand.

### B05 — LAND · 22.78s

*StageRail — three stages*

> So, three things, and none of them need a better model. Measure your labels: take a sample, label it twice, count how often the two disagree. That number is your ceiling and most teams have never computed it. Second, stop when your held-out score stops improving, because the peak comes early and training past it costs real accuracy. And third, be suspicious of any score that sits above your label quality, because that is not skill, it is your model agreeing with your mistakes.

### B06 — HANDOFF · 21.55s

*ClaudeComposerAsk — the prompt to paste*

> Your turn. Paste this into Claude. Take two hundred rows from the labelled set you trust most, have them labelled again independently, and count how often the two passes disagree. Divide by two hundred, subtract from one hundred, and you have your ceiling. Then put it next to the accuracy you are currently reporting. If the reported number is higher, you are not measuring skill. And if it turns out nobody can double-label two hundred rows, that is the finding.

### B07 — OUTRO · 3.93s

*HaiTitleOutro — title restate · `@HumanitariansAI`*

> Your model can't beat your labels. This is Jainil. Subscribe.

---

## Figures spoken, and where they come from

Every figure is in `label_noise_results.json`. The ceiling values are
computed in closed form and confirmed by measurement; the rest are measured.

| Spoken | Exact | Key |
|---|---|---|
| 95 / 90 / 80 caps | 95.00 / 90.00 / 80.00 | `ceiling[*].closed_form` |
| 98 and 97.6 | 98.00 / 97.58 | `sweep[1]` |
| 90 and 88.6 | 90.00 / 88.61 | `sweep[3]` |
| 80 and 76.3 | 80.00 / 76.28 | `sweep[4]` |
| 815 wrong in 4,000 | 815 | `memorisation.n_flipped` |
| 93.8% at step 100 | 93.835% | `memorisation.best_clean_test` |
| 98% of wrong labels fitted | 98.40% | `curve[4000]` |
| fallen to 76 | 76.28% | `curve[4000]` |
| 17.7 points given up | 17.705 | `clean_test_given_up` |
| flat to 30,000 | 76.13% | `curve[30000]` |

## One rounding, corrected before recording

B04's narration originally said "seventeen and a half points" where the
caption and the results file both say **17.7**. A viewer would have seen the
two disagree on screen. Changed to "seventeen point seven" before audio was
generated.

B03's narration originally said the model "lands at roughly the quality of
its labels". At 30% noise the gap is 5.5 points, which "roughly at" does not
describe. It now says "at, or just under, the quality of its labels — and
further under as the noise climbs."
