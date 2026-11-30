# TYPECHECK.md — GATE T

Reel: `why-a-like-count-looks-different-vertical`  |  Checked: 2026-11-29T19:29  |  Overall: PASS  |  Beats checked: 12  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

> **§8.10 REDUNDANCY (advisory — does not block cut):**
> Narration should DISCUSS on-screen text, not recite it.
> Exception: LITERAL beats (viewer types/copies/runs the text) are exempt.

> - §8.10 [BVDT] narration recites the card (1.00) — discuss it, don't read it

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| B01 | ? | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B02 | ? | light | min-size §8.1: min text-run height 123px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B03 | ? | light | min-size §8.1: min text-run height 184px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B04 | ? | light | min-size §8.1: min text-run height 73px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B05 | ? | light | min-size §8.1: min text-run height 723px >= floor 72px | PASS | — |
| B06 | ? | light | min-size §8.1: min text-run height 136px >= floor 72px (individual-char fallback at 4×) | PASS | — |
| B07 | ? | light | min-size §8.1: min text-run height 125px >= floor 72px | PASS | — |
| B08 | ? | light | min-size §8.1: min text-run height 147px >= floor 72px | PASS | — |
| B09 | ? | light | min-size §8.1: min text-run height 114px >= floor 72px | PASS | — |
| BVDT | ? | light | min-size §8.1: hand-drawn pattern (ClaudeVerdictArtifact916) — §8.1 hachure/crossbar fragm… | PASS | — |
| BHTF | ? | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| BOUT | ? | light | no-wordy-card §8.5: no prose payload found | PASS | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 1 | 0 |
| min-size §8.1 | 12 | 0 |
| overflow §8.2 | 12 | 0 |
| contrast §8.3 | 12 | 0 |
| contrast-local §8.3b | 12 | 0 |
| bbox-overlap §8.6b | 12 | 0 |
| card-clip §8.13 | 12 | 0 |
| kerning §8.4 | 7 | 0 |
| redundancy §8.10 (advisory) | 1 | 1 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
