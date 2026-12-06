# PEDAGOGY — why-rag-came-into-picture

**Prepared by:** Claude (agent) · **Date:** 2026-12-04
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **12-beat spine** (INTRO → PROBLEM → CLI→CODE→OUTPUT → CLI→CODE→OUTPUT → PROOF → SUMMARY → NEXT STEPS
   → OUTRO). **CHECK: satisfied** in `NARRATION-SCRIPT.md`.
2. **REVISION LAW.** **CHECK: satisfied.** B05→B06→B07 (hand it a page, plus the rule) revises
   B02→B03→B04 (memory only, out of date). It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/memory_only.py` + the memory branch of
   `py/rag.py`; B06 = `py/rag.py` (`PAGE_2024`, `RULE`, notes branch) + `py/with_page.py`; B08 animates
   `py/swap.py`. All run, and they give the same output every run (temperature 0, fixed seed). Every
   model answer spoken or shown is in `py/*.out`. Every on-screen code line is ≤35 characters.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B07, B08, B09 are Manim. The rest are
   Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with eight flags.** 21 claims traced in `FACTCHECK.md` to the
   original RAG paper (Lewis et al. 2020, quoted verbatim), the Llama 3.2 model card, gob.mx, and dated
   coverage. Page-wording sensitivity is disclosed in full there (six wordings, with and without the
   rule), and not in the narration, per your decision.
6. **No overclaiming.** **CHECK: satisfied.** The demo shows stale confidence, not a hallucination.
   "May make things up" is cited from the paper only (Flag F). B08 keeps the paper's result labeled
   separately from our run (Flag D).
7. **Plain-language register.** **CHECK: satisfied.** None of these appear in the narration:
   "retrieval", "parametric", "embedding", "vector", "LLM", "context", "token", "prompt",
   "hallucination", "training data". Metaphor: a friend who read millions of pages, then stopped reading
   one day.
8. **HANDOFF LAW.** **CHECK: satisfied.** B10 reads the prompt aloud and says what to look for: "If
   they're different, you've just seen why rag exists."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 narration starts with exactly "Hi, I am Supriya
   and this video is about…". No "in for X". "Supriya" appears on every beat: composer `folderLabel`,
   code `handle` chip, Manim corner handle, full-size outro, 9:16 endcard.
10. **Length.** 423 words, about 141–165s estimated, under the ~175s ceiling, so the 9:16 is
    full-length. If measured audio exceeds ~170s, I stop and tighten before rendering.
11. **No paid services.** **CHECK: satisfied.** Kokoro and the local ollama model are free.

## For you to decide before signing

Flags from `FACTCHECK.md` (my suggestion in each):

- [x] **Flag A, B04.** Spoken "since 2018" shortens the real reply's "since December 1, 2018"; the full
      reply is shown verbatim. No change.
- [x] **Flag B.** "Invented" / "named" means the RAG approach and name from the 2020 paper, not the first
      use of retrieval. The narration never says "first". No change.
- [x] **Flag C, B01.** "Millions of pages" understates "up to 9 trillion tokens", to avoid a jargon
      unit. No change.
- [x] **Flag D, B08.** The paper's test is the same idea but a different system; labeled separately on
      screen. No change.
- [x] **Flag E.** `"model": "llama3.2"` is visible in the real code. Keep it.
- [x] **Flag F.** Hallucination is cited from the paper only; the demo isn't claimed to show it.
      No change (agreed 2026-12-04).
- [x] **Flag G.** The Oct 1, 2024 date rests on consistent coverage plus gob.mx; the Congress record
      wasn't readable by fetch. No change unless you'd like to open it.
- [x] **Flag H.** Two real Mexican presidents named, as a date question only. No change.

## For you to check before signing

- [x] Read the 12 blocks in `NARRATION-SCRIPT.md`: plain enough for a non-technical viewer, and is the
      B00 phrase exactly what the PM wants?
- [x] The page-wording table in `FACTCHECK.md`: are you comfortable that it's disclosed there and not
      spoken?
- [x] "rag" said as the word, like last reel. "López Obrador" gets English stress; I'll flag it if it
      sounds wrong once audio exists.
- [x] The handoff prompt (B10) is one you'd actually want viewers to paste.

Reviewer notes (2026-12-04): all flags A–H: no change. Sign-off given by Supriya in the session chat
("GATE P signed, all flags no change — proceed") and recorded here by Claude.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-04
