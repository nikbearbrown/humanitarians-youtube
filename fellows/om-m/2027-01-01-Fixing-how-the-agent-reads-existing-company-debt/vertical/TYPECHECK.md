# TYPECHECK.md — GATE T

Reel: `fixing-how-the-agent-reads-existing-company-debt-916`  |  Checked: 2027-01-02T02:02  |  Overall: PASS  |  Beats checked: 10  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| B00 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B01 | BODY | light | no-wordy-card §8.5: pull-quote (6 words ≤ 12) | PASS | — |
| B02 | BODY | light | no-wordy-card §8.5: 2 element(s), 20 words — within budget. Detail: 2 chips (20 words) | PASS | — |
| B03 | BODY | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| B04 | BODY | light | no-wordy-card §8.5: pull-quote (11 words ≤ 12) | PASS | — |
| B05 | BODY | light | no-wordy-card §8.5: pull-quote (8 words ≤ 12) | PASS | — |
| B06 | BODY | light | no-wordy-card §8.5: pull-quote (9 words ≤ 12) | PASS | — |
| B07 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeVerdictArtifact916) — §8.1 hachure/crossbar fragm… | PASS | — |
| B08 | BOOKEND | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| B09 | BOOKEND | dark | min-size §8.1: min text-run height 54px >= floor 41px | PASS | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 6 | 0 |
| min-size §8.1 | 10 | 0 |
| overflow §8.2 | 10 | 0 |
| contrast §8.3 | 10 | 0 |
| contrast-local §8.3b | 10 | 0 |
| bbox-overlap §8.6b | 10 | 0 |
| card-clip §8.13 | 10 | 0 |
| kerning §8.4 | 0 | 0 |
| redundancy §8.10 (advisory) | 2 | 0 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
