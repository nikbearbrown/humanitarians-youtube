# CHECKS-REPORT — claude-hai-walker-review

16 beats: **14 SHOW / 2 justified-HOLD / 0 PUNT-flagged**

| Beat | Class | On-screen artifact |
|---|---|---|
| B00 | SHOW | cold open: the review question typed and answered (three output lines) |
| B01 | SHOW | hesitant writer: "a game engine" → "a publisher" |
| B02 | SHOW | the loop, then walker → publish.sh → new game repo, engines and agents |
| B03 | SHOW | four published pieces, lit on their phrases |
| B04 | HOLD | verbatim CONTRIBUTING.md:13 quote card: the rule is the evidence |
| B05 | SHOW | four method steps on "read / published / scanned / tested" |
| B06 | SHOW | three verbatim excerpts from the Bevy repo; p3.md ≠ godot.md:3 |
| B07 | SHOW | requirements.txt lines 8–9 marked; the captured arm64 terminal; setup.md:81; rembg_matting.py:87 |
| B08 | SHOW | tests/ and .github/ not found; 0 placeholders across all 6 |
| B09–B11 | SHOW | three fix cards: problem side, then fix steps on their phrases |
| B12 | SHOW | four next steps; status card "nothing merged yet" |
| B13 | HOLD | verdict artifact: the recap lines |
| B14 | SHOW | Your Turn composer types the suggested prompt |
| B15 | SHOW | title-restate outro |

**Teaching arc:**

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B02–B03: what Walker is and what it publishes, before any issue |
| WORKED EXAMPLE | ✓ | B06–B07: real excerpts and a real terminal run |
| FALSIFIABILITY | ✓ | B08: placeholders checked and ruled out (0), not reported as a bug |
| SCAFFOLDED TASK | ✓ | B14: reproduce-then-propose prompt |
| BOOKENDS | ✓ | cold open, BLUF, verdict page, handoff, title outro |
| NO-SOURCE-NO-VERDICT | ✓ | every OBSERVED claim maps to evidence/ (FACTCHECK.md); fixes are PROPOSED, the default choice PENDING |
