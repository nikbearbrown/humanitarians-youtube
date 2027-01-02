# PEDAGOGY: why-two-ai-chats-never-give-the-same-answer-twice

**Prepared by:** Claude (agent) · **Date:** 2027-01-01
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent never signs its
own gate: everything below is my checklist, and the verdict stays `PENDING` until you sign it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with two extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (default settings) →
   CLI→CODE→OUTPUT (the check: the odds) → TEMPERATURE → CLI→CODE→OUTPUT (the revision: temperature 0) → WHICH
   QUESTIONS WOBBLE → SUMMARY → NEXT STEPS → OUTRO: 16 beats. TEMPERATURE carries the mechanism; WHICH QUESTIONS
   WOBBLE answers your question 4 (factual vs judgment) and carries the approved hosted-chatbot caveat.
2. **REVISION LAW.** **CHECK: satisfied.** B09→B10→B11 (temperature 0) revises B02→B03→B04 (defaults): same model,
   same question, and a one-line code change (`diff runs.py runs_t0.py` = line 5). The B05→B07 cycle is the "check"
   between them. All three cycles stay in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/runs.py` lines 5–17; B06 = `py/peek.py` lines 6–16; B10 =
   `py/runs_t0.py` lines 5–14. Verbatim, ≤ 39-character lines. The scripts were reformatted to short lines
   **before** the final recorded runs, so the code on screen is exactly the code that produced every number.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B07, B08, B11, B12, B13 are Manim; the rest are
   Remotion. No stills. B07 builds the real odds word by word; B08 sweeps a dial through the real computed values.
5. **NO FABRICATION.** **CHECK: satisfied, with flags A–K in FACTCHECK.** 29 claims traced to 5 sources and real runs.
   **Three numbers differ from the plan you approved.** They come from the final recorded runs (the plan quoted
   planning-stage runs), and none changes the story:
   - Ocean split: plan 4 "is" / 6 comma → **final 7 "is" / 3 comma**.
   - Ocean fork odds: 48.7 / 45.8 → **48.9 / 45.6** (still "forty-nine / forty-six" aloud). Hot-dog odds: 82.4 / 17.6
     → **82.6 / 17.4** (still "eighty-three / seventeen"). Flag B explains the tiny jitter.
   - Hot-dog tally: plan 93/7 in 100 → **265 No / 35 Yes in 300**. I raised it to 300 runs because single batches of
     100 swung between 7 and 20 Yes. 35/300 = 11.7%, against 12.5% predicted by the temperature formula.
   A bonus from the final receipts: one of the ten recorded default hot-dog runs (run 5) actually answered **"Yes."**.
   B12 shows it on screen.
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is shown, not just named:
   - a model doesn't look up a finished answer; at every word it produces a list of options with odds (shown: the real
     odds, word by word);
   - the app picks one at random, **weighted** by the odds: a near coin-flip at word 3 (49 / 46) explains *exactly*
     the two families of sentences in the real runs (7 / 3);
   - temperature reshapes those odds: down, the favorite takes over; zero, it always wins; up, they flatten (the real
     hot-dog odds, reshaped with the textbook formula and labelled as computed);
   - the revision proves it: one line, temperature 0, and the same text down to the last character;
   - and where it matters: a confident fact (Canberra 100%) doesn't move even with the dice rolling; a judgment (82 /
     18) flips its actual conclusion about one time in eight;
   - plus the honest caveat that hosted chatbots can vary even at zero, for a different, server-side reason (S4).
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "model" is defined in B02 ("the program that writes replies"); "odds" and "picked at random, weighted by the
     odds" are plain; "temperature" is defined by what it does (B08); "word pieces" gets one clause and a chip.
   - "Mathematical shorthand" stands in for log-probabilities (B06), with a chip "log-odds → percent".
   - Never spoken: "token", "logprob", "logit", "softmax", "sampling", "distribution", "greedy", "deterministic",
     "LLM", "API", "seed", "top-k", "top-p", "batch". These appear only in code and on-screen source chips.
8. **HANDOFF LAW.** **CHECK: satisfied.** B14 reads the prompt aloud and says why it's worth running: the close calls
   are where to double-check the model.
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is about…".
   "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size outro, 9:16
   endcard.
10. **Your decisions.** **CHECK: satisfied.** All five plan decisions applied: ocean / Canberra / hot dog; three
    cycles; B08 bars computed from the real odds and labelled so; the hosted-chatbot caveat in B12; the intro as
    approved.
11. **Length.** 473 spoken words (first draft 559; tightened in wording only, no beat or fact removed). At the last
    reel's measured pace (2.76 words/s), about 171s. If the measured audio passes ~172s, I'll tighten wording (not
    beats) and re-measure before rendering. First cuts, if needed: B06's second sentence; "dice and all" in B12.
12. **No paid services.** **CHECK: satisfied.** Ollama, llama3.2, Python's standard library and Kokoro are all free
    and local. No keys.

## For you to decide before signing

- [x] **The three numbers that changed since the plan** (item 5): 7/3 ocean split, 82.6/17.4 and 48.9/45.6 odds, and
      35 Yes in 300. **Suggest:** accept the final receipts.
- [x] **Flag I, B12–B13 "the dice only matter where the model is unsure" / "different answers show where it was
      unsure".** True for the local run. For hosted chatbots, the caveat line right before the summary covers the
      server-side cause. **Suggest:** keep.
- [x] **B06 "mathematical shorthand"** for log-probabilities, with a "log-odds → percent" chip on screen.
      **Suggest:** keep (the alternative, "logarithms", is a jargon word for this audience).
- [x] **B12 caveat wording: "because of how their servers juggle many requests".** A plain stand-in for S4's "batch
      invariance" (a request's numbers depend on what else the server is processing). **Suggest:** keep.

## For you to check before signing

- [x] Read the 16 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still shallow
      or jargon-y?
- [x] B00 is the intro you approved: "Hi, I am Supriya and this video is about why asking an AI the same question twice
      gets you two different answers."
- [x] Pronunciation (checked with Kokoro's phonemizer, not yet by ear): "Supriya" /sˈʌpɹɪjə/ (as in prior reels);
      "Llama" /lˈɑːmə/; "Canberra" /kˈænbɚɹə/; "zero point eight"; "forty-six"; "Claude" /klˈɔːd/. I'll flag anything
      that sounds wrong once audio exists.
- [x] The handoff prompt (B14) is one you'd want viewers to paste.

Reviewer notes (2027-01-01, Supriya, given in the session chat and recorded here by Claude):
1. Accept the final numbers as shown.
2. Agreed — "the dice only matter where the model is unsure," caveat placement before the summary.
3. Agreed — "a mathematical shorthand" with the on-screen chip.
4. Agreed — "because of how their servers juggle many requests."

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2027-01-01
