# PEDAGOGY — from-rules-to-rag

**Prepared by:** Claude (agent) · **Date:** 2026-12-05
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with three extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (rules) →
   CLI→CODE→OUTPUT (counting) → three era beats (word vectors, attention, scale) → SUMMARY (RAG + the
   chain) → NEXT STEPS → OUTRO. That's 14 beats; the skill allows more beats "if the story needs them",
   and six eras need them. The era beats have no code card of their own (time budget); their numbers come
   from real runs (`vectors.py`, `attention.py`) or are quoted from papers.
2. **REVISION LAW.** **CHECK: satisfied.** B05→B06→B07 (stop writing rules, count real text) revises
   B02→B03→B04 (one hand-written rule breaks). It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/eliza_rule.py`, B06 = `py/bigram.py`, verbatim,
   ≤35-character lines. Every demo number is in `py/*.out`; all four scripts re-run byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B07, B08, B09, B10, B11 are Manim. The rest
   are Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with nine flags.** 25 claims traced in `FACTCHECK.md` to 12
   sources: every paper read at its source (Brown 1990 from its scanned pages), quoted verbatim. Nothing
   approximated. The BERT counter-example and the layer choice are disclosed there.
6. **Depth (your brief).** **CHECK: satisfied, on paper.** Each era states its *mechanism*, not just its
   name: find-cut-paste (rules); count what follows, pick the biggest count (n-grams); a learned list of
   numbers per word, trained to predict its neighbours (word2vec); score every other word's relevance and
   rebuild as a weighted mix, all at once (attention); same next-word task, 175B parameters, a predictable
   error curve, tasks learned from examples in the prompt (scale); look pages up at question time (RAG).
   Each era also states its specific failure, which motivates the next.
7. **No unexplained jargon.** **CHECK: satisfied.** Narration never uses: "token", "parameter",
   "embedding", "vector space", "recurrent", "query/key/value", "gradient", "fine-tuning", "prompt",
   "corpus", "probability distribution". The model names are said once each and explained by what they
   do ("word to vec", "the Transformer", "bert", "GPT-3").
8. **HANDOFF LAW.** **CHECK: satisfied.** B12 reads the prompt aloud and says what to watch for:
   "Watch where counting breaks."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video
   is about…". "Supriya" on every beat: composer `folderLabel`, code `handle` chip, Manim corner, full-size
   outro, 9:16 endcard.
10. **Length.** 460 words, about 169s at the last reel's pace: right at the edge. Per your option (a), if
    measured audio passes ~170s, I tighten wording (not eras) and re-measure before rendering.
11. **No paid services.** **CHECK: satisfied.** Kokoro, NLTK, GloVe, BERT and ollama are all free and local.

## For you to decide before signing

Flags from `FACTCHECK.md` (my suggestion in each):

- [x] **Flag A, B04.** One ELIZA rule, rebuilt from the paper, labeled as such. No change.
- [x] **Flag B, B06.** IBM 1990 used trigrams; we use the simplest n-gram. "Built on" holds. No change.
- [x] **Flag C, B08.** The vectors are GloVe (2014), named on screen; narration says "real vectors". No change.
- [x] **Flag D, B09.** Attention dates to 2014; the Transformer made it attention-*only*. **Suggest adding**
      an on-screen line "attention: 2014 · attention-only: 2017". No narration change.
- [x] **Flag E, B09.** "'it' draws most from 'animal'" could be heard as understanding; the "too wide"
      counter-example says otherwise. **Suggest** an on-screen disclosure "average of 12 layers · not
      proof it understands". No narration change.
- [x] **Flag F, B01.** "What should the machine say next?" covers ELIZA too. No change.
- [x] **Flag G, B07.** "Fresh text" = the held-out last 10%; pairs include punctuation. No change.
- [x] **Flag H, data license.** The Treebank sample is "non-commercial use only". Fine for an educational
      reel showing counts only; **your call** if the channel is monetized (swap to a public-domain book).
- [x] **Flag K, B02.** "1966" is the publication date. No change.

## For you to check before signing

- [x] Read the 14 blocks in `NARRATION-SCRIPT.md`: is every era's *mechanism* clear and correct, not just
      its name? Anything still shallow?
- [x] B00 is the approved intro, word for word.
- [x] Pronunciation spellings in the narration: "rag", "bert", "word to vec", "Eliza". I'll flag anything
      that sounds wrong once audio exists.
- [x] The handoff prompt (B12) is one you'd want viewers to paste.

Reviewer notes (2026-12-05, Supriya, given in the session chat and recorded here by Claude):
- Flag D: yes, add the on-screen line "attention: 2014 · attention-only: 2017".
- Flag E: yes, add the on-screen disclosure "average of 12 layers · not proof it understands".
- Flag H: no change; educational, non-monetized reel, so the non-commercial license is fine.
- Flags A, B, C, F, G, K: approved with the suggested no-change.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-05
