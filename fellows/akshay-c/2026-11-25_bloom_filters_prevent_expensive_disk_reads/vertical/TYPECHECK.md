# TYPECHECK.md — GATE T

Reel: `how-bloom-filters-prevent-expensive-disk-reads-vertical`  |  Checked: 2026-11-25T22:23  |  Overall: PASS  |  Beats checked: 9  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| B00 | ? | dark | min-size §8.1: min text-run height 54px >= floor 41px | PASS | — |
| B01 | ? | dark | min-size §8.1: min text-run height 44px >= floor 41px | PASS | — |
| B02 | ? | dark | min-size §8.1: diegetic-palette pattern (B02_MultiHashFunctionMapping) — geometric ink mar… | PASS | — |
| B03 | ? | dark | min-size §8.1: min text-run height 44px >= floor 41px | PASS | — |
| B04 | ? | dark | min-size §8.1: min text-run height 45px >= floor 41px | PASS | — |
| B05 | ? | dark | min-size §8.1: diegetic-palette pattern (B05_FalsePositiveTradeoff) — geometric ink marker… | PASS | — |
| B06 | ? | dark | min-size §8.1: diegetic-palette pattern (B06_OptimalSizingRatio) — geometric ink markers a… | PASS | — |
| B07 | ? | dark | min-size §8.1: min text-run height 44px >= floor 41px | PASS | — |
| B08 | ? | dark | min-size §8.1: min text-run height 56px >= floor 41px | PASS | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 0 | 0 |
| min-size §8.1 | 9 | 0 |
| overflow §8.2 | 9 | 0 |
| contrast §8.3 | 9 | 0 |
| contrast-local §8.3b | 9 | 0 |
| bbox-overlap §8.6b | 9 | 0 |
| card-clip §8.13 | 9 | 0 |
| kerning §8.4 | 8 | 0 |
| redundancy §8.10 (advisory) | 0 | 0 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
