# PEDAGOGY — why-more-data-doesnt-always-mean-a-better-model

**Prepared by:** Claude (agent) · **Date:** 2026-12-05
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with three extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (the real fitted
   picture) → WHY (noise) → THE HONEST TEST → CLI→CODE→OUTPUT (30, 100, 300 patients) → THE CATCH → WHY, AND THE FIX →
   SUMMARY → NEXT STEPS → OUTRO. That's 15 beats; the skill allows more beats "if the story needs them". The extra
   beats carry the mechanism (noise, the honest test) and the fix.
2. **REVISION LAW.** **CHECK: satisfied.** B07→B08→B09 (more data, over 50 splits) revises B02→B03→B04, and B10–B11
   show what the change did and didn't fix. It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/models.py` lines 14–30, B08 = `py/more_data.py` lines 11–24,
   verbatim, ≤ 35-character lines. Every demo number is in `py/*.out`; all three scripts re-run byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B05, B06, B09, B10, B11, B12 are Manim; B04 draws the
   real fitted curves and the real patients. The rest are Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with eight flags.** 18 claims traced in `FACTCHECK.md` to 5 sources and
   three real runs on real, bundled data. Quotes are verbatim, with ISLR page numbers. One wording tightened while
   checking: "just memorizes more" became "mostly memorizes more", because the tree did improve, by about 2 points
   (Flag H).
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is shown, not just named:
   - real outcomes mix a pattern with noise, shown with three real patients (same BMI; scores 277, 67, 109);
   - a model flexible enough to fit every training patient learns the noise as a rule (the real staircase);
   - so it scores near-perfectly on what it learned from and badly on new patients (10.7 vs 70.5; 0.0 vs 71.4);
   - the honest test is data it never saw;
   - more data pulls a model that must find the pattern toward the truth (the line: 55.1 → 44.6) but barely moves one
     that can memorise everything (65.8 → 63.4, still worse than the line with 30);
   - the fix is to limit flexibility (3 levels: 50.2).
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "Overfitting" is said once, after it has been shown (B05). "Noise" is defined by the example. "Average miss" is
     used for the error. "Tree" is defined in B03 ("sorts patients with yes-or-no questions").
   - Never spoken: "training set", "test set", "mean absolute error", "decision tree", "regression", "variance",
     "bias", "regularization", "generalize", "capacity", "parameters", "median", "cross-validation". "Middle value" is
     said for median.
8. **HANDOFF LAW.** **CHECK: satisfied.** B13 reads the prompt aloud and says what to look for: "Watch for the gap."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is about…".
   "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size outro, 9:16
   endcard.
10. **Your decisions.** **CHECK: satisfied.** The diabetes data; the title kept, with "about two points better" and the
    real numbers (B10); every "more data" claim uses the 50-split medians, and the single split appears only in B01
    and the picture (B04, B05).
11. **Length.** 438 words. At the last reel's pace, about 170s. If measured audio passes ~172s, I tighten wording (not
    beats) and re-measure before rendering.
12. **No paid services.** **CHECK: satisfied.** Kokoro and scikit-learn are free and local; the data is bundled.

## For you to decide before signing

Flags A–F were approved with the plan. Two are new, from writing the script (my suggestion in each):

- [x] **Flag G, B03.** "Until each patient has their own answer" is exact with all ten measurements (training miss
      0.0). With BMI alone, patients who share a BMI land together, which is the B05 example. **Suggest** no change.
- [x] **Flag H, B12.** The scikit-learn guide says more data usually helps a model with a big gap. Here it helped the
      memorising tree by about 2 points against about 10 for the line, so the line says "mostly memorizes more", not
      "just". **Suggest** no change.

## For you to check before signing

- [x] Read the 15 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still
      shallow or jargon-y?
- [x] B00 is the intro you want: "Hi, I am Supriya and this video is about why a model can ace the data it learned
      from, fail on new data, and why more data doesn't always fix it."
- [x] Pronunciation: "BMI" (should be read as letters) and the long numbers ("two hundred seventy-seven"). I'll flag
      anything that sounds wrong once audio exists.
- [x] The handoff prompt (B13) is one you'd want viewers to paste.

Reviewer notes (2026-12-05, Supriya, given in the session chat and recorded here by Claude):
- Flag G: agreed, no change needed.
- Flag H: agreed, no change needed — "mostly memorizes more" is accurate.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-05
