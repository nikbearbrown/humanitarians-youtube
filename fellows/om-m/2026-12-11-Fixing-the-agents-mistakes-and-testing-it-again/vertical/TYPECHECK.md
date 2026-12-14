# TYPECHECK.md — GATE T

Reel: `fixing-the-agents-mistakes-and-testing-it-again-916`  |  Checked: 2026-12-11T13:54  |  Overall: PASS  |  Beats checked: 12  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

> **§8.10 REDUNDANCY (advisory — does not block cut):**
> Narration should DISCUSS on-screen text, not recite it.
> Exception: LITERAL beats (viewer types/copies/runs the text) are exempt.

> - §8.10 [B06] narration recites the card (0.83) — discuss it, don't read it

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| B00 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B01 | BODY | light | no-wordy-card §8.5: pull-quote (12 words ≤ 12) | PASS | — |
| B02 | BODY | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| B03 | BODY | light | no-wordy-card §8.5: pull-quote (3 words ≤ 12) | PASS | — |
| B04 | BODY | light | no-wordy-card §8.5: pull-quote (11 words ≤ 12) | PASS | — |
| B05 | BODY | light | no-wordy-card §8.5: pull-quote (11 words ≤ 12) | PASS | — |
| B06 | BODY | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| B07 | BODY | light | no-wordy-card §8.5: pull-quote (9 words ≤ 12) | PASS | — |
| B08 | BODY | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| B09 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeVerdictArtifact916) — §8.1 hachure/crossbar fragm… | PASS | — |
| B10 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B11 | BOOKEND | light | min-size §8.1: min text-run height 54px >= floor 41px | PASS | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 8 | 0 |
| min-size §8.1 | 12 | 0 |
| overflow §8.2 | 12 | 0 |
| contrast §8.3 | 12 | 0 |
| contrast-local §8.3b | 12 | 0 |
| bbox-overlap §8.6b | 12 | 0 |
| card-clip §8.13 | 12 | 0 |
| kerning §8.4 | 0 | 0 |
| redundancy §8.10 (advisory) | 2 | 1 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
