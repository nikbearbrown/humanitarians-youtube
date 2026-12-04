# PEDAGOGY — what-is-rag-eli5

**Prepared by:** Claude (agent) · **Date:** 2026-12-03
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An
agent never signs its own gate: everything below is my checklist, and the verdict stays `PENDING`
until you sign it.

## Required-elements checklist

1. **12-beat spine** (INTRO → PROBLEM → CLI→CODE→OUTPUT → CLI→CODE→OUTPUT → PROOF → SUMMARY →
   NEXT STEPS → OUTRO). **CHECK: satisfied** in `NARRATION-SCRIPT.md`.
2. **REVISION LAW.** **CHECK: satisfied.** B05→B06→B07 (skip the little words) revises
   B02→B03→B04 (raw word count picks the bus page). It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/rag_v1.py` (+ `RULE` from `py/rag.py`),
   B06 = `py/rag_v2.py`, B08 animates `py/swap.py`. All run, and they give the same output on every
   run (temperature 0, fixed seed). Every result spoken or shown is in `py/*.out`. Every line is ≤35
   characters.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B07, B08, B09 are Manim. The rest are
   Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with five flags.** 18 claims traced in `FACTCHECK.md`. No
   outside sources are needed: the reel makes no claims about real products, people or statistics.
   The pages are made up on purpose and labeled "TOY EXAMPLE".
6. **ELI5 register.** **CHECK: satisfied.** None of these appear in the narration: "retrieval",
   "embedding", "vector", "LLM", "context", "hallucination", "token", "prompt". "Retrieval-Augmented
   Generation" appears only on screen in B09, each word glossed (find · add · answer). Metaphors:
   friend answering from memory (B01) → librarian who looks it up (B02) → shelf of pages (B03) →
   open-book test (B09).
7. **HANDOFF LAW.** **CHECK: satisfied.** B10 reads the prompt aloud and says what to do next: "ask
   it something your notes don't cover."
8. **Branding (PM).** **CHECK: satisfied on paper.** B00 narration starts with exactly "Hi, I am
   Supriya and this video is about…". No "in for X". "Supriya" appears on every beat: composer
   `folderLabel`, code `handle` chip, Manim corner handle, full-size outro, 9:16 endcard.
9. **Length.** 397 words, about 155s estimated, under the ~175s ceiling, so the 9:16 is
   full-length. If measured audio exceeds ~170s, I stop and tighten before rendering.
10. **No paid services.** **CHECK: satisfied.** Kokoro and the local ollama model are free.

## For you to decide before signing

Flags from `FACTCHECK.md`:

- [x] **Flag A, B01.** The narration paraphrases the model's reply; the full reply is shown verbatim.
      I suggest no change.
- [x] **Flag B, B05.** "Show up in almost everything we write" is general English. I suggest no change.
- [x] **Flag C, B09.** "find/add/answer" and "match smarter than counting words" are child-level
      simplifications. I suggest no change.
- [x] **Flag D.** `"model": "llama3.2"` is visible in the real code. I suggest keeping it.
- [x] **Flag E.** The pages are fictional, with a "TOY EXAMPLE" chip. I suggest no change.

## For you to check before signing

- [x] Read the 12 blocks in `NARRATION-SCRIPT.md` aloud-ish: is it simple enough for a six-year-old,
      and is the B00 phrase exactly what the PM wants?
- [x] "RAG" is said as the word "rag", like a cloth (your choice, 2026-12-03). The narration text
      writes lowercase "rag", which Kokoro reads /ɹæɡ/; on screen it stays "RAG". I'll confirm by
      listening once audio exists and flag it to you if it sounds wrong.
- [x] The handoff prompt (B10) is one you'd actually want viewers to paste.

Reviewer notes (2026-12-03): all flags A–E: no change. Sign-off given by Supriya in the session chat
("GATE P signed, all flags no change — proceed") and recorded here by Claude.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-03
