# Week 36 FACTCHECK (2026-12-24)

Film: "Counted Twice" . Angle A with B closing (`ANGLE.md`). Evidence: `MEASUREMENTS.md`, `experiment/measure.py`, `experiment/results.json`. Every claim the narration may make is listed here with a label: **model** (our simulation, measured), **algebra** (derived and checked exactly), **textbook** (a stated source). Claims not listed here may not appear in the narration. READ-ALOUD drafts do not exist yet; this is the claim inventory they must stay inside.

## 1. Derivation (algebra, checked)
Setup: effect of cause i is a_i; exposures x_i have unit variance and correlation matrix C; outcome L = sum_j a_j x_j + noise.
- **Single-cause slope.** Regressing L on x_i alone gives s_i = Cov(L, x_i) / Var(x_i) = sum_j a_j C_ij = a_i + sum over j not i of a_j C_ij. (The cause's own effect plus the effects of the causes it moves with, weighted by correlation.)
- **Stacked haircut** = sum_i s_i = 1'Ca. **True total** = 1'a. **Ratio** = 1'Ca / 1'a.
- **Equal correlation r:** 1'Ca = sum a + r (k-1) sum a, so ratio = **1 + (k-1) r**, for any effects a_i (equal or not).
- **Joint fit.** Estimates a_i without the extra terms. For n cases and noise sd sigma: Var(estimate_i) = (sigma^2 / n) [C^-1]_ii and Var(sum of estimates) = (sigma^2 / n) 1'C^-1 1. For equal correlation: [C^-1]_ii = (1 + (k-2) r) / ((1 - r)(1 + (k-1) r)) (for k = 2 this is 1 / (1 - r^2)) and 1'C^-1 1 = k / (1 + (k-1) r).
- **Exact check:** all four identities (ratio, [C^-1]_ii, 1'C^-1 1, and the k = 2 case) verified in exact rational arithmetic for k = 2 to 7 and r in {0, 1/10, 1/4, 1/2, 3/4, 9/10}, with unequal effects: **all hold**. (Scratch check, run 2026-12-24; rerun inside the film's measurement script if the algebra goes on screen.)

## 2. Claim table
| # | Claim the film may make | Type | Evidence | Verdict |
|---|---|---|---|---|
| 1 | A haircut measured on one cause alone, from past cases, also picks up the effect of causes that move with it. | algebra + model | s_i = a_i + sum a_j C_ij (section 1); E1 to E3. | SUPPORTED, **as a property of how a single-cause slope is defined.** |
| 2 | Adding single-cause haircuts overshoots the true total by 1 + (k-1) r when causes share correlation r. | model + algebra | E1: grid k = 2 to 6, r = 0 to 0.9; max deviation 0.0022, 1.49 standard errors; E2 unequal effects; exact identity. | SUPPORTED (model). |
| 3 | The factor does not depend on how big each cause's effect is, only on correlation and number of causes (equal correlation). | model + algebra | E2: three effect sets, six cells, all match the formula. | SUPPORTED. |
| 4 | With unequal correlations, the factor is 1'Ca / 1'a. | model + algebra | E2 last row 1.915 vs 1.914. | SUPPORTED; say "weighted by who moves with whom", not the matrix form, on screen. |
| 5 | At correlation 0 stacking is exactly right. | model + algebra | r = 0 ratio 0.9996 to 1.0001. | SUPPORTED. |
| 6 | The same holds when causes are present/absent, with the correlation measured between the 0/1 variables. | model | E3: ratio 1.389 at 0.195, 1.818 at 0.409, 2.427 at 0.713, within 0.0002 of formula. | SUPPORTED. **Do not** quote the latent correlation (0.3, 0.6, 0.9) as the correlation of the causes; quote the measured 0/1 correlation. |
| 7 | In a simulated pricing rule, stacked haircuts reject good deals the true effects accept. | model | E4: 97.1% to 97.2% (r = 0), 71.8% (0.19), 42.4% (0.41), 40.0% (0.71) vs joint 97.1% to 97.2% throughout. | SUPPORTED (model). Say "deals worth 10% more than their price" and "simulated". The 97% ceiling is outcome noise. |
| 8 | The joint fit recovers the total correction without bias at every correlation tested. | model | E5: mean total 0.300 for r = 0, 0.5, 0.9, n = 30 to 3,000. | SUPPORTED (model). |
| 9 | As correlation rises, one cause's estimated share wobbles more from sample to sample, while the total's estimate wobbles less. | model + algebra | E5 at n = 30: one cause 0.0095, 0.0122, 0.0270; total 0.0172, 0.0117, 0.0098 for r = 0, 0.5, 0.9. Matches theory (largest gap 13%, one cause, n = 30, r = 0.9). | SUPPORTED. Note the total's sd at r = 0 is *larger* than one cause's (a sum of three); the claim is about the trend with r. |
| 10 | At high correlation the stacked single-cause total is far from the truth, and a bigger sample does not fix it. | model | E5 r = 0.9: stacked total 0.84 (true 0.30) at every n from 30 to 3,000 while its sd falls from 0.032 to 0.003. | SUPPORTED. **Do not** say the stacked total is steadier than the joint one: at n = 30 its sd (0.0321) is wider than the joint total's (0.0098). The true point: more data makes the wrong answer more certain. |
| 11 | Correlation inflates the variance of one cause's estimate by 1 / (1 - r^2) when two causes share correlation r (variance inflation factor, VIF = 1 / (1 - R^2)). | textbook + algebra | UCSD multicollinearity note citing Wooldridge ch. 3 appendix; MathWorld VIF; algebra k = 2. | SUPPORTED (secondary sources; see section 3). |
| 12 | The omitted-variable-bias formula (**now named in the long film, B05**, with an on-screen source line): the slope with a cause omitted equals the true effect plus (omitted effect) x (slope of the omitted cause on the included one). | textbook | Course notes following Wooldridge; Wooldridge ch. 3 sec. 3-4 (Wikipedia cites pp. 89 to 93). | SUPPORTED. **Section verified 2026-12-24** against the Stata Press contents listing of the 8th edition: 3-3b "Omitted Variable Bias: The Simple Case". Page numbers not verified and not used. |
| 13 | With reasons that pull against each other (negative correlation), stacked haircuts add up to too little: at correlation minus 0.40, 0.06 against a true 0.30. | model + algebra | E6: ratio 0.200 / 0.501 / 0.800 / 0.100 at minus 0.40 / 0.25 / 0.10 / 0.45 (largest deviation 0.0006). | SUPPORTED (model). Continuous reasons only. |

**Correction to MEASUREMENTS.md (found while writing this file):** its E5 paragraph said the stacked single-cause total "has the *smaller* spread" (0.032 at n = 30, r = 0.9). The joint total's spread there is 0.0098, so that sentence was wrong; the numbers in the table were right. Corrected in MEASUREMENTS.md; claim 10 states the corrected version.

## 3. Sources (textbook claims)
- Omitted-variable bias, simple case: Jeffrey M. Wooldridge, *Introductory Econometrics: A Modern Approach*, 8th edition (Cengage, 2025), chapter 3, section 3-3b "Omitted Variable Bias: The Simple Case". **Section number and title verified 2026-12-24** from the publisher-linked contents list at https://www.stata.com/bookstore/introductory-econometrics/ (contents list only; the book's text itself was not read). Numbering is for the 8th edition; other editions may differ. Seen via secondary course notes that follow it: Michigan State (Econ 420 notes), Miami University (Jing Li, ch. 3 to 4 slides), Reed College (Parker, Notes4).  Wikipedia's article on omitted-variable bias cites pp. 89 to 93 (edition not confirmed).
- Variance inflation factor: the 8th edition's chapter 3 has section 3-4a "The Components of the OLS Variances: Multicollinearity" (heading verified from the same contents list; the list does not show whether the term "variance inflation factor" is used in the text, so **[VERIFY]** before citing the book for VIF). Not cited on screen or in the narration. Secondary sources: MathWorld "Variance Inflation Factor"; Wikipedia "Variance inflation factor". **[VERIFY] the book's own statement** (the search could not confirm wording or page).
- Greene, *Econometric Analysis*: named as an alternative in ANGLE.md; **not read; do not cite until checked.**
- The library film (`claude-for-finance/nbb-behavioral-debiaser`) is the starting point only, not a source, and none of its numbers, title or frame appears.

## 4. Not claimed (the narration may not say these)
- That any real forecaster, firm, bank or deal measures haircuts one cause at a time, or that real causes are correlated by any amount.
- Anything about real M&A, a real company, a real price or real synergy rates.
- That joint fits are always possible in practice: the film's B act is about our model, with enough past cases and measured exposures.
- That the 1 + (k-1) r factor holds for non-linear effects, interactions between causes, or non-Gaussian errors: **not tested** (say "in this model" or "for effects that add").
- Any advice about buying, selling or valuing anything.

## 5. Open items before Gate P
1. ~~Correct the E5 sentence in MEASUREMENTS.md (claim 10).~~ Done.
2. ~~Verify the Wooldridge section for omitted-variable bias.~~ Done 2026-12-24 (8th ed., 3-3b; contents list only). VIF wording in the book still [VERIFY], not cited.
3. Decide whether to test interactions or non-Gaussian errors (a 5-minute addition to `measure.py`) so claim "effects that add" can be narrowed or lifted.
4. Re-run the origin/main uniqueness sweep before staging.

Reviewed by Tanmay: **not yet.**

## 6. Wording decisions from the PROOF review (2026-12-24)
- **"Reasons travel together" / "teams that are overconfident also plan too tightly"** appear only as "in my made-up cases" (an assumption of the model, not a claim about real teams): long B03, Short S04.
- **Correlation, defined for viewers:** "zero is not at all, one is always together" (long B03, Short S04). Not "how often"; for present/absent reasons it is the correlation between the 0/1 variables (E3 note).
- **"A tenth":** each reason's effect is 0.10 on the log scale of the estimate, about 10.5 percent; the deal margin is ten percent (a log gain of 0.095). Both are called "about a tenth" or "ten percent" and drawn in different colours.
- **"Right on average"** replaces "unbiased" (E5 joint fit: mean total 0.300 at every correlation).
- **Source line on screen (long B05):** "Omitted-variable bias: Wooldridge, Introductory Econometrics, ch. 3 [section to verify]". Section only; no page numbers until the book is read.
- **B07 pause-and-guess (added 2026-12-24, Tanmay "Fix both"):** "Pause and guess: as I add past cases, does the stacked total move toward the truth? ... It does not, and I did not expect that." The answer is claim 10 (E5: stacked total 0.84 against 0.30 at 30 and at 3,000 cases, correlation 0.9, continuous reasons); the question makes no new factual claim. On screen the guess panel is shown only while the question and the 2.4 s pause play.
- **Final title:** "Counted Twice" (confirmed 2026-12-24); the Short's last card and last line name it.
