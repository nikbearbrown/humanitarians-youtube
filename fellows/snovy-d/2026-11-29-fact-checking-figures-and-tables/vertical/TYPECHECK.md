# TYPECHECK.md — GATE T

Reel: `snovy-d-fact-checking-figures-and-tables-vertical`  |  Checked: 2026-11-30T09:46  |  Overall: PASS  |  Beats checked: 13  |  FAILs: 0

Spec: `skills/make/kerning/reference/type-spec.md` §8.  Floor: 1.9% frame-height.  Contrast: 4.5:1 WCAG.  Kern threshold: 3.5× expected advance.  Wordy budget: 2 elements.

> **§8.10 REDUNDANCY (advisory — does not block cut):**
> Narration should DISCUSS on-screen text, not recite it.
> Exception: LITERAL beats (viewer types/copies/runs the text) are exempt.

> - §8.10 [F08] narration recites the card (0.82) — discuss it, don't read it
> - §8.10 [F09] narration recites the card (0.80) — discuss it, don't read it

| beat | lane | polarity | worst finding | status | fix |
|------|------|----------|---------------|--------|-----|
| F00 | ? | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| F01 | ? | — | no video | SKIP | — |
| F02 | ? | — | no video | SKIP | — |
| F03 | ? | — | no video | SKIP | — |
| F04 | ? | — | no video | SKIP | — |
| F05 | ? | — | no video | SKIP | — |
| F06 | ? | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| F07 | ? | — | no video | SKIP | — |
| F08 | ? | light | min-size §8.1: hand-drawn pattern (ClaudeVerdictArtifact916) — §8.1 hachure/crossbar fragm… | PASS | — |
| F09 | ? | light | min-size §8.1: hand-drawn pattern (ClaudeVerdictArtifact916) — §8.1 hachure/crossbar fragm… | PASS | — |
| F10 | ? | light | min-size §8.1: hand-drawn pattern (ClaudeComposerAsk916) — §8.1 hachure/crossbar fragments… | PASS | — |
| F11 | ? | light | no-wordy-card §8.5: no prose payload found | PASS | — |
| F12 | ? | — | no video | SKIP | — |

---

## Failures requiring action before cut

*None — GATE T PASS.*
---

## Check summary

| Check | Beats checked | FAILs |
|-------|---------------|-------|
| no-wordy-card §8.5 | 2 | 0 |
| min-size §8.1 | 6 | 0 |
| overflow §8.2 | 6 | 0 |
| contrast §8.3 | 6 | 0 |
| contrast-local §8.3b | 6 | 0 |
| bbox-overlap §8.6b | 6 | 0 |
| card-clip §8.13 | 6 | 0 |
| kerning §8.4 | 0 | 0 |
| redundancy §8.10 (advisory) | 4 | 2 (advisory — no exit effect) |

---

*GATE T: any FAIL blocks `./art run` and `./art final`. Fix the flagged beats and re-run `scripts/type_check.py` until green.*
