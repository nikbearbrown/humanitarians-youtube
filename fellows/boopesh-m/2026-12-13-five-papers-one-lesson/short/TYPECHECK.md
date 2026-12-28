# TYPECHECK.md — GATE T

Reel: `five-papers-one-lesson-short-master`  |  Checked: 2026-12-13T02:27  |  Overall: PASS  |  Beats checked: 5  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| B00 | bookend | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B10 | manim | light | min-size §8.1: min text-run height 72px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B20 | manim | dark | min-size §8.1: min text-run height 95px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B30 | manim | light | min-size §8.1: min text-run height 84px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B90 | manim | light | min-size §8.1: min text-run height 75px >= floor 72px (individual-char fallback at 4×) | PASS | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 0 | 0 |
| min-size §8.1 | 5 | 0 |
| overflow §8.2 | 5 | 0 |
| contrast §8.3 | 5 | 0 |
| contrast-local §8.3b | 5 | 0 |
| bbox-overlap §8.6b | 5 | 0 |
| card-clip §8.13 | 5 | 0 |
| kerning §8.4 | 4 | 0 |
| redundancy §8.10 (advisory) | 0 | 0 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
