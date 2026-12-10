# PEDAGOGY — why-ai-confidently-lies

**Prepared by:** Claude (agent) · **Date:** 2026-12-05
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with three extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (the odds) →
   HOW IT WRITES → THE FORK → CLI→CODE→OUTPUT (ten draws) → WHY IT SHOWS → WHY IT GUESSES → SUMMARY → NEXT
   STEPS → OUTRO. That's 15 beats; the skill allows more beats "if the story needs them". The extra beats carry
   the mechanism (how it writes, the fork) and the cause (why it guesses).
2. **REVISION LAW.** **CHECK: satisfied.** B07→B08→B09 ("if it's guessing, a second guess should differ") revises
   B02→B03→B04, and B10 says what the change revealed. It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/probs.py` (`score()`), B08 = `py/draws.py` (main loop),
   verbatim, ≤ 35-character lines. Every demo number is in `py/*.out`; all four scripts re-run byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B05, B06, B09, B10, B11, B12 are Manim. The rest
   are Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with eight flags.** 24 claims traced in `FACTCHECK.md` to 12 sources
   and four real runs. Every ID the model gave was looked up in the registry that issues it. Paper quotes are
   verbatim. While writing, I caught and fixed two of my own overstatements: "the DOI's chunks: 44–78%" (only
   six of them are; B04 now says "six of") and "not would have meant admitting doubt" (Flag G; B06 reworded).
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is stated, not just named:
   - a model writes by ranking every possible next chunk and picking one, over and over;
   - nothing in that loop looks a fact up or checks it;
   - it learns what an answer looks like (a DOI's shape, a real prefix), which is why inventions sound right;
   - the odds inside do differ (91% vs 4.4%), but they never reach the words;
   - asking again exposes guessing, because guesses scatter (6/10 vs 0/9);
   - training and testing reward a guess over "I don't know".
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "Tokens" is named once and defined as chunks (B03); "D-O-I" is defined as "a paper's permanent ID" (B01);
     "hallucination" is defined by the demo before it's named (B05).
   - Never spoken: "probability distribution", "logits", "softmax", "temperature", "sampling", "calibration",
     "next-token prediction", "RLHF", "autoregressive", "seed". "Temperature" and "seeds" appear only as an
     on-screen chip (B08), with the plain words spoken ("randomness on", "ten different random starts").
8. **HANDOFF LAW.** **CHECK: satisfied.** B13 reads the prompt aloud and says what to do with the result:
   "Count how many exist."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is
   about…". "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner,
   full-size outro, 9:16 endcard.
10. **Precision (your decisions 1 and 2).** **CHECK: satisfied.** B10 carries your approved line word for word.
    B05 carries "It isn't lying on purpose; it has no step that checks." The title stays "Why AI Confidently Lies".
11. **Length.** 445 words after the audio trim (first measure 172.10s → 169.06s; four wording trims, no beats). Under the ceiling; the 9:16
    will be about 173.6s with the endcard.
12. **No paid services.** **CHECK: satisfied.** Kokoro, ollama and llama-cpp-python are free and local. The
    registry lookups (doi.org, arXiv, Crossref) are free public APIs.

## For you to decide before signing

Flags A–F were approved with the plan. Two are new, from writing the script (my suggestion in each):

- [x] **Flag G, B06.** "not" usually begins a hedge, but it doesn't guarantee one. Draw 9 said "not publicly
      available" and then invented a DOI anyway. **Suggest** the line as written: "voicing doubt was nearly as
      likely as going ahead". No stronger claim.
- [x] **Flag H, B05.** "Nothing looks it up; nothing checks it" is true of the writing process and of this demo
      (no tools, no search). Chat products can add search around a model; B12's "hand it the source" covers
      that. **Suggest** no change.

## For you to check before signing

- [x] Read the 15 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still
      shallow or jargon-y?
- [x] B00 is the intro you want: "Hi, I am Supriya and this video is about why AI states false things with total
      confidence, even things that never existed."
- [x] Pronunciation: "archive" for arXiv, and "D-O-I". I'll flag anything that sounds wrong once audio exists.
- [x] The handoff prompt (B13) is one you'd want viewers to paste.

Reviewer notes (2026-12-05, Supriya, given in the session chat and recorded here by Claude):
- Flag G: agreed, keep the careful wording as written.
- Flag H: agreed, no change needed.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-05
