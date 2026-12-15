# CHECKS-REPORT — claude-hai-retina-heart

13 beats: **12 SHOW / 1 justified-HOLD / 0 PUNT-flagged**

| Beat | Class | On-screen artifact |
|---|---|---|
| B00 | SHOW | cold open: the question typed in the Claude composer ("Ola, Yeshwanth"); three answer lines |
| B01 | SHOW | hesitant writer: "diagnose heart disease" corrected to "estimate heart risk"; "AI reads the vessels. Your doctor decides." |
| B02 | SHOW | a drawn eye; a camera flash; through the pupil to a drawn retina whose vessels draw on; "No needle", "No blood test"; "Oculomics" |
| B03 | SHOW | the 2018 Google study: 284,335 patients; five predictions land with their published numbers (3.26 years, 0.97, 0.71, 11.23 mmHg, 0.70 vs SCORE 0.72) |
| B04 | SHOW | the FDA record (K262958, decision date 11/23/2026, Mediwhale logo) and the device flow: photo + age + sex → AI model → statistical model → low / moderate / high |
| B05 | SHOW | who it is for (45 to 79, no prior ASCVD, two named cameras, prescription only) and the FDA "not intended to replace" quote |
| B06 | SHOW | MESA cohort stats (4,624; 9.1 years; 406 events); three bars grow to 2.8%, 9.7%, 20.1% |
| B07 | SHOW | c-index scale, marker to 0.695; calibration: Dr. Noon CVD 1.12–1.14 vs AHA PREVENT 0.58–0.71; "not established in atrial fibrillation or heart failure" |
| B08 | SHOW | the Mediwhale CEO quote; the retina linked to what it can estimate: cleared (10-year heart risk) vs research stage (heart attack, stroke, kidney failure) |
| B09 | SHOW | three numbered steps for a viewer, and the FDA "further evaluation" quote |
| B10 | HOLD | verdict artifact: the recap lines |
| B11 | SHOW | Your Turn composer types the prompt; it is read aloud and discussed |
| B12 | SHOW | title-restate outro |

**Teaching arc:**

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B02: why the eye (vessels you can photograph), named "oculomics" |
| WORKED EXAMPLE | ✓ | B04–B06: one cleared device, its inputs and outputs, and its test results |
| FALSIFIABILITY | ✓ | B07: c-index 0.695, the overestimate, the PREVENT contrast and the untested groups, all from the FDA summary |
| SCAFFOLDED TASK | ✓ | B11: a prompt that explains a result and builds questions for a doctor |
| BOOKENDS | ✓ | cold open, BLUF, verdict page, handoff, title outro |
| NO-SOURCE-NO-VERDICT | ✓ | 44 on-screen values checked against evidence/ by make_sheet.py; FACTCHECK.md lists each |

**Gates:** beat-lint clean (16:9 and 9:16) · GATE T PASS (`TYPECHECK.md`, `TYPECHECK-vertical.md`) · Gate V 0 BLOCKER / 0 MAJOR on both masters (`qc/`) · frames of every beat reviewed by eye on both masters.

**Corrected during the build:**

- **GATE T §8.3:** the first retina drawing was orange-red, inside the checker's distance of the terracotta accent, so B02 read as low-contrast accent text. The retina is now drawn in pink-red tones at least 40 from terracotta, and the "Oculomics." period is ink.
- **Gate V:** the lighter pink retina pulled B02's ink contrast to 0.28, so the fundus is now a mid-tone.
- **GATE T §8.1:** at its darkest, the vein colour sat within the checker's INK tolerance, which made a vessel read as 36 px text. The veins are now a redder shade, clear of INK and MUTE.
- **Gate V underfill:**
  - The 16:9 outro now carries the full title on three lines.
  - On 9:16, B05 and B09 gained their FDA source line.
  - The verdict card gained the "not established in atrial fibrillation or heart failure" line from the FDA summary.
- **9:16 layouts re-done after reading frames:**
  - B02: title and label collision.
  - B04: shorter title "Now FDA-cleared."; record card, inputs and models re-spaced.
  - B07: the C-index on one line; per-row 1.0 ticks instead of one line through the labels.
  - B08: a flex column, so the quote card cannot overrun the list.
  - B12: five-line title.
- **16:9:**
  - B08's research line moved up inside the safe area.
- The checkers were not changed.

**Lint note:** the skin lint prefers `ClaudeTitleOutro` for the claude palette; this reel keeps `ChannelTitleOutro` (as TrojanPony did) so the @HumanitariansAI handle is serif text, not a logo.
