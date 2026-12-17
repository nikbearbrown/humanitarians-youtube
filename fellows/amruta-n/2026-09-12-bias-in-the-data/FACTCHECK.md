# FACTCHECK — bias-in-the-data

Status: **GATE F OPEN — pending author sign-off (2026-09-16).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) and,
for the external-world rows, against primary sources cited inline. Read the
verdict key before trusting a row.

**This reel is different from the runway-risk series: it asserts real
external-world facts about third parties.** The runway-risk reels were
first-person attestations about the author's own repo, so their factchecks were
mostly consistency checks. Here B04 makes three empirical claims about
documented harms in lending, hiring and face recognition. Those are the
load-bearing rows (13–16) and they are checked against primary literature, not
against the beat sheet.

Headline: **the reel is substantially accurate.** Two rows need the author's
attention before ship — row 14 (the lending claim is true of *lenders*, but the
algorithmic evidence points at pricing, not denial) and row 10 (the "rewarded
for being confident" mechanism is the reel's loosest technical statement).

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, or against a cited primary source. Claim holds as stated. |
| ⚠️ NEEDS ATTENTION | Materially imprecise, overclaimed, or attributed to the wrong mechanism. Author should decide before ship. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | meta | Title, slug, channel, series, voice (`am_onyx`), palette (`claude`), aspect 16:9 all internally consistent | ✅ VERIFIED | beat_sheet.json metadata |
| 2 | meta | 8/8 beats filled, 0 slates, all REMOTION, locked total 143.28s (2:23) | ✅ VERIFIED | beat sheet build block + per-beat durations |
| 3 | meta | `date` is 2026-09-18; the build stamp is 2026-09-14 and today is 2026-09-16 | 📝 NOTE | The reel is dated two days in the future. Fine if that is a scheduled publish date; otherwise correct it. |
| 4 | B00 | "a model learns everything it knows from data that humans produced" | 📝 NOTE | True of supervised learning, which is the reel's subject. Not universally true of ML — self-play RL (AlphaZero) learns from generated experience, not human data. The reel's scope makes this fair, but it is stated absolutely. |
| 5 | B00 | "an AI model doesn't remove bias. It learns it, repeats it, and often makes it worse" | ✅ VERIFIED | The thesis; supported by rows 11–16. "Often" is appropriately hedged. |
| 6 | B01 | "A machine-learning model has no values of its own" | ✅ VERIFIED | Accurate for the supervised-learning framing. A model optimizes an objective; the values sit in the objective and the data, not the weights. |
| 7 | B01 | "It's not malfunctioning. It's doing exactly what it was trained to do." | ✅ VERIFIED | Correct, and the most important conceptual point in the reel. Bias here is a data/specification failure, not a software defect. |
| 8 | B02 | Hypothetical: company trains a résumé screener on 10 years of its own hiring; model down-ranks non-matching candidates | ✅ VERIFIED | Correctly framed as hypothetical ("Picture a company"). Mechanically sound. |
| 9 | B02 | The hypothetical closely mirrors a real, named case the reel never names | 📝 NOTE | Amazon built exactly this (started 2014, scrapped by 2017): trained on ~10 years of résumés, penalized the token "women's", downgraded two all-women's colleges. Naming it would strengthen B02 at no cost. Note Amazon states the tool was never used by recruiters to evaluate candidates — so "automates their past bias at scale" is the hypothetical's ending, not Amazon's documented one. [AI Incident DB 37 / Reuters 2018](https://incidentdatabase.ai/cite/37/) |
| 10 | B03 | "A model is rewarded for being confident and consistent" | ⚠️ NEEDS ATTENTION | **Loosest technical claim in the reel.** Standard training minimizes a loss that rewards *correct* prediction, not confidence as such; a well-calibrated model is not rewarded for overconfidence. Modern deep nets *are* empirically miscalibrated toward overconfidence (Guo et al., 2017), so the conclusion survives — but the stated mechanism ("rewarded for") is not the training objective. Suggested rewrite: "models tend to be overconfident, and they are relentlessly consistent." |
| 11 | B03 | "it applies the bias uniformly, every time, with none of a human's occasional hesitation" | ✅ VERIFIED | Determinism/consistency is a real property of a fixed model at inference. The contrast with human variance is fair. |
| 12 | B03 | Outputs become tomorrow's training data; the bias compounds through a feedback loop | ✅ VERIFIED | Well documented. [Ensign, Friedler, Neville, Scheidegger & Venkatasubramanian, "Runaway Feedback Loops in Predictive Policing" (2017)](https://arxiv.org/pdf/1706.09847), building on Lum & Isaac (2016), shows the loop in simulation on Oakland drug-crime data: the system predicts future *policing*, not future crime, and hyper-surveils already over-policed neighbourhoods. |
| 13 | B04 | "This isn't hypothetical" — framing that rows 14–16 are documented, unlike B02 | ✅ VERIFIED | Structurally honest; the reel correctly separates its hypothetical from its evidence. |
| 14 | B04 | "Biased models have denied loans along racial lines" | ⚠️ NEEDS ATTENTION | **True of lenders; the algorithmic attribution is the weak link.** The Markup's 2021 analysis of 2M+ 2019 conventional mortgage applications, holding 17 variables constant, found lenders 80% more likely to deny Black applicants, 70% Native American, 50% Asian/Pacific Islander, 40% Latino ([The Markup](https://themarkup.org/denied/2021/08/25/the-secret-bias-hidden-in-mortgage-approval-algorithms)). But the best-known *algorithmic* lending study (Bartlett et al., UC Berkeley) found algorithmic lenders did **not** discriminate on approval — the algorithmic harm was in **pricing**, with Black and Latino borrowers paying 5.6–8.6 bp more interest, roughly $450M/yr ([Berkeley Haas](https://newsroom.haas.berkeley.edu/minority-homebuyers-face-widespread-statistical-lending-discrimination-study-finds/)). As narrated, the reel attributes denial to models. The cleaner true statement: "lending has denied loans along racial lines, and algorithms have priced them higher." |
| 15 | B04 | "mis-ranked résumés by gender" | ✅ VERIFIED | Amazon's scrapped recruiting engine; see row 9, whose deployment caveat applies. |
| 16 | B04 | "misidentified faces far more often for some groups than others" | ✅ VERIFIED | **Strongest-sourced claim in the reel.** [NIST FRVT Part 3, NISTIR 8280 (2019)](https://nvlpubs.nist.gov/nistpubs/ir/2019/nist.ir.8280.pdf): false-positive differentials are widespread, highest for American Indian, elevated for African American and Asian; in 1:N matching, highest for African American women. [Gender Shades, Buolamwini & Gebru (2018)](https://proceedings.mlr.press/v81/buolamwini18a.html): up to 34.7% error for darker-skinned women vs 0.8% for lighter-skinned men. "Far more often" is if anything an understatement. |
| 17 | B04 | "A human decision can be questioned. 'The model said so' feels final." | 📝 NOTE | Rhetorical, not empirical — a claim about perception. Reads as true and is not presented as a study finding. "Automation bias" is the established term if the author wants to anchor it. |
| 18 | BVDT | "you can't just tweak the algorithm — you have to confront the data" | 📝 NOTE | The reel's thesis, and slightly overstated. There is a substantial algorithmic-fairness literature on in-processing and post-processing interventions that help without changing the data. Data is a necessary lever, not the only one. "You can't *only* tweak the algorithm" would be defensible without weakening the teach. |
| 19 | BVDT | "Fairness isn't a setting you switch on at the end. It's a data problem you address from the start." | ✅ VERIFIED | Consistent with row 18's caveat; directionally correct and well supported as guidance. |
| 20 | BHTF | "ask one question: what data taught it that?" | ✅ VERIFIED | Actionable, no factual content. |
| 21 | BOUT | Outro title / handle / subline match metadata | ✅ VERIFIED | beat_sheet.json |
| 22 | all | No external-world claim is presented with a number on screen | 📝 NOTE | Every statistic above lives in this file, not in the reel. Defensible for a 2:23 explainer, but the viewer gets "far more often" without the 34.7%-vs-0.8% that would make it land. Consider one on-screen figure in B04. |

## Summary

- **22 rows: 13 ✅ VERIFIED · 2 ⚠️ NEEDS ATTENTION · 7 📝 NOTE**
- The two ⚠️ rows (10, 14) are *precision* problems, not falsehoods. The reel's
  thesis survives either way; both fixes are one-line rewrites.
- Nothing in this reel is unsupported invention. The three headline harms in B04
  are real, documented, and if anything stated more mildly than the literature.

## Provenance of this file

Written 2026-09-16 by Claude in the same session that compiled the cut, because
the reel had no paperwork set and GATE F blocks both `run` and `final` without
one. The other three reels in `ai-stem-videos/youtube/` are also missing theirs.
Sources were checked this session; rows 9, 12, 14 and 16 carry live links. The
author has **not** signed off.
