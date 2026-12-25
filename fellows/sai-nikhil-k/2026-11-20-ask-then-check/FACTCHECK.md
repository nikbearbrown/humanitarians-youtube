# FACTCHECK — Ask, Then Check

| Claim | Where | How verified | Result |
|---|---|---|---|
| Hundreds of tools | B01 | post: "100's of various UIs" | ✓ |
| Each tool collects input differently | B01 | post: "bespoke components … the experience varies across them" | ✓ |
| Example question: 90s robot movies from the US | B01 | post text, verbatim idea | ✓ |
| Example filter: ACTION ∧ US ∧ 1990–1999 ∧ title LIKE *robot* | B02 | post figure nf03, read off the image | ✓ (figure adds ACTION; logged) |
| Hundreds of fields, thousands of values | B03 | post, verbatim | ✓ |
| Netflix finds matching fields/values first | B03 | post: Field RAG + CV RAG sections | ✓ |
| 3/20 pass with names only; 3/20 after one retry; 20/20 with values | B04, B06 | evidence/text_to_filter.out summary; `build_beats.py --check` asserts it | ✓ |
| It guessed codes like GBR | B04 | text_to_filter.out: "'GBR' is not an allowed value of countryOfOrigin.id" | ✓ |
| Checks: parse, real fields and values; can go back to the model | B05 | post: Validation section | ✓ |
| Robot question passed and dropped the robots | B05 | text_to_filter.out, condition B, question 1 | ✓ |
| Chips a person can read and fix | B05 | post: Showing Our Work | ✓ |

## Rendered-frame math review

- **16:9, B02 at 30/60/95%**: rows arrive on "action, made" / "released from" / "robot in the title"; ∧, ≤, ∗
  glyphs present (no tofu); row 1 typesets smaller than rows 2–3 (wider expression), still legible at 1080p.
- **16:9, B04**: rows land in order 3, 3, 20; the "toy index, not Netflix's data" note is on screen throughout.
- **9:16, B02 and B04 at 15/50/85%** (`TypesetMath916` / `ExecutedData916`): rows whole inside the portrait
  width, glyphs present, rows in order; the toy-index note stays on screen.
- **Both masters:** 3840×2160 and 2160×3840, 96.1 s; GATE V on the clean candidates 0 BLOCKER / 0 MAJOR
  (B01 measured by declared text regions, both aspects).
