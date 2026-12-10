# FACTCHECK — data-leakage

Status: **GATE F OPEN — pending author sign-off (2026-09-23).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) and,
for the empirical rows, against primary literature cited inline. Read the verdict
key before trusting a row.

**The mechanism in this reel is correct throughout.** The definition (B01), the
worked example (B02), the three hiding places (B03), and the guard rule (BVDT)
are all textbook-accurate and match the canonical formulation in
[Kaufman, Rosset, Perlich & Stitelman, "Leakage in Data Mining: Formulation,
Detection, and Avoidance", ACM TKDD 6(4), 2012](https://dl.acm.org/doi/10.1145/2382577.2382579).
Rows 5–14 all verify.

**One line overclaims.** B00's "Almost always, one silent bug: data leakage"
asserts leakage as the dominant cause of train/production gaps. It is *a* leading
cause and a well-documented one, but it is not the only one, and no source
supports "almost always." That is row 4, and it is the one content row worth the
author's time.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked against the beat sheet, or against a cited primary source. Claim holds as stated. |
| ⚠️ NEEDS ATTENTION | Materially imprecise, overclaimed, or contradicted by published measurement. Author should decide before ship. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | meta | Title, slug, series, voice (`am_onyx`), engine (`kokoro`), palette (`claude`), aspect 16:9 internally consistent | ✅ VERIFIED | beat_sheet.json metadata |
| 2 | meta | 8/8 beats REMOTION, 0 slates, 0 stills, no paid or API-sourced assets | ✅ VERIFIED | `./art todo` ledger — all eight beats route to registered compositions |
| 3 | meta | `metadata.date` is 2026-09-25; this build ran 2026-09-23 | 📝 NOTE | Future-dated by 2 days at build time — the same convention drift flagged in `temperature-trap` row 3. Harmless, but the series should pick one convention. |
| 4 | B00 | "Almost always, one silent bug: data leakage" | ⚠️ NEEDS ATTENTION | **Overclaimed as stated.** Leakage is a leading and under-recognised cause — [Kapoor & Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4(9), 2023](https://doi.org/10.1016/j.patter.2023.100804) found leakage affecting 294 papers across 17 fields, so the reel is right that it is pervasive and right to lead with it. But a 99%-to-collapse gap is also routinely produced by distribution shift, an unrepresentative or too-small test set, label noise, and plain overfitting to a reused validation set. "Almost always" is rhetoric the sources do not carry. Suggested fix: "the first thing to suspect" — which is exactly what BVDT already says, so the reel mildly contradicts itself. Scoping B00 to match BVDT costs nothing. **Author decision 2026-09-23: ship as-is** — kept as a cold-open hook, with BVDT carrying the hedge. Narration unchanged. |
| 5 | B01 | Leakage = information the model should not have during training sneaks in anyway | ✅ VERIFIED | Matches the canonical definition in Kaufman et al. 2012 — leakage is the introduction of information about the target that should not legitimately be available. |
| 6 | B01 | "usually a peek at the answers, or at the future" | ✅ VERIFIED | Correct taxonomy. Kaufman et al. split leakage into leaking features (the answers) and illegitimate temporal ordering in training examples (the future). |
| 7 | B01 | Test score looks amazing because the peek is still present at test time; production removes it | ✅ VERIFIED | Correct, and this is the load-bearing insight of the reel: the test set is contaminated through the same channel as training, so the evaluation cannot detect the problem. |
| 8 | B02 | Disease prediction with a `treatment_prescribed` column — model learns treatment implies disease | ✅ VERIFIED | Textbook target-leakage example; the canonical teaching case uses the same construction (an after-the-fact medication feature for pneumonia). Causally correct: prescription is downstream of diagnosis. |
| 9 | B02 | "you only know the treatment AFTER diagnosis; at prediction time that column is empty" | ✅ VERIFIED | Correct statement of the temporal-availability test, which is the operative definition of target leakage. |
| 10 | B02 | "Ninety-nine percent accuracy!" | 📝 NOTE | Illustrative, not measured — the beat opens "A classic example" and the narration frames the figure as the example's outcome. Fine as rhetoric; no on-screen figure claims to be empirical. |
| 11 | B03 | Hiding place 1 — a feature known only after the outcome | ✅ VERIFIED | Target leakage; same basis as rows 8–9. |
| 12 | B03 | Hiding place 2 — scaling/encoding on the FULL dataset before the split | ✅ VERIFIED | Correct, and correctly stated in the weak form ("training 'saw' the test set's statistics"). Fitting a scaler, encoder, or imputer on train+test leaks the test distribution into the transform and inflates the test estimate. This is precisely what `sklearn.pipeline.Pipeline` inside cross-validation exists to prevent. |
| 13 | B03 | Hiding place 3 — a random split of a time series lets the model train on the future to predict the past | ✅ VERIFIED | Correct. Time-ordered, autocorrelated observations require a forward-chaining split (e.g. `TimeSeriesSplit`); a random i.i.d. split is invalid. |
| 14 | B03, BVDT | The one rule: "training must NEVER touch anything the model won't have at prediction time" | ✅ VERIFIED | The correct single-sentence generalisation, and it subsumes all three hiding places. Well put. |
| 15 | B04 | "No error, no warning — just a suspiciously great score"; surfaces only in production | ✅ VERIFIED | Correct. Leakage is silent by construction: it raises the very metric the reviewer is looking at, so there is no failing signal to catch it. |
| 16 | B04 | "Good numbers sail through review unquestioned" | 📝 NOTE | Holds as a description of practice, and Kapoor & Narayanan (row 4) is evidence it survives *peer* review too. Stated as a general claim about human behaviour rather than a measured finding — acceptable for the register. |
| 17 | BVDT | "Split first — then scale, encode, and engineer only on training data" | ✅ VERIFIED | Correct and actionable. The standard implementation is a `Pipeline` fitted inside each CV fold, which enforces this automatically. |
| 18 | BVDT | "For every feature ask: would I really have this at predict time?" | ✅ VERIFIED | Correct restatement of the availability test from row 9; consistent with B02 and B03. |
| 19 | BVDT | Heading: "When a model looks too good to be true, suspect leakage first — not last" | ✅ VERIFIED | Well-scoped, and verbatim-faithful to the beat's own narration. Note this is the correctly hedged version of B00's "almost always" (row 4) — the reel contains its own fix. **Reworded 2026-09-23** from "If it looks too good, suspect leakage first" (and BVDT grew from 4 to 6 artifact lines) to clear a Gate V underfill MAJOR; see `QC-VERIFY.md` note 6. The hedge was preserved deliberately. Added lines are drawn from this beat's narration and B03; no narration or mp3 was regenerated. |
| 20 | BHTF | Exercise: take your most powerful feature, ask whether it is available at prediction time | ✅ VERIFIED | Sound, genuinely runnable, and aimed at the highest-yield check. Feature importance is a good leakage detector in practice — a leaking feature usually dominates the model. |
| 21 | BOUT | Outro renders `@NikBearBrown`, not the `@HumanitariansAI` the beat sheet asks for | ✅ RESOLVED | **Wrong channel handle — ship-blocking.** `ClaudeTitleOutro.tsx:19` hardcodes `const HANDLE = '@NikBearBrown'` per `OUTRO-LOCK.md`; the beat sheet's `handle` and `subline` props are absent from the zod schema and are silently dropped. All four shipped siblings (`bias-in-the-data`, `embeddings-lie`, `rag-silent-failure`, `temperature-trap`) render `@HumanitariansAI` **with** a subline, from an earlier version of this component. Rendering as-is breaks series consistency and misattributes the channel. **Resolved 2026-09-23 (author-approved):** the pre-lock layout was added as a separate composition `HaiTitleOutro` and BOUT repointed at it; `ClaudeTitleOutro` and `OUTRO-LOCK.md` untouched. The shipped master renders `@HumanitariansAI` + subline. See `QC-VERIFY.md` note 2. |
| 22 | BOUT | Beat sheet omits the `slug` prop | 📝 NOTE | `ClaudeTitleOutro` seeds its mascot and polarity from `slug`, falling back to a hash of the title (legacy path). Harmless but non-canonical; the four siblings omit it too. |
| 23 | all | No external statistic appears on screen | 📝 NOTE | Consistent with the rest of the series. Row 4 is the one claim that would benefit from an on-screen citation if the author keeps "almost always." |

## Summary

- **23 rows: 17 ✅ VERIFIED · 1 ✅ RESOLVED · 1 ⚠️ NEEDS ATTENTION · 4 📝 NOTE**
  (was 2 ⚠️; row 21 resolved at build time — see below)
- The mechanism (rows 5–14) is correct in every particular, including the weak
  form of the preprocessing-leakage claim and the temporal-split rule.
- **Row 4** is about scope, not correctness: leakage is pervasive and rightly led
  with, but "almost always" overstates it. BVDT's "suspect leakage first" is the
  right hedge and is already in the reel — B00 should match it.
- **Row 21 was a ship-blocker and is now RESOLVED**: the outro rendered the wrong
  channel handle regardless of the beat sheet. Fixed by adding a separate
  `HaiTitleOutro` composition; the shipped master reads `@HumanitariansAI`.
- **Row 4 was reviewed and shipped as-is** by author decision.
- **BVDT's heading and line count changed after fact-checking** to clear a Gate V
  underfill MAJOR. Added copy is drawn from the reel's own narration and B03; no
  narration or mp3 was regenerated. See `QC-VERIFY.md` note 6.

## Provenance of this file

Written 2026-09-23 by Claude in the same session that compiled the cut, because
the reel had no paperwork set and GATE F blocks both `run` and `final` without
one. Rows 4, 5, 6 and 12 carry live links or named primary sources checked this
session. Row 21 was verified by reading `ClaudeTitleOutro.tsx` directly and by
extracting outro frames from two already-shipped sibling reels. The author has
**not** signed off.
