# PEDAGOGY — what-a-vector-database-actually-does-differently

**Prepared by:** Claude (agent) · **Date:** 2026-12-06
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent never signs its
own gate: everything below is my checklist, and the verdict stays `PENDING` until you sign it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with four extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (SQL) → EMBEDDING →
   CLI→CODE→OUTPUT (vector search) → CLOSENESS → THE LIMIT → SCALE → RAG → SUMMARY → NEXT STEPS → OUTRO. That's 16
   beats; the skill allows more "if the story needs them". The extras carry the mechanism (what an embedding is, what
   the score means), its limit, and how it scales.
2. **REVISION LAW.** **CHECK: satisfied.** B06→B07→B08 (store embeddings, rank by closeness) revises B02→B03→B04
   (search by words) on the same table, same question, same file. It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `sql/q1_hamster.sql` + `sql/q2_question.sql` lines 1–8; B07 =
   `py/vector_search.py` lines 13–19 and 27–32; verbatim, ≤ 35-character lines. Every demo number is in `py/*.out` or
   `sql/*.out`; everything re-runs byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B05, B08, B09, B10, B11, B12, B13 are Manim; the rest
   are Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with six flags (A–F in FACTCHECK).** 24 claims traced to 9 sources and
   seven real runs. Two things were added while writing, to *show* rather than assert:
   - `peek.py` now computes the score by hand (multiply and add: **0.486**, equal to SQLite's) and a note against
     itself (**1.000**). B09 uses only these.
   - B10's "top few, with their scores" is checked against the installed library's own `semantic_search` docstring
     (`top_k`).
   The sentence-transformers quotes (flag E in the plan) were re-read verbatim from the docs' GitHub source.
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is shown, not just named:
   - a regular database keeps rows where a condition is literally true, so it matches letters (`%pet%` → "pets":
     the wrong note);
   - a vector database stores, per row, a list of 384 numbers made by a model trained so that texts that go together
     get similar numbers (real numbers on screen);
   - it ranks every row by closeness, and finds the right note with **zero** shared words (0.486, against −0.014 for
     the bus note);
   - closeness is a concrete sum, computed on screen;
   - it always returns something, even when nothing is relevant (field trip → school play, 0.286), so results come
     ranked with scores;
   - at scale an index trades a little accuracy for speed;
   - this is the "find the page" step of RAG (the ELI5 reel's failure, fixed: 0.697).
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "SQL" is defined on first use ("the language of regular databases"); "WHERE" is shown in code and explained in
     the same sentence; "embedding" is defined once (B05) and reused; "index" is explained by what it does ("checks
     only a nearby neighborhood").
   - Never spoken: "vector space", "dimension", "cosine", "semantic", "nearest neighbor", "ANN", "HNSW", "query",
     "transformer", "recall", "lexical", "normalized". (They appear only in on-screen source chips and code.)
8. **HANDOFF LAW.** **CHECK: satisfied.** B14 reads the prompt aloud and says what to look for: "ask something they
   don't answer, and watch the scores."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video is about…".
   "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size outro, 9:16
   endcard.
10. **Your decisions.** **CHECK: satisfied.** All six plan decisions applied as suggested (data, stack, "exact
    letters", no invented diagram, B10–B12 kept, intro).
11. **Length.** 458 spoken words. At the last reel's measured pace, about 167s. If measured audio passes ~172s, I
    tighten wording (not beats) and re-measure before rendering. First cut, if needed: B12's middle sentence.
12. **No paid services.** **CHECK: satisfied.** Kokoro, the embedding model, sqlite-vec and SQLite are free and local;
    the model was already cached; no keys.

## For you to decide before signing

Flags A–F of the plan were approved with it. Two are new, from writing the script (my suggestion in each):

- [x] **Flag G, B09 "unrelated notes here land near zero".** True of these notes (0.008, −0.014, 0.048). It is
      not a rule I've tested beyond these nine notes, and "near" is loose: the lunch note, also unrelated, scored
      0.096. The word "here" scopes it. **Suggest** no change.
- [x] **Flag H, B13 "perfect for names, dates and prices".** A framing, not a sourced claim: exact matching is the
      right tool when you know the exact value. **Suggest** no change; or soften to "right for names, dates and
      prices".

## For you to check before signing

- [x] Read the 16 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything still
      shallow or jargon-y?
- [x] B00 is the intro you want: "Hi, I am Supriya and this video is about what a vector database actually does
      differently from a regular database."
- [x] Pronunciation (checked by Kokoro's phonemizer, not yet by ear): "SQL" → letters S-Q-L; "P, E, T" → three
      letters; "rag" → /ɹæɡ/; "WHERE" → the word. I'll flag anything that sounds wrong once audio exists.
- [x] The handoff prompt (B14) is one you'd want viewers to paste.

Reviewer notes (2026-12-06, Supriya, given in the session chat and recorded here by Claude):
- Flag G: agreed, leave as is.
- Flag H: soften to "right for names, dates and prices" instead of "perfect for." Applied to B13 in NARRATION-SCRIPT.md.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-06
