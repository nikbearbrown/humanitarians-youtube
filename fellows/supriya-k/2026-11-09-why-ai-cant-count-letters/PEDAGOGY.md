# PEDAGOGY — why-ai-cant-count-letters

**Prepared by:** Claude (agent) · **Date:** 2026-12-05
**Skill:** `cli-explainer` (`skills/make/cli-explainer/SKILL.md`)

This is **GATE P**. `generate_audio_kokoro.py` checks it before any narration is generated. An agent
never signs its own gate: everything below is my checklist, and the verdict stayed `PENDING` until you
signed it.

## Required-elements checklist

1. **Spine.** **CHECK: satisfied, with three extra beats.** INTRO → PROBLEM → CLI→CODE→OUTPUT (the real
   tokens) → WHY CHUNKS → HOW IT SPELLS → CLI→CODE→OUTPUT (38 words, three ways) → THE TWIST → WHAT HELPED →
   SUMMARY → NEXT STEPS → OUTRO. That's 15 beats; the skill allows more beats "if the story needs them".
   The extra beats carry the mechanism (why chunks exist, how it can spell) and the honest result (the
   twist, and what helped but didn't fully fix it).
2. **REVISION LAW.** **CHECK: satisfied.** B07→B08→B09 ("if it can't see letters, hand it letters")
   revises B02→B03→B04, and B10–B11 show what the change really did. It stays in the full-length 9:16.
3. **ACTUAL-CODE LAW.** **CHECK: satisfied.** B03 = `py/tokens.py`, B08 = `py/count38.py`, verbatim,
   ≤35-character lines. Every demo number is in `py/*.out`; all five scripts re-run byte-identical.
4. **Output beats are motion.** **CHECK: planned.** B01, B04, B05, B06, B09, B10, B11, B12 are Manim. The
   rest are Remotion. No stills.
5. **NO FABRICATION.** **CHECK: satisfied, with nine flags.** 26 claims traced in `FACTCHECK.md` to 10
   sources and five real runs. The tokenizer is read from the model's own file and cross-checked against
   ollama's own token count. Paper quotes are verbatim from the abstracts.
6. **Depth (your brief).** **CHECK: satisfied, on paper.** The mechanism is stated, not just named:
   - text is cut into chunks, and each chunk becomes a number;
   - the model receives only the numbers;
   - the chunk list comes from merging common pieces, and the same word is cut differently by context;
   - spelling is learned indirectly, which is why it can spell but can't look;
   - handing it letters didn't fix counting (5/38);
   - writing each letter out helps, because a model reads back what it writes (31/38), but not fully.
7. **No unexplained jargon.** **CHECK: satisfied.**
   - "Tokenizer" and "token" are the one new term, and B03 defines them before they're used.
   - Never spoken: "byte pair encoding", "vocabulary", "embedding", "chain of thought", "autoregressive",
     "prompt", "parameter", "inference", "BPE". The first and fourth appear only as source labels on
     screen.
   - "Python" is said once, as "a program… Python says three".
8. **HANDOFF LAW.** **CHECK: satisfied.** B13 reads the prompt aloud and says what to watch for: "Watch where
   the chunks fall when it slips."
9. **Branding (PM).** **CHECK: satisfied on paper.** B00 starts exactly "Hi, I am Supriya and this video
   is about…". "Supriya" appears on every beat: composer `folderLabel`, code `handle` chip, Manim corner,
   full-size outro, 9:16 endcard.
10. **Precision (your decision 3).** **CHECK: satisfied.** The title stays "Why AI Can't Count Letters". The
    narration says "often miscounts", gives 14/38 and 31/38, and says "Still, seven of thirty-eight were
    wrong."
11. **Length.** 433 words. The last reel was 460 words at a first measure of 178.1s, so this should be
    about 168s. If measured audio passes ~172s, I tighten wording (not beats) and re-measure before
    rendering.
12. **No paid services.** **CHECK: satisfied.** Kokoro, ollama, transformers and gguf are all free and
    local.

## For you to decide before signing

Flags from `FACTCHECK.md` (my suggestion in each):

- [x] **Flag A, B09.** I chose the 38 words myself, all with repeated letters (the hard case). **Suggest**
      an on-screen line "38 common words with repeated letters (hard case)". No narration change.
- [x] **Flag B, B09.** Plain and spaced ask for "just the number"; the free-form question also fails on
      strawberry. No change.
- [x] **Flag C.** Scoring rule (first number; last line's total for letter-by-letter) stated in the code.
      No change.
- [x] **Flag D.** One small (3B) model; the numbers are "this model, these runs", and the general claims
      rest on multi-model studies. No change.
- [x] **Flag E, B05.** The merge animation illustrates the method, not this tokenizer's actual merge order.
      **Suggest** labeling it "illustration" on screen.
- [x] **Flag F, B06.** "Studies find" summarizes Kaushal & Mahowald, who tested other models (GPT-J,
      BERT…), not llama3.2. No change.
- [x] **Flag G, B10.** "recognize letters but can't count them" is Fu et al.'s finding, quoted verbatim on
      screen. No change.
- [x] **Flag H, B11.** My letter-by-letter prompt shares Wei et al.'s idea (write steps out first), not
      their exact method. The chip says so. No change.
- [x] **Flag K, license.** Llama 3.2 Community License; outputs shown in a non-monetized educational reel,
      as in the last two reels. No change.

## For you to check before signing

- [x] Read the 15 blocks in `NARRATION-SCRIPT.md`: is the mechanism clear and correct, and is anything
      still shallow or jargon-y?
- [x] B00 is the approved intro, word for word.
- [x] Pronunciation: "llama three point two" and "S-T-R, A-W, berry". I'll flag anything that sounds wrong
      once audio exists.
- [x] The handoff prompt (B13) is one you'd want viewers to paste.

Reviewer notes (2026-12-05, Supriya, given in the session chat and recorded here by Claude):
- Flag A: yes, add the on-screen disclosure "38 common words with repeated letters (hard case)".
- Flag E: yes, label the merge animation "illustration" on screen.
- Flags B, C, D, F, G, H, K: approved with the suggested no-change.

## VERDICT: PASS

Signed: Supriya Kushwaha (human, author)
Date: 2026-12-05
