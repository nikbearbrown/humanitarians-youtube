# PEDAGOGY — the-99-percent-accuracy-trap

**Prepared by:** Claude (agent) · **Date:** 2026-12-05
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with three extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (the do-nothing
   model) → WHY ACCURACY HIDES IT → WHAT TO MEASURE → CLI→CODE→OUTPUT (a real model, four cutoffs) → THE TWIST → THE
   TRADE-OFF → SUMMARY → NEXT STEPS → OUTRO. That's 15 beats; the skill allows more beats "if the story needs them".
   The extra beats carry the mechanism (why accuracy hides misses, what to measure) and the honest result (the
   trade-off).
2. **REVISION LAW.** **CHECK: satisfied.** B07→B08→B09 (a real model with a movable cutoff) revises B02→B03→B04, and
   B10–B11 show what the change revealed. It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/baseline.py` lines 9–14, B08 = `py/model.py` lines 17–30,
   verbatim, ≤ 35-character lines. Every demo number is in `py/*.out`; all three scripts re-run byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B05, B06, B09, B10, B11, B12 are Manim. The rest are
   Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with eight flags.** 21 claims traced in `FACTCHECK.md` to 5 sources and
   three real runs on a real, checksummed public dataset. Quotes are verbatim. One correction made while building:
   the do-nothing model's precision is "undefined", not 0% (Flag D).
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is stated, not just named:
   - accuracy counts every answer equally, so when 99.8% of cases are one kind, those dominate the score;
   - a model can therefore score 99.83% while catching 0 of 148 frauds (shown, not asserted);
   - recall and precision ask the two questions accuracy can't: how many real cases were caught, how many alarms
     were real;
   - a real model's cutoff moves caught fraud from 70 to 124 while accuracy barely moves;
   - the setting that catches the most scores lower accuracy than catching none;
   - catching more costs more false alarms, and the right balance depends on the cost of each mistake.
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "Accuracy", "recall" and "precision" are each defined in plain words when first said (B05, B06).
   - Never spoken: "confusion matrix" (on screen once, as a label on the four boxes), "threshold" (said as "cutoff"),
     "logistic regression" (on screen in the code and a chip), "classifier", "imbalanced", "class", "positive /
     negative", "false negative", "baseline", "probability distribution". "False alarm" is used in its everyday sense.
8. **HANDOFF LAW.** **CHECK: satisfied.** B13 reads the prompt aloud and says what to look for: "Look for the box
   accuracy hides."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is about…".
   "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size outro, 9:16
   endcard.
10. **Your decisions.** **CHECK: satisfied.** The ULB/Worldline data; counts only (the scripts no longer compute any
    money); cutoffs 0.9, 0.5, 0.1, 0.01.
11. **Length.** 410 words. At the last reel's pace, about 156s. If measured audio passes ~172s, I tighten wording (not
    beats) and re-measure before rendering.
12. **No paid services.** **CHECK: satisfied.** Kokoro and scikit-learn are free and local; the dataset is a free
    public download from OpenML.

## For you to decide before signing

Flags A–F were approved with the plan. Two are new, from writing the script (my suggestion in each):

- [x] **Flag G, B11.** "Blocking an honest customer" is our plain example of what a false alarm can cost; the dataset
      doesn't record what happened to flagged transactions. The sources support the general point (costs decide the
      cutoff). **Suggest** no change; it's framed as an example.
- [x] **Flag H.** Following your decision 2, I removed the amount calculation from the scripts entirely, so no money
      appears on screen or in `py/*.out`. **Suggest** no change.

## For you to check before signing

- [x] Read the 15 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still
      shallow or jargon-y?
- [x] B00 is the intro you want: "Hi, I am Supriya and this video is about why a model can be 99% accurate and still
      catch nothing, and what to measure instead."
- [x] Pronunciation: the long numbers ("ninety-nine point eight three", "a hundred forty-eight"). I'll flag anything
      that sounds wrong once audio exists.
- [x] The handoff prompt (B13) is one you'd want viewers to paste.

Reviewer notes (2026-12-05, Supriya, given in the session chat and recorded here by Claude):
- Flag G: agreed, no change needed.
- Flag H: agreed, no change needed.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-05
