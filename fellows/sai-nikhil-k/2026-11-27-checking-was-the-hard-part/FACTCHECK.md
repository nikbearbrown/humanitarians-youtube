# FACTCHECK — Checking Was the Hard Part

| Claim | Where | How verified | Result |
|---|---|---|---|
| The API behind every Claude request moved from Python to Rust | B00 | post: "primary way that customers—as well as our own apps ... reach Claude" | ✓ |
| First version in about a week | B00, B07 | post: "core request path in about a week" | ✓ |
| Took months | B00 | figure 6 (Apr–Aug), public traffic in Sept 2026 | ✓ |
| Sudoku: slow to solve, quick to check | B01 | post's opening example | ✓ |
| More than a hundred weakened checks | B01 | post: "more than 100 weakened assertions" | ✓ |
| 2^20 = 1,048,576; ~12 days at 1 s | B02 | emoji_check.out; post: "over a million combinations ... 12 days" | ✓ |
| Live Python API as checker; reply replayed; no reading of text | B03 | post: shadowing, "ran the model once and replayed", "without reading user requests" | ✓ |
| At first only about a quarter matched | B03 | post: "only about a quarter of inputs matched"; figure 6: 24% | ✓ |
| Python escapes an emoji, Rust doesn't | B04 | post text; our run | ✓ |
| 38 / 30 bytes, first diff byte 25 | B04 | emoji_check.out | ✓ |
| Agents reproduce in a sandbox, fix the Rust; engineers review | B05 | post: inner loop, PR review at the seam | ✓ |
| Shortcut rejected, became a rule | B05 | post: web-search shortcut turned down; memory note | ✓ |
| 99.6% matched by August | B06 | figure 6 alt: "ends at 99.6%", late April to August | ✓ |
| Public traffic to Rust in September | B06 | post: "until public traffic moved to Rust in September 2026" | ✓ |
| ~70% less CPU per request; first tokens ~20% sooner | B06, B07 | post + figure 15 | ✓ |

## Rendered-frame math review
- **B02, both aspects (15/50/92%)**: 2^20 superscript and thin-space digit groups render; ≈ present; rows land on
  "two to the twentieth" / "At one second"; legible at 1080p.
- **B04, both aspects**: rows land in order 38 / 30 / 25; the provenance note stays clear of the table.
- **GATE V**: B03/B05/B06 measured by declared text regions (figure grounds are beige); 0 BLOCKER / 0 MAJOR on both
  clean masters (3840×2160 and 2160×3840, 99.1 s).
