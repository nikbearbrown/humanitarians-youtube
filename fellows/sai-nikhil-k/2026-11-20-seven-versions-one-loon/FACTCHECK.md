# FACTCHECK — Seven Versions, One Loon

Every figure, where it appears, how it was checked. Re-measured 2026-12-01.

| Claim | On screen / spoken | How verified | Result |
|---|---|---|---|
| Seven versions, Sep 15 → Nov 24 (ten weeks) | B00, B01, B10 | CHANGELOG.md dates; tags; 0.1.0 = package.json 0.1.0 at `152e81d`. Sep 15 → Nov 24 = 70 days = 10 weeks | ✓ |
| 0.1.0 ran a Python server inside the app | B02 | CHANGELOG 0.1.0 ("frozen Python backend"); its backend/ run here (FastAPI 0.115.6) | ✓ |
| 89% on the loon photo | B02, B03, B08, B09 | same_loon.out: 0.890463 (0.1.0), 0.890645 (0.2.0, 0.6.0); the app rounds to 89% | ✓ |
| 0.2.0: Rust, no server, Windows + Linux, Settings (dark theme), Help | B03 | CHANGELOG 0.2.0; captured screens v020/settings, help, result-dark | ✓ |
| Swara Joshi: Windows changes and the loon count | B03 | `git log`: f7a9928, 663feeb (Swara-Joshi), both in v0.2.0 | ✓ (Sai to confirm wording) |
| 87.9 → 47.2 MB, ≈ 0.54 | B04 | versions.out bytes 87,879,427 / 47,183,690 = 0.5369; rounded values 47.2 / 87.9 = 0.537 | ✓ |
| 105.3 MB by 0.6.0, ≈ 2.2 × | B04 | 105,264,839 / 47,183,690 = 2.231; 105.3 / 47.2 = 2.231 | ✓ |
| Each new skill is its own model file | B04 | versions.out: looncall_v1.onnx (25.6 MB) from 0.4.0, veg_v1.onnx (38.2 MB) from 0.5.0 | ✓ |
| 0.3.0 updates itself, asks before restart, one switch | B05 | CHANGELOG 0.3.0; real 0.3.1 Settings frame (Updates checkbox) | ✓ |
| 0.3.1: up to 25 photos, progress bar, Stop | B05 | CHANGELOG 0.3.1; real frame "Checking 14 of 25" with Stop | ✓ |
| 0.4.0 Check an audio, three-second stretches, BirdNET + loon classifier | B06 | CHANGELOG 0.4.0 | ✓ (screens taken in 0.5.0, captioned) |
| 0.5.0 Model menu; Vegnet, four plants, names species; 97% loosestrife | B07 | CHANGELOG 0.5.0; real 0.5.0 screenshot (11-06 reel sidecar) | ✓ |
| The loon model is the same file in all seven | B08, B10 | versions.out: one blob `7d1dee4`, 37,927,878 B, in all seven trees | ✓ |
| Less than two hundredths of a point apart | B08 | 89.0645 − 89.0463 = 0.0182 points | ✓ |
| 0.6.0: HAI style, one typeface (Inter), warm white, near-black, deep red | B09 | CHANGELOG 0.6.0; captured v060 screens | ✓ |
| Headings showed in Times because Google Fonts were blocked | B09 | CHANGELOG 0.6.0; reproduced by applying the app's CSP (0.5.0 frame shows the serif fallback) | ✓ |
| New icon: same loon inside a detection box | B09 | icon.png at v0.6.0 vs v0.2.0 (`git show`) | ✓ |

## Algebra (B04)

Rows typeset by `typeset_math.py` from `build_beats.py`'s `MATH_ROWS`:
`\dfrac{47.2\ \mathrm{MB}}{87.9\ \mathrm{MB}} \approx 0.54` and
`\dfrac{105.3\ \mathrm{MB}}{47.2\ \mathrm{MB}} \approx 2.2`. `build_beats.py --check`
asserts both on the rounded numbers and on the raw bytes.

## Rendered-frame math review

- **16:9, B04 at 15/50/85/97%** (checked 2026-12-01): both fraction bars drawn, numerator and
  denominator centred, ≈ glyph present (no tofu), "MB" upright, no clipping. Row 2 lands with
  "By zero point six". Legible at 1080p.
- **16:9, B08**: rows land in order (89.05, 89.06, 89.06); note wraps "CC BY- / SA 4.0" across
  two lines (cosmetic).
- **9:16, B04 and B08 at 15/50/85%** (checked 2026-12-01, `TypesetMath916` / `ExecutedData916`): both
  fractions drawn whole inside the ~907 px portrait width, ≈ present, rows in order, no spill.
- **Both masters:** 3840×2160 and 2160×3840, 193.6 s; GATE V on the clean candidates 0 BLOCKER / 0 MAJOR.
