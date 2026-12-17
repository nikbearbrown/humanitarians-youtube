# PEDAGOGY: what-makes-an-ai-agent-different-from-a-chatbot

**Prepared by:** Claude (agent) · **Date:** 2026-12-13
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent never signs its
own gate: everything below is my checklist, and the verdict stays `PENDING` until you sign it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with one extra beat.** INTRO → PROBLEM → CLI→CODE→OUTPUT (the chatbot) →
   CLI→CODE→OUTPUT (the same model in a loop) → THE LOOP → THE LIMIT → SUMMARY → NEXT STEPS → OUTRO: 13 beats. THE
   LOOP carries the mechanism (who does what, and the published definition). THE LIMIT is the honest-failure beat,
   which the skill's spine allows "if the story needs them".
2. **REVISION LAW.** **CHECK: satisfied.** B05→B06→B07 (wrap the same model in a loop with a calculator) revises
   B02→B03→B04 (ask it directly): same model, same question, same settings, same `ask()` function. It stays in the
   full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/llm.py` lines 12–19 + `py/chatbot.py` lines 5–9; B06 =
   `py/agent.py` lines 40–55; verbatim, ≤ 35-character lines, 13 and 16 lines. The code was reformatted to short lines
   *before* the final runs, and every output was re-run and matched byte-for-byte, so the code on screen is exactly
   the code that produced the numbers.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B07, B08, B09, B10 are Manim; the rest are Remotion.
   No stills. B07 animates the real `agent.out` trace line by line.
5. **NO FABRICATION.** **CHECK: satisfied, with flags A–G in FACTCHECK.** 26 claims traced to 4 sources and real
   runs. **Two corrections were made while fact-checking, and both change things you saw in the plan:**
   - **Two-step tally: 3/10 → 2/10.** My first scorer counted an answer as right if "726.26" appeared anywhere. One
     run used 726.26 as the savings and answered $336.27. With strict scoring (final figure only, every transcript
     read by eye in `py/rel_q2.log`) the agent is right **2 in 10**. B09 now says "twice in ten" (flag F).
   - **"Ten different wrong answers" → "ten wrong answers, scattered around the truth".** `scatter.out` has seven
     distinct values. B04 is fixed.
   The headline contrast is unchanged under strict scoring: chatbot **0/10**, agent **10/10**, with the tool called
   10/10.
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is shown, not just named:
   - a chatbot is one request, one reply, from training alone (the whole program is on screen);
   - it knows the *method* yet writes the wrong digits, and different wrong digits on different runs: it is writing
     text, not calculating;
   - an agent is the *same* model plus a loop: the model asks for a tool, our code runs it, the real result goes back
     into the conversation, and the model decides again, with a stopping rule;
   - who does what: the model only ever writes a request (the most common misconception, that the AI "uses" the
     calculator itself, is addressed head-on);
   - grounded in the research that named the loop (ReAct, 2022) and one widely used definition (Anthropic);
   - and its limits, with real failures: a tool error sent it back to guessing; with a correct result in hand it
     still redid the sums wrongly in most runs. The loop gives it a way to check; it doesn't make it use it.
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "model" is defined in B03 ("the program that writes replies"); "tool" by example (a calculator); "loop" by what
     it does (B05, B06); "request" for a tool call; "three-billion-parameter" gets an on-screen chip ("parameters = the
     numbers a model learned in training").
   - Never spoken: "LLM", "API", "function calling", "tool_calls", "token", "prompt", "inference", "ReAct",
     "framework", "orchestration". These appear only in code and on-screen source chips.
8. **HANDOFF LAW.** **CHECK: satisfied.** B11 reads the prompt aloud and says what to watch for: "does it read the
   file, or guess?"
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is about…".
   "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size outro, 9:16
   endcard.
10. **Your decisions.** **CHECK: satisfied.** All five plan decisions applied: savings question + calculator; the
    dollar-sign story as one line in B09; the limit scoped to "this small three-billion-parameter model" (with the
    tally corrected to 2 in 10); the intro as approved; S2 as "one widely used definition", with ReAct for the loop.
11. **Length.** 470 spoken words (first draft 510; tightened in wording, with no beat or fact removed). At the last
    reel's measured pace, about 172s. If the measured audio passes ~172s, I'll tighten wording (not beats) and
    re-measure before rendering. First cut, if needed: B08's "Notice who does what."
12. **No paid services.** **CHECK: satisfied.** Ollama, llama3.2, Python's standard library and Kokoro are all free
    and local. No keys.

## For you to decide before signing

- [x] **Corrected two-step figure, B09 "twice in ten".** You approved "3 of 10"; strict re-scoring shows 2 of 10
      (FACTCHECK flag F; every transcript is in `py/rel_q2.log`). **Suggest:** accept 2 of 10.
- [x] **Flag A, B01 "Agent is on every product page."** Plain hyperbole, not a counted claim. **Suggest:** no change;
      or soften to "on product pages everywhere".
- [x] **Flag B, B04 "It isn't calculating. It's writing digits that look right."** This describes behaviour (right
      method, wrong and varying digits), not a claimed internal mechanism. **Suggest:** no change.
- [x] **B09 money wording.** "a bike for three hundred eighty-nine ninety-nine" drops the word "dollars" to save
      time; the figure is on screen. **Suggest:** no change; or add "dollars" (+1 word).

## For you to check before signing

- [x] Read the 13 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still shallow
      or jargon-y?
- [x] B00 is the intro you want: "Hi, I am Supriya and this video is about what actually makes an AI agent different
      from a chatbot."
- [x] Pronunciation (checked with Kokoro's phonemizer, not yet by ear): "Supriya" /sˈʌpɹɪjə/ (as in prior reels);
      "Llama" /lˈɑːmə/; "twenty twenty-two" as a year; money amounts written out in words; "Claude" /klˈɔːd/. I'll
      flag anything that sounds wrong once audio exists.
- [x] The handoff prompt (B11) is one you'd want viewers to paste.

Reviewer notes (2026-12-13, Supriya, given in the session chat and recorded here by Claude):
1. Accept the corrected "twice in ten."
2. Keep "agent is on every product page" as deliberate exaggeration.
3. Keep "it isn't calculating, it's writing digits that look right" as behavioral description, not mechanism claim.
4. Keep "three hundred eighty-nine ninety-nine" without "dollars."

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-13
